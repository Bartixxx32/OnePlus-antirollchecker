#!/usr/bin/env python3
"""Backfill OTA build seeds (ota_version) and MD5s into history files.

Walks every data/history/*.json entry that is missing ota_version and
asks Springer for the package-details block of that exact version.
No firmware is downloaded; dead CDN links still yield their seed.
NA variants are skipped: Springer does not carry them, their seeds
come from the OU history chain instead.
"""

import argparse
import json
import logging
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from fetch_firmware import fetch_springer_details

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

HISTORY_DIR = Path("data/history")


def collect_missing(history_dir=HISTORY_DIR):
    """Return [(file, device_short, variant, entry)] missing a seed."""
    missing = []
    for path in sorted(history_dir.glob("*.json")):
        device_short, _, variant = path.stem.rpartition("_")
        if variant == "NA":
            continue
        data = json.loads(path.read_text())
        for entry in data.get("history", []):
            if not entry.get("ota_version"):
                missing.append((path, device_short, variant, entry))
    return missing


def fetch_one(task):
    path, device_short, variant, entry = task
    try:
        details = fetch_springer_details(device_short, variant, entry["version"])
    except Exception as exc:  # noqa: BLE001 - one bad version must not stop the run
        logger.warning("%s %s %s: %s", device_short, variant, entry["version"], exc)
        return task, None
    return task, details


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4,
                        help="Parallel Springer requests (be polite)")
    parser.add_argument("--delay", type=float, default=0.2,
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
        if entry.get("ota_version"):
            by_file.setdefault(path, {})[entry["version"]] = entry
    for path, entries in by_file.items():
        data = json.loads(path.read_text())
        for entry in data.get("history", []):
            fresh = entries.get(entry["version"])
            if fresh:
                entry["ota_version"] = fresh["ota_version"]
                if fresh.get("md5") and not entry.get("md5"):
                    entry["md5"] = fresh["md5"]
        path.write_text(json.dumps(data, indent=2) + "\n")

    logger.info("Filled %d seeds, %d unavailable, %d files updated",
                filled, failed, len(by_file))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
