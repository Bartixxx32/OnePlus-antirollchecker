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
import random
import sys
import time

import requests

from arb_parser import parse_elf64_arb
from config import OOS_API_URL, USER_AGENT

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

# Transient oosdownloader failures under load (Fly returns an empty 502
# when a cold extraction dies); retrying usually lands on a warm cache.
# 504 included: Fly gateway timeouts under the same load.
RETRY_STATUSES = {408, 429, 502, 503, 504}
_ATTEMPTS = 5


def _retry_wait(attempt, response=None):
    retry_after = ""
    if response is not None:
        retry_after = (response.headers.get("Retry-After") or "").strip()
    if retry_after.isdigit():
        # Capped: a huge Retry-After must not hang the job, and jitter
        # keeps ~20 jobs rejected together from retrying in lockstep
        # and re-creating the burst that rejected them.
        wait = min(int(retry_after), 60)
    else:
        wait = min(2 ** attempt * 5, 60)
    return wait + random.uniform(0, wait / 2)


def _request_with_retry(session, method, url, timeout, **kwargs):
    response = None
    for attempt in range(_ATTEMPTS):
        try:
            response = session.request(
                method, url, headers={"User-Agent": USER_AGENT},
                timeout=timeout, **kwargs,
            )
        except (requests.ConnectionError, requests.Timeout) as exc:
            if attempt == _ATTEMPTS - 1:
                raise
            wait = _retry_wait(attempt)
            logger.warning("OOS API %s, retry in %.0fs", exc, wait)
            time.sleep(wait)
            continue
        if (response.status_code not in RETRY_STATUSES
                or attempt == _ATTEMPTS - 1):
            return response
        wait = _retry_wait(attempt, response)
        logger.warning("OOS API %s, retry in %.0fs",
                       response.status_code, wait)
        time.sleep(wait)
    return response


def check_arb_via_api(url, version, md5=None, partition="xbl_config",
                      session=None, timeout=300):
    """Return an ARB result dict, or raise on API/parse failure."""
    session = session or requests.Session()
    if partition == "xbl_config":
        # ARB can bump in tz while xbl_config stays 0 (OnePlus 16
        # 17.0.2.302); reporting xbl_config alone marked it safe.
        # An unparsable xbl_config (e.g. MBN v6 on Nord CE 3 Lite)
        # must not block tz either.
        results, errors = {}, {}
        for name in ("xbl_config", "tz"):
            try:
                results[name] = _check_single_partition(
                    url, version, md5=md5, partition=name,
                    session=session, timeout=timeout)
            except Exception as exc:  # noqa: BLE001 - try the other one
                errors[name] = exc
        if "tz" in errors and "xbl_config" in results:
            # tz present but unreadable: never report safe from
            # xbl_config alone; workflow falls back to aria2c.
            raise errors["tz"]
        if not results:
            raise errors["xbl_config"]
        partitions = {name: int(r["arb_index"])
                      for name, r in results.items()}
        best = max(results, key=lambda name: partitions[name])
        result = dict(results[best])
        result["partitions"] = partitions
        return result
    return _check_single_partition(url, version, md5=md5,
                                   partition=partition, session=session,
                                   timeout=timeout)


def _check_single_partition(url, version, md5=None, partition="xbl_config",
                            session=None, timeout=300):
    session = session or requests.Session()
    response = _request_with_retry(
        session, "GET", f"{OOS_API_URL}/ota/v2/extract-partition",
        timeout,
        params={
            "url": url,
            "version": version,
            "md5": md5 or "",
            "partition": partition,
        },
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
        raise ValueError(f"Could not parse ARB record from {partition}")
    partitions = {partition: parsed["arb"]}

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


def _model_of(version):
    if not version or "_" not in str(version):
        return None
    model = str(version).split("_", 1)[0].strip().upper()
    return model[:-3] if model.endswith("EEA") else model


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
    response = _request_with_retry(
        session, "POST", f"{base}/api/v2/arb", timeout, json=payload)
    response.raise_for_status()
    data = response.json()
    if data.get("error") or data.get("arb_index") is None:
        raise ValueError(f"OOS v2 API error: {data}")
    # Identity proof: 2026-12-30 a foreign package (CPH2653/PYB110)
    # was checked for several devices and its ARB 1 landed in their
    # history. Never accept a result whose ota_version seed or MD5
    # belongs to a different package than the one requested; the
    # caller falls back to extract-partition with the direct URL.
    got_model = _model_of(data.get("ota_version"))
    want_model = _model_of(version)
    if got_model and want_model and got_model != want_model:
        raise ValueError(
            f"OOS v2 identity mismatch: checked {data.get('ota_version')}, "
            f"requested {version}")
    if md5 and data.get("md5") and data["md5"].lower() != md5.lower():
        raise ValueError(
            f"OOS v2 MD5 mismatch: checked {data['md5']}, requested {md5}")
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
