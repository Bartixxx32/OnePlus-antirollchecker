#!/usr/bin/env python3
"""Check ARB through the OOS Downloader extract-partition API.

Sends the firmware package URL to our oosdownloader service, which
range-requests only the xbl_config partition out of the remote ZIP
instead of downloading the whole package (several GB, very slow for
CN builds from the China CDN). Used by the Springer backfill path,
mirroring what check_arb.yml already does for the latest firmware.
"""

import argparse
import hashlib
import json
import logging
import sys

import requests

from arb_parser import parse_elf64_arb
from config import OOS_API_URL, USER_AGENT

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def check_arb_via_api(url, version, md5=None, partition="xbl_config",
                      session=None, timeout=300):
    """Return an ARB result dict, or raise on API/parse failure."""
    session = session or requests.Session()
    response = session.get(
        f"{OOS_API_URL}/ota/v2/extract-partition",
        params={
            "url": url,
            "version": version,
            "md5": md5 or "",
            "partition": partition,
        },
        headers={"User-Agent": USER_AGENT},
        timeout=timeout,
    )
    response.raise_for_status()
    blob = response.content
    if not blob:
        raise ValueError("OOS Downloader API returned an empty partition")

    part_md5 = response.headers.get("X-Md5", "")
    calc_md5 = hashlib.md5(blob).hexdigest()
    if part_md5 and calc_md5 != part_md5:
        raise ValueError(
            f"Partition MD5 mismatch: computed {calc_md5}, API said {part_md5}"
        )

    parsed = parse_elf64_arb(blob)
    if not parsed:
        raise ValueError("Could not parse ARB record from xbl_config")

    return {
        "arb_index": str(parsed["arb"]),
        "arb_detected": int(parsed["arb"]) >= 0,
        "major": str(parsed["major"]),
        "minor": str(parsed["minor"]),
        "partition": partition,
        "package_type": "full",
        "md5": md5 or response.headers.get("X-Fw-Md5") or None,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Check ARB via OOS Downloader extract-partition API"
    )
    parser.add_argument("--device-short", required=True)
    parser.add_argument("--variant", required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--url", required=True)
    parser.add_argument("--md5", default=None)
    parser.add_argument("--ota-version", default=None)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    try:
        result = check_arb_via_api(args.url, args.version, md5=args.md5)
    except Exception as exc:  # noqa: BLE001 - workflow falls back on failure
        logger.error("ARB check via API failed: %s", exc)
        return 1

    result.update({
        "device_short": args.device_short,
        "variant": args.variant,
        "version": args.version,
        "ota_metadata": {
            "url": args.url,
            "ota_version": args.ota_version,
        },
    })
    if args.json:
        print(json.dumps(result))
    else:
        print(f"ARB (Anti-Rollback): {result['arb_index']}")
        print(f"Major Version: {result['major']}")
        print(f"Minor Version: {result['minor']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
