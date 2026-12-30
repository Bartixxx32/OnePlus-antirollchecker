#!/usr/bin/env python3
"""Check ARB through our OOS Downloader API.

Primary path: POST /api/v2/arb on oosdownloader, which resolves the
package itself (Springer/OU/OTA sources server-side), range-requests
xbl_config and tz (ARB can bump in tz alone) and returns the ARB
result. Fallback: the extract-partition endpoint with a direct URL.
Used by the historical backfill for every source.
"""

import argparse
import hashlib
import json
import logging
import sys
import time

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
    partitions = {partition: parsed["arb"]}
    if partition == "xbl_config":
        # ARB can bump in tz while xbl_config stays 0 (OnePlus 16
        # 17.0.2.302); reporting xbl_config alone marked it safe.
        tz = check_arb_via_api(url, version, md5=md5, partition="tz",
                               session=session, timeout=timeout)
        partitions["tz"] = int(tz["arb_index"])
        if partitions["tz"] > parsed["arb"]:
            parsed = {"arb": partitions["tz"],
                      "major": int(tz["major"]), "minor": int(tz["minor"])}
            partition = "tz"

    return {
        "arb_index": str(parsed["arb"]),
        "arb_detected": int(parsed["arb"]) >= 0,
        "major": str(parsed["major"]),
        "minor": str(parsed["minor"]),
        "partition": partition,
        "partitions": partitions,
        "package_type": "full",
        "md5": md5 or response.headers.get("X-Fw-Md5") or None,
    }


def check_arb_via_v2(device_short, variant, version, url=None, md5=None,
                     ota_version=None, session=None, timeout=300):
    """POST /api/v2/arb; oosdownloader resolves and checks server-side."""
    session = session or requests.Session()
    base = OOS_API_URL.rstrip("/")
    if base.endswith("/api"):
        base = base[:-4]
    payload = {
        "device": device_short,
        "variant": variant,
        "version": version,
        "url": url or None,
        "md5": md5 or None,
        "ota_version": ota_version or None,
    }
    response = None
    for attempt in range(4):
        response = session.post(
            f"{base}/api/v2/arb",
            json=payload,
            headers={"User-Agent": USER_AGENT},
            timeout=timeout,
        )
        if response.status_code != 429:
            break
        wait = min(2 ** attempt * 5, 60)
        logger.warning("OOS API 429, retry in %ss", wait)
        time.sleep(wait)
    response.raise_for_status()
    data = response.json()
    if data.get("error") or data.get("arb_index") is None:
        raise ValueError(f"OOS v2 API error: {data}")
    return {
        "arb_index": str(data["arb_index"]),
        "arb_detected": bool(data.get("arb_detected")),
        "major": str(data.get("major")),
        "minor": str(data.get("minor")),
        "partition": data.get("partition") or "xbl_config",
        "partitions": data.get("partitions") or {},
        "package_type": data.get("package_type") or "full",
        "md5": data.get("md5") or md5,
        "ota_version": data.get("ota_version") or ota_version,
        "source": data.get("source"),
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
        result = check_arb_via_v2(
            args.device_short, args.variant, args.version,
            url=args.url, md5=args.md5, ota_version=args.ota_version,
        )
    except Exception as exc:  # noqa: BLE001 - fall back to extract-partition
        logger.warning("v2 ARB check failed (%s), trying extract-partition", exc)
        try:
            result = check_arb_via_api(args.url, args.version, md5=args.md5)
        except Exception as exc2:  # noqa: BLE001 - workflow falls back
            logger.error("ARB check via API failed: %s", exc2)
            return 1

    result.update({
        "device_short": args.device_short,
        "variant": args.variant,
        "version": args.version,
        "ota_metadata": {
            "url": args.url,
            "ota_version": result.get("ota_version") or args.ota_version,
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
