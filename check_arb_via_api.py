#!/usr/bin/env python3
"""Check ARB through our OOS Downloader API.

Primary path: POST /api/v2/arb on oosdownloader, which resolves the
package itself (Springer/OU/OTA sources server-side), range-requests
all signed bootloader partitions and returns the max ARB result.
Fallback: direct extract-partition calls, but only for transient v2
failures. Identity/MD5/validation failures never fall back. Missing
or unparseable candidate partitions are skipped: not every device
ships every candidate or uses formats the ELF64 parser understands;
if no candidate parses, validation fails.
"""

import argparse
import hashlib
import json
import logging
import random
import re
import sys
import time

import requests

from arb_parser import parse_elf64_arb, xbl_only
from config import OOS_API_URL, USER_AGENT
from ota_arb import PARTITION_CANDIDATES as ARB_PARTITION_CANDIDATES

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

# Transient oosdownloader failures under load (Fly returns an empty 502
# when a cold extraction dies); retrying usually lands on a warm cache.
# 504 included: Fly gateway timeouts under the same load.
RETRY_STATUSES = {408, 429, 502, 503, 504}
_ATTEMPTS = 5
# Busy responses mean oosdownloader's heavy queue is saturated: retrying
# /api/v2/arb after a backoff is useful, but falling back to /ota/partitions
# + up to 8 extract-partition calls through the same saturated API only
# adds load (and CN must never switch to a full firmware download).
_BUSY_STATUSES = {429, 503}
# Distinct exit code so workflows can retry transient overload with
# jittered backoff instead of treating it as a permanent ARB failure.
TRANSIENT_EXIT = 75

# Present partitions we know can legitimately have no ELF64 ARB record
# (abl is ELF32; older xbl_config is MBN v6). Other legacy candidates
# (e.g. OnePlus 9 hyp) can also fail to parse; skip them and use the
# max over parseable partitions, failing only when none parse.
PARSE_UNSUPPORTED = {"abl", "xbl_config"}


class ArbValidationError(ValueError):
    """Deterministic validation/identity failure - never retry/fallback."""


class ArbIdentityError(ArbValidationError):
    """The checked package is not the requested package."""


class ArbMD5Mismatch(ArbValidationError):
    """The API returned a different package MD5 than requested."""


class ArbParseError(ValueError):
    """Partition content has no parseable ARB record."""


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


_SEED_RE = re.compile(r"^(.+_11\.)[A-Z](\..+)$")


_LEGACY_SEED_RE = re.compile(
    r"^(.+?(?:Oxygen|Hydrogen))_(\d+)\.[A-Z]\.(\d+)_([A-Z]{2,3})_"
    r"(\d+)_(\d{10}|\d{12})$")
_MODERN_SEED_RE = re.compile(r"^(.+)_11\.[A-Z]\.(\d+)_(\d+)_(\d{12})$")


def _parse_seed(seed):
    """(kind, prefix, minor, build, timestamp12) or None.

    Modern: GM1905_11.H.41_4410_202303231755
    Legacy: OnePlus7Oxygen_14.P.41_GLO_4410_2303231755
    (legacy timestamp is YYMMDDHHMM, normalized to 20YYMMDDHHMM).
    """
    m = _LEGACY_SEED_RE.match(seed)
    if m:
        prefix, _major, minor, region, build, ts = m.groups()
        if len(ts) == 10:
            ts = "20" + ts
        return ("legacy", f"{prefix}_{region}", minor, build, ts)
    m = _MODERN_SEED_RE.match(seed)
    if m:
        model, minor, build, ts = m.groups()
        return ("modern", model, minor, build, ts)
    return None


def _is_legacy_seed(seed):
    return bool(_LEGACY_SEED_RE.match(str(seed or "").strip()))


