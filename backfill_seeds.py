#!/usr/bin/env python3
"""Backfill OTA build seeds (ota_version) and MD5s into history files.

Primary source is our own oosdownloader API
(GET /api/v2/firmware/{device}/{variant}?version=...), which resolves
Springer server-side; direct Springer scraping is only a fallback.
NA variants come from the Oxygen Updater history chain, the only
source that carries them. No firmware is downloaded; dead CDN links
still yield their seed. Requests are deliberately slow (few workers,
delay, 429 backoff) - OU and our Fly app rate-limit bursts.
"""

import argparse
import json
import logging
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

from config import OOS_API_URL, USER_AGENT
from fetch_firmware import fetch_springer_details

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

HISTORY_DIR = Path("data/history")


def collect_missing(history_dir=HISTORY_DIR):
    """Return [(file, device_short, variant, entry)] missing a seed."""
    missing = []
    for path in sorted(history_dir.glob("*.json")):
        device_short, _, variant = path.stem.rpartition("_")
        data = json.loads(path.read_text())
        for entry in data.get("history", []):
            if not entry.get("ota_version") and entry.get("seed_status") != "not_found":
                missing.append((path, device_short, variant, entry))
    return missing


_OU_SEED_CACHE = {}


class FirmwareNotFound(Exception):
    """Version exists in no source (not a rate limit) - do not retry."""


def fetch_via_our_api(device_short, variant, version, session=None):
    """Seed/MD5 from oosdownloader v2 firmware gateway."""
    session = session or requests.Session()
    base = OOS_API_URL.rstrip("/")
    if base.endswith("/api"):
        base = base[:-4]
    for attempt in range(4):
        resp = session.get(
            f"{base}/api/v2/firmware/{device_short}/{variant}",
            params={"version": version},
            headers={"User-Agent": USER_AGENT},
            timeout=60,
        )
        if resp.status_code != 429:
            break
        wait = min(2 ** attempt * 5, 60)
        logger.warning("OOS API 429, retry in %ss", wait)
        time.sleep(wait)
    if resp.status_code == 404:
        raise FirmwareNotFound(version)
    resp.raise_for_status()
    data = resp.json()
    if not data.get("ota_version") and data.get("url"):
        # Range-request the seed out of the package metadata via our API.
        arb = session.post(
            f"{base}/api/v2/arb",
            json={"url": data["url"], "version": version,
                  "md5": data.get("md5")},
            headers={"User-Agent": USER_AGENT},
            timeout=300,
        )
        arb.raise_for_status()
        arb_data = arb.json()
        if arb_data.get("ota_version"):
            data["ota_version"] = arb_data["ota_version"]
    if not data.get("ota_version"):
        raise ValueError(f"no seed in v2 response: {data}")
    return {"ota_version": data["ota_version"], "md5": data.get("md5")}


def fetch_na_seed(device_short, version):
    """NA seeds only exist in the OU updateData chain."""
    if device_short not in _OU_SEED_CACHE:
        from ou_history import get_history_packages
        packages = get_history_packages(device_short) or []
        _OU_SEED_CACHE[device_short] = {
            p["version"]: {"ota_version": p.get("ota_version"), "md5": p.get("md5")}
            for p in packages
        }
    return _OU_SEED_CACHE[device_short].get(version)


def fetch_one(task):
    path, device_short, variant, entry = task
    version = entry["version"]
    try:
        if variant == "NA":
            try:
                details = fetch_via_our_api(device_short, variant, version)
            except FirmwareNotFound:
                details = fetch_na_seed(device_short, version)
                if not details:
                    raise
            except Exception as exc:  # noqa: BLE001 - OU chain below
                logger.warning("Our API failed %s NA %s: %s; OU chain",
                               device_short, version, exc)
                details = fetch_na_seed(device_short, version)
        else:
            try:
                details = fetch_via_our_api(device_short, variant, version)
            except FirmwareNotFound:
                # Our API already checked Springer + OU: firmware does
                # not exist there. Mark it, never ask again.
                raise
            except Exception as exc:  # noqa: BLE001 - fallback below
                logger.warning("Our API failed %s %s %s: %s; Springer direct",
                               device_short, variant, version, exc)
                details = fetch_springer_details(device_short, variant, version)
    except FirmwareNotFound:
        logger.info("Not found anywhere, marking: %s %s %s",
                    device_short, variant, version)
        return task, {"seed_status": "not_found"}
    except Exception as exc:  # noqa: BLE001 - rate limits etc: retry next run
        logger.warning("%s %s %s: %s", device_short, variant, version, exc)
        return task, None
    return task, details


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2,
                        help="Parallel requests (be polite, rate limits)")
    parser.add_argument("--delay", type=float, default=0.5,
                        help="Pause between finished requests, seconds")
    parser.add_argument("--limit", type=int, default=0,
                        help="Only process first N missing entries (0 = all)")
    args = parser.parse_args()

    missing = collect_missing()
    if args.limit:
        missing = missing[:args.limit]
    logger.info("Entries missing ota_version: %d", len(missing))
    if not missing:
        return 0

    updated_files = {}
    filled = failed = 0
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for (path, device_short, variant, entry), details in pool.map(fetch_one, missing):
            if args.delay:
                time.sleep(args.delay)
            if details and details.get("seed_status") == "not_found":
                entry["seed_status"] = "not_found"
                updated_files[path] = True
                failed += 1
                continue
            if not details or not details.get("ota_version"):
                failed += 1
                logger.info("No seed: %s %s %s", device_short, variant, entry["version"])
                continue
            entry["ota_version"] = details["ota_version"]
            if details.get("md5") and not entry.get("md5"):
                entry["md5"] = details["md5"]
            updated_files[path] = True
            filled += 1
            logger.info("Seed: %s %s %s -> %s", device_short, variant,
                        entry["version"], details["ota_version"])

    # Re-read each touched file and merge by version, so entries we did
    # not process keep exactly what is on disk.
    by_file = {}
    for path, _, _, entry in missing:
        if entry.get("ota_version") or entry.get("seed_status") == "not_found":
            by_file.setdefault(path, {})[entry["version"]] = entry
    for path, entries in by_file.items():
        data = json.loads(path.read_text())
        for entry in data.get("history", []):
            fresh = entries.get(entry["version"])
            if fresh:
                if fresh.get("seed_status") == "not_found":
                    entry["seed_status"] = "not_found"
                    continue
                entry["ota_version"] = fresh["ota_version"]
                if fresh.get("md5") and not entry.get("md5"):
                    entry["md5"] = fresh["md5"]
        path.write_text(json.dumps(data, indent=2) + "\n")

    logger.info("Filled %d seeds, %d unavailable, %d files updated",
                filled, failed, len(by_file))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
