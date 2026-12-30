#!/usr/bin/env python3
import json
import os
import sys
import requests
from config import DEVICE_METADATA
from fetch_firmware import get_springer_versions
from ou_history import (
    OU_NA_DEVICE_IDS,
    build_ou_matrix_entries,
    get_na_packages,
)

DEFAULT_MAX_VERSIONS = 10
MAX_CONFIGS_PER_SHARD = 256


def parse_max_versions(value):
    """Parse the max-versions input. 0/empty/all means every available version."""
    value = (value or "").strip().lower()
    if value in ("", "all", "wszystko"):
        return None
    try:
        parsed = int(value)
    except ValueError:
        return DEFAULT_MAX_VERSIONS
    return None if parsed <= 0 else parsed


def select_versions(versions, max_versions):
    """Return the newest N versions, or all versions when max_versions is None/0."""
    if max_versions is None or max_versions <= 0:
        return list(versions)
    return list(versions[:max_versions])


def split_into_shards(items, shard_count=8):
    """Split items into balanced shards for GitHub Actions matrices."""
    return [items[i::shard_count] for i in range(shard_count)]


HISTORY_DIR = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "data", "history"
)


def load_checked_versions(device_id, region, history_dir=HISTORY_DIR):
    """Versions already in history with a known ARB index for a variant."""
    path = os.path.join(history_dir, f"{device_id}_{region}.json")
    try:
        with open(path) as f:
            data = json.load(f)
    except (OSError, ValueError):
        return set()
    checked = set()
    for entry in data.get("history", []):
        arb = entry.get("arb")
        if entry.get("version") and isinstance(arb, int) and arb >= 0:
            checked.add(entry["version"])
    return checked


def filter_checked_entries(entries, history_dir=HISTORY_DIR):
    """Drop entries whose version is already checked in history.

    A rerun of failed jobs would reuse the original commit, so a
    fresh all-versions dispatch must generate only the missing
    versions instead of redoing every successful job.
    """
    cache = {}
    kept = []
    for entry in entries:
        key = (entry["device"], entry["variant"])
        if key not in cache:
            cache[key] = load_checked_versions(*key, history_dir=history_dir)
        if entry["version"] not in cache[key]:
            kept.append(entry)
    return kept


def select_unchecked_versions(versions, checked, max_versions):
    """Newest N versions not already checked.

    Filtering must happen before selecting: otherwise a region whose
    newest N versions are in history but older ones are missing would
    generate zero jobs and never reach the missing older versions.
    max_versions therefore means "N missing versions", not "N newest".
    """
    return select_versions(
        [version for version in versions if version not in checked],
        max_versions,
    )


def build_backfill_entries(
    target_device="", target_variant="", max_versions=DEFAULT_MAX_VERSIONS,
    session=None, skip_checked=True, history_dir=HISTORY_DIR,
):
    """Build the list of backfill jobs without touching GitHub Actions."""
    include_list = []
    target_device = (target_device or "").strip().lower()
    target_variant = (target_variant or "").strip().lower()
    session = session or requests.Session()

    for device_id, meta in DEVICE_METADATA.items():
        if target_device and target_device != device_id.lower() and target_device != meta["name"].lower():
            continue

        valid_regions = meta.get("models", {}).keys()

        for region in valid_regions:
            if target_variant and target_variant != region.lower():
                continue

            if region == "NA" and device_id in OU_NA_DEVICE_IDS:
                print(f"Checking Oxygen Updater NA history for {device_id}...")
                packages = get_na_packages(device_id, session=session)
                print(f"  found {len(packages)} version(s)")
                if skip_checked:
                    checked = load_checked_versions(
                        device_id, region, history_dir=history_dir
                    )
                    before = len(packages)
                    packages = [
                        package for package in packages
                        if package["version"] not in checked
                    ]
                    if before != len(packages):
                        print(
                            f"  skipping {before - len(packages)} version(s) "
                            "already checked in history"
                        )
                include_list.extend(
                    build_ou_matrix_entries(
                        device_id,
                        meta["name"],
                        region,
                        packages,
                        max_versions,
                        select_versions,
                    )
                )
                continue

            print(f"Checking versions for {device_id} {region}...")
            res = get_springer_versions(device_id, region, session)

            if not res:
                continue

            versions, _ = res

            # Springer lists newest first. Filter checked versions before
            # selecting so MAX_VERSIONS counts missing versions and older
            # gaps are reached even when the newest ones are in history.
            if skip_checked:
                checked = load_checked_versions(
                    device_id, region, history_dir=history_dir
                )
                target_versions = select_unchecked_versions(
                    versions, checked, max_versions
                )
                skipped = len(versions) - len(
                    [v for v in versions if v not in checked]
                )
                if skipped:
                    print(
                        f"  skipping {skipped} version(s) "
                        "already checked in history"
                    )
            else:
                target_versions = select_versions(versions, max_versions)

            for version in target_versions:
                # We need to extract the version string carefully
                # as Springer might return "Version (Date)"
                # But fetch_firmware.py handles substrings so it's fine

                include_list.append({
                    "device": device_id,
                    "variant": region,
                    "device_short": device_id,
                    "device_name": meta["name"],
                    "version": version,
                    "source": "springer",
                })

    return include_list


def generate_backfill_matrix():
    target_device = os.environ.get("TARGET_DEVICE", "").strip().lower()
    target_variant = os.environ.get("TARGET_VARIANT", "").strip().lower()
    max_versions = parse_max_versions(
        os.environ.get("MAX_VERSIONS", str(DEFAULT_MAX_VERSIONS))
    )

    force_recheck = os.environ.get(
        "FORCE_RECHECK", ""
    ).strip().lower() in ("1", "true", "yes")

    print(f"Max versions per region: {'all' if max_versions is None else max_versions}")

    include_list = build_backfill_entries(
        target_device=target_device,
        target_variant=target_variant,
        max_versions=max_versions,
        skip_checked=not force_recheck,
    )

    # Split into shards so no single GitHub Actions matrix exceeds the
    # hard limit of 256 jobs. Eight shards support up to 2048 configurations.
    SHARD_COUNT = 8
    shards = split_into_shards(include_list, SHARD_COUNT)

    if any(len(shard) > MAX_CONFIGS_PER_SHARD for shard in shards):
        print(
            f"ERROR: {len(include_list)} configurations exceed "
            f"{SHARD_COUNT * MAX_CONFIGS_PER_SHARD} slots "
            f"({MAX_CONFIGS_PER_SHARD} per shard). Increase SHARD_COUNT.",
            file=sys.stderr,
        )
        sys.exit(1)

    if "GITHUB_OUTPUT" in os.environ:
        with open(os.environ["GITHUB_OUTPUT"], "a") as f:
            for i, shard in enumerate(shards, 1):
                if shard:
                    f.write(f"matrix_{i}={json.dumps({'include': shard})}\n")
                else:
                    f.write(f"matrix_{i}=\n")
        print(f"Generated {len(include_list)} configurations in {sum(1 for s in shards if s)} shard(s).")
    else:
        for i, shard in enumerate(shards, 1):
            print(f"Shard {i}: {len(shard)} configurations")
            print(json.dumps({"include": shard}))


if __name__ == "__main__":
    generate_backfill_matrix()