def _seeds_equivalent(a, b):
    """True when two OTA seeds name the same build.

    Sources disagree on the channel letter for the same package:
    Springer lists Find X9 Ultra 17.0.0.101 as CPH2841_11.A.10_1100_
    202610181148 while the package metadata (same MD5) carries
    CPH2841_11.C.10_1100_202610181148. Model, build and timestamp
    identical with only the letter differing is the same build.

    Legacy Oxygen packages carry a pre-11 seed format for the same
    build: OnePlus 7 GLO is GM1905_11.H.41_4410_202303231755 in
    Springer but OnePlus7Oxygen_14.P.41_GLO_4410_2303231755 in the
    package metadata (same MD5). A legacy seed equals a modern one
    only when minor, build and normalized timestamp all match --
    that fingerprint plus the exact MD5 check wherever an MD5 is
    requested is the identity proof; a different build/timestamp
    (foreign package) is never equivalent.
    """
    a = str(a or "").strip()
    b = str(b or "").strip()
    if not a or not b:
        return False
    if a == b:
        return True
    ma, mb = _SEED_RE.match(a), _SEED_RE.match(b)
    if ma and mb and ma.groups() == mb.groups():
        return True
    pa, pb = _parse_seed(a), _parse_seed(b)
    if not pa or not pb or pa[2:] != pb[2:]:
        return False
    # Same minor/build/timestamp. Cross-format (legacy vs modern)
    # cannot compare the model prefix, so the fingerprint decides;
    # same-format seeds must also share the prefix/model.
    return pa[0] != pb[0] or pa[1] == pb[1]


def _model_of(version):
    if not version or "_" not in str(version):
        return None
    model = str(version).split("_", 1)[0].strip().upper()
    return model[:-3] if model.endswith("EEA") else model


def _response_body(response, limit=600):
    """Best-effort response body text for error diagnostics."""
    if response is None:
        return ""
    text = getattr(response, "text", None)
    if text is None:
        content = getattr(response, "content", b"") or b""
        if isinstance(content, bytes):
            text = content.decode("utf-8", "replace")
        else:
            text = str(content)
    return str(text).strip()[:limit]


def _list_partitions(url, md5=None, session=None, timeout=900):
    """Return partition names present in the package manifest."""
    session = session or requests.Session()
    response = _request_with_retry(
        session, "GET", f"{OOS_API_URL}/ota/partitions", timeout,
        params={"url": url, "md5": md5 or ""},
    )
    response.raise_for_status()
    try:
        parts = response.json()
    except ValueError as exc:
        raise ArbValidationError(
            f"OOS partitions API returned invalid JSON: {exc}") from exc
    if isinstance(parts, dict) and parts.get("error"):
        raise ArbValidationError(f"OOS partitions API error: {parts['error']}")
    names = []
    for part in parts or []:
        if isinstance(part, dict) and part.get("name"):
            names.append(part["name"])
    return names


def _check_single_partition(url, version, md5=None, partition="xbl_config",
                            session=None, timeout=900, ota_version=None):
    session = session or requests.Session()
    params = {
        "url": url,
        "version": version,
        "md5": md5 or "",
        "partition": partition,
    }
    if ota_version:
        params["ota_version"] = ota_version
    response = _request_with_retry(
        session, "GET", f"{OOS_API_URL}/ota/v2/extract-partition",
        timeout, params=params,
    )
    response.raise_for_status()
    blob = response.content
    if not blob:
        raise RuntimeError(
            f"OOS Downloader API returned an empty {partition} partition")

    expected_ota = str(ota_version or "").strip()
    got_ota = str(response.headers.get("X-Ota-Version") or "").strip()
    if expected_ota:
        if not _seeds_equivalent(got_ota, expected_ota) or (
                not md5 and _is_legacy_seed(got_ota)
                != _is_legacy_seed(expected_ota)):
            raise ArbIdentityError(
                f"Partition {partition} identity mismatch: API seed "
                f"{got_ota or 'missing'}, requested {expected_ota}")
    elif got_ota:
        want_model = _model_of(version)
        if not want_model or _model_of(got_ota) != want_model:
            raise ArbIdentityError(
                f"Partition {partition} identity mismatch: API seed "
                f"{got_ota}, requested {version}")
    else:
        raise ArbIdentityError(
            f"Partition {partition} has no OTA build seed in response")

    part_md5 = (response.headers.get("X-Md5") or "").strip().lower()
    if not part_md5:
        raise ArbMD5Mismatch(
            f"Partition {partition} response has no X-Md5 checksum")
    calc_md5 = hashlib.md5(blob).hexdigest()
    if calc_md5 != part_md5:
        raise ArbMD5Mismatch(
            f"Partition MD5 mismatch: computed {calc_md5}, API said {part_md5}"
        )
    fw_md5 = (response.headers.get("X-Fw-Md5") or "").strip().lower()
    if md5:
        if not fw_md5:
            raise ArbMD5Mismatch(
                f"Partition {partition} response has no package X-Fw-Md5")
        if fw_md5 != str(md5).lower():
            raise ArbMD5Mismatch(
                f"Package MD5 mismatch: API extracted {fw_md5}, "
                f"requested {md5}"
            )

    parsed = parse_elf64_arb(blob)
    if not parsed:
        raise ArbParseError(f"Could not parse ARB record from {partition}")
    partitions = {partition: parsed["arb"]}

    return {
        "arb_index": str(parsed["arb"]),
        "arb_detected": int(parsed["arb"]) >= 0,
        "major": str(parsed["major"]),
        "minor": str(parsed["minor"]),
        "partition": partition,
        "partitions": partitions,
        "package_type": "full",
        "md5": fw_md5 or md5 or None,
        "ota_version": got_ota,
    }


def check_arb_via_api(url, version, md5=None, partition="xbl_config",
                      session=None, timeout=900, ota_version=None):
    """Return an ARB result dict, or raise on API/parse/identity failure.

    For xbl_config, checks every candidate partition present in the
    manifest and reports the max over those that parse. Missing or
    unparseable candidates are skipped; identity/MD5 failures remain
    fatal.
    """
    if partition != "xbl_config":
        return _check_single_partition(
            url, version, md5=md5, partition=partition,
            session=session, timeout=timeout, ota_version=ota_version)

    session = session or requests.Session()
    names = _list_partitions(url, md5=md5, session=session, timeout=timeout)
    present = [n for n in ARB_PARTITION_CANDIDATES if n in set(names)]
    if xbl_only(version):
        present = [n for n in present if n == "xbl_config"]
    if not present:
        raise ArbValidationError(
            "No ARB candidate partitions found in manifest")

    results = {}
    for name in present:
        try:
            results[name] = _check_single_partition(
                url, version, md5=md5, partition=name, session=session,
                timeout=timeout, ota_version=ota_version)
        except ArbValidationError:
            # Identity/MD5 failures are never recoverable by trying
            # another partition - fail closed immediately.
            raise
        except ArbParseError as exc:
            if name == "tz":
                raise ArbValidationError(f"tz present but {exc}") from exc
            if name in PARSE_UNSUPPORTED:
                logger.info("Skipping known-unparseable %s: %s", name, exc)
            else:
                logger.warning("Skipping unparseable %s: %s", name, exc)
        # Any other failure (HTTP, network, empty body) propagates: a max
        # over a partial set could report a protected build as ARB 0.

    if not results:
        raise ArbValidationError(
            "Could not parse ARB from any candidate partition")

    seeds = {str(r.get("ota_version") or "") for r in results.values()}
    if len(seeds) != 1:
        raise ArbIdentityError(
            f"Inconsistent OTA build seeds across partitions: {seeds}")

    partitions = {name: int(r["arb_index"]) for name, r in results.items()}
    best = max(partitions, key=lambda name: partitions[name])
    result = dict(results[best])
    result["partitions"] = partitions
    return result


def check_arb_via_v2(device_short, variant, version, url=None, md5=None,
                     ota_version=None, session=None, timeout=900):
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
    if response.status_code >= 400:
        body = _response_body(response)
        if body:
            logger.error("OOS v2 API HTTP %s body: %s",
                         response.status_code, body)
    response.raise_for_status()
    try:
        data = response.json()
    except ValueError as exc:
        raise ArbValidationError(
            f"OOS v2 API returned invalid JSON: {exc}") from exc
    if not isinstance(data, dict):
        raise ArbValidationError(f"OOS v2 API returned unexpected data: {data}")
    if data.get("error") or data.get("arb_index") is None:
        raise ArbValidationError(f"OOS v2 API error: {data}")

    # Identity proof: never accept a result without the package's own
    # OTA build seed, or with one that does not match the requested seed
    # / model. Do not substitute the caller's ota_version for a missing
    # value from the API.
    got_ota = str(data.get("ota_version") or "").strip()
    if not got_ota:
        raise ArbIdentityError("OOS v2 response has no OTA build seed")
    expected_ota = str(ota_version or "").strip()
    if expected_ota:
        if not _seeds_equivalent(got_ota, expected_ota) or (
                not md5 and _is_legacy_seed(got_ota)
                != _is_legacy_seed(expected_ota)):
            raise ArbIdentityError(
                f"OOS v2 identity mismatch: checked {got_ota}, "
                f"requested {expected_ota} ({version})")
    else:
        got_model = _model_of(got_ota)
        want_model = _model_of(version)
        if not want_model or got_model != want_model:
            raise ArbIdentityError(
                f"OOS v2 identity mismatch: checked {got_ota}, "
                f"requested {version}")

    if md5:
        got_md5 = str(data.get("md5") or "").strip().lower()
        if not got_md5:
            raise ArbMD5Mismatch(
                f"OOS v2 response has no MD5, requested {md5}")
        if got_md5 != str(md5).lower():
            raise ArbMD5Mismatch(
                f"OOS v2 MD5 mismatch: checked {got_md5}, requested {md5}")
    return {
        "arb_index": str(data["arb_index"]),
        "arb_detected": bool(data.get("arb_detected")),
        "major": str(data.get("major")),
        "minor": str(data.get("minor")),
        "partition": data.get("partition") or "xbl_config",
        "partitions": data.get("partitions") or {},
        "package_type": data.get("package_type") or "full",
        "md5": data.get("md5") or md5,
        "ota_version": got_ota,
        "source": data.get("source"),
    }


def _is_transient_error(exc):
    """True when exc (or its cause chain) is a retryable API failure."""
    seen = set()
    while exc is not None and id(exc) not in seen:
        seen.add(id(exc))
        if isinstance(exc, (requests.ConnectionError, requests.Timeout)):
            return True
        if isinstance(exc, requests.HTTPError):
            status = getattr(
                getattr(exc, "response", None), "status_code", None)
            if status in RETRY_STATUSES:
                return True
            if status is not None:
                return False
        # Follow only explicit ``raise ... from`` causes. __context__ can
        # point at the outer v2 HTTPError while we handle the fallback.
        exc = exc.__cause__
    return False


def _run_fallback(args):
    """Return (result, transient). Deterministic failures are not retried."""
    try:
        return check_arb_via_api(
            args.url, args.version, md5=args.md5,
            ota_version=args.ota_version), False
    except Exception as exc2:  # noqa: BLE001
        logger.error("Fallback ARB check failed: %s", exc2)
        return None, _is_transient_error(exc2)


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

    result = None
    try:
        result = check_arb_via_v2(
            args.device_short, args.variant, args.version,
            url=args.url, md5=args.md5, ota_version=args.ota_version,
        )
    except ArbValidationError as exc:
        # 409 identity/MD5 mismatch and missing metadata are final.
        # Falling back to unauthenticated partition extraction was the
        # 2026-12-30 foreign-package poisoning path.
        logger.error("ARB validation failed: %s", exc)
        return 1
    except requests.HTTPError as exc:
        status = getattr(getattr(exc, "response", None), "status_code", None)
        if status not in RETRY_STATUSES:
            logger.error("ARB v2 rejected with HTTP %s: %s", status, exc)
            return 1
        if status in _BUSY_STATUSES:
            logger.warning("ARB v2 busy (HTTP %s); not falling back to more "
                           "API calls, retry later", status)
            return TRANSIENT_EXIT
        logger.warning("v2 ARB check transiently failed (%s), trying "
                       "verified extract-partition fallback", exc)
        result, transient = _run_fallback(args)
        if result is None and transient:
            logger.error("ARB API still transiently unavailable; retry later")
            return TRANSIENT_EXIT
    except (requests.ConnectionError, requests.Timeout) as exc:
        logger.warning("v2 ARB check unreachable (%s), trying "
                       "verified extract-partition fallback", exc)
        result, transient = _run_fallback(args)
        if result is None and transient:
            logger.error("ARB API still transiently unavailable; retry later")
            return TRANSIENT_EXIT
    except ValueError as exc:
        # Invalid JSON / arbitrary deterministic payload validation is
        # never a reason to bypass the v2 identity decision.
        logger.error("ARB v2 validation failed: %s", exc)
        return 1
    except Exception as exc:  # noqa: BLE001 - deterministic API error
        logger.error("v2 ARB check failed: %s", exc)
        return 1

    if not result or not str(result.get("ota_version") or "").strip():
        logger.error("ARB result has no verified OTA build seed")
        return 1
    if not result.get("arb_detected", True):
        logger.error("ARB could not be read from this package")
        return 1

    result.update({
        "device_short": args.device_short,
        "variant": args.variant,
        "version": args.version,
        "ota_metadata": {
            "url": args.url,
            "ota_version": result["ota_version"],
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
