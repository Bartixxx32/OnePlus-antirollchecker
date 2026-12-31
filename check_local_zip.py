#!/usr/bin/env python3
"""Check max ARB across signed bootloader partitions in a local OTA zip.

Used after a full aria2c download. Reports the max over all present
candidate partitions that yield a parseable ARB record; missing or
unparseable candidates (legacy hyp/xbl_config/abl etc.) are skipped.
Only fails when no candidate yields a record.

Identity is proven from the package's own OTA metadata (ota_version seed
and version_name) and the local zip MD5; mismatches abort the check.
"""

import argparse
import hashlib
import json
import logging
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

from arb_parser import parse_elf64_arb, xbl_only
from ota_arb import PARTITION_CANDIDATES
from package_type import classify_package, manifest_from_zip

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

# Known partition formats that legitimately have no ELF64 ARB record:
# abl is ELF32; older xbl_config packages are MBN v6. Other legacy
# candidates (e.g. OnePlus 9 hyp) are skipped too when unparseable.
PARSE_UNSUPPORTED = {"abl", "xbl_config"}


class LocalArbError(RuntimeError):
    """Fail-closed local ARB verification error."""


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


def is_legacy_seed(seed):
    return bool(_LEGACY_SEED_RE.match(str(seed or "").strip()))


def seeds_equivalent(a, b):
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


def model_of(value):
    if not value or "_" not in str(value):
        return None
    model = str(value).split("_", 1)[0].strip().upper()
    return model[:-3] if model.endswith("EEA") else model


def read_metadata_from_zip(zip_path):
    try:
        with zipfile.ZipFile(zip_path) as archive:
            raw = archive.read("META-INF/com/android/metadata")
    except (KeyError, OSError, zipfile.BadZipFile) as exc:
        raise LocalArbError(f"Could not read OTA metadata: {exc}") from exc
    metadata = {}
    for line in raw.decode("utf-8", errors="replace").splitlines():
        if "=" in line:
            key, _, value = line.partition("=")
            metadata[key.strip()] = value.strip()
    return metadata


def validate_metadata(metadata, version=None, expected_ota=None):
    """Return the package seed after strict identity validation."""
    seed = str((metadata or {}).get("ota_version") or "").strip()
    if not seed:
        raise LocalArbError("Package has no OTA build seed (ota_version)")
    if not model_of(seed):
        raise LocalArbError(f"Malformed OTA build seed: {seed}")
    if expected_ota and not seeds_equivalent(seed, expected_ota):
        raise LocalArbError(
            f"Package identity mismatch: seed {seed} != {expected_ota}")
    version_name = str((metadata or {}).get("version_name") or "").strip()
    # Legacy Oxygen seed (OnePlus7Oxygen_14.P.41_GLO_...) fingerprint-
    # matching the expected modern seed is the identity proof; its
    # prefix is not a model, so model/version_name checks do not apply.
    legacy_alias = bool(
        expected_ota and seeds_equivalent(seed, expected_ota)
        and is_legacy_seed(seed) != is_legacy_seed(expected_ota))
    if version and not legacy_alias:
        version = str(version).strip()
        if version_name and version_name != version:
            raise LocalArbError(
                f"Package identity mismatch: version_name {version_name} "
                f"!= requested {version}")
        version_model = model_of(version)
        if version_model and model_of(seed) != version_model:
            raise LocalArbError(
                f"Package identity mismatch: seed model {model_of(seed)} "
                f"!= version model {version_model} ({version})")
    return seed


def _md5_file(path):
    digest = hashlib.md5()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def extract_partition(zip_path, tools_dir, output_dir, name):
    """Extract one partition image using otaripper or payload-dumper-go."""
    zip_path = Path(zip_path)
    tools_dir = Path(tools_dir)
    out_dir = Path(output_dir) / name
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)
    otaripper = tools_dir / "otaripper"
    pdg = tools_dir / "payload-dumper-go"
    commands = [
        [str(otaripper), str(zip_path), "-p", name, "-o", str(out_dir), "-n"],
        [str(pdg), "-p", name, "-o", str(out_dir), str(zip_path)],
    ]
    last_error = None
    for command in commands:
        if not Path(command[0]).exists():
            continue
        result = subprocess.run(
            command, capture_output=True, text=True, check=False)
        if result.returncode != 0:
            last_error = (result.stderr or result.stdout or "").strip()
            continue
        files = sorted(out_dir.rglob("*.img"))
        matches = ([f for f in files if f.stem == name]
                   or [f for f in files if name in f.stem]
                   or files)
        if matches:
            return matches[0]
        last_error = "extraction produced no image"
    raise LocalArbError(
        f"Could not extract present partition {name}: "
        f"{last_error or 'no extraction tool available'}")


def select_arb_result(results, present, **extra):
    """Build the result dict from the parseable candidate partitions."""
    if not results:
        raise LocalArbError("Could not parse ARB from any candidate partition")
    partitions = {name: int(result["arb"])
                  for name, result in results.items()}
    best_name = max(partitions, key=lambda name: partitions[name])
    best = results[best_name]
    result = {
        "arb_index": str(best["arb"]),
        "arb_detected": int(best["arb"]) >= 0,
        "major": str(best["major"]),
        "minor": str(best["minor"]),
        "partition": best_name,
        "partitions": partitions,
    }
    result.update(extra)
    return result


def analyze_zip(zip_path, tools_dir, output_dir, version=None,
                expected_ota=None, expected_md5=None, url=None):
    metadata = read_metadata_from_zip(zip_path)
    seed = validate_metadata(metadata, version, expected_ota)
    if expected_ota and not expected_md5 and (
            is_legacy_seed(seed) != is_legacy_seed(expected_ota)):
        raise LocalArbError("Legacy seed match needs an expected MD5")
    md5 = _md5_file(zip_path)
    if expected_md5 and md5 != str(expected_md5).strip().lower():
        raise LocalArbError(
            f"Package MD5 mismatch: local {md5} != expected {expected_md5}")
    try:
        manifest = manifest_from_zip(zip_path)
    except Exception as exc:  # noqa: BLE001 - fail closed
        raise LocalArbError(f"Could not read payload manifest: {exc}") from exc
    if manifest is None:
        raise LocalArbError("payload.bin manifest unavailable")
    names = {partition.partition_name for partition in manifest.partitions}
    present = [name for name in PARTITION_CANDIDATES if name in names]
    if xbl_only(version or seed):
        present = [n for n in present if n == "xbl_config"]
    if not present:
        raise LocalArbError("No ARB candidate partitions in payload manifest")

    results = {}
    for name in present:
        try:
            image = extract_partition(zip_path, tools_dir, output_dir, name)
        except Exception as exc:  # noqa: BLE001 - fail closed
            raise LocalArbError(
                f"Could not extract present partition {name}: {exc}") from exc
        parsed = parse_elf64_arb(image.read_bytes())
        if parsed:
            results[name] = parsed
        elif name == "tz":
            raise LocalArbError("tz present but ARB unparseable")
        elif name in PARSE_UNSUPPORTED:
            logger.info("Skipping known-unparseable %s", name)
        else:
            logger.warning(
                "Skipping present partition %s with no parseable ARB record",
                name)

    package_type = classify_package(metadata, manifest)
    ota_metadata = dict(metadata)
    ota_metadata.update({
        "url": url,
        "ota_version": seed,
        "version_name": metadata.get("version_name"),
    })
    return select_arb_result(
        results, present,
        package_type=package_type,
        md5=md5,
        ota_version=seed,
        ota_metadata=ota_metadata,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zip_path")
    parser.add_argument("--tools-dir", default="tools")
    parser.add_argument("--output-dir", default="extracted")
    parser.add_argument("--version", default=None)
    parser.add_argument("--ota-version", default=None)
    parser.add_argument("--md5", default=None)
    parser.add_argument("--url", default=None)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        result = analyze_zip(
            args.zip_path, args.tools_dir, args.output_dir,
            version=args.version, expected_ota=args.ota_version,
            expected_md5=args.md5, url=args.url)
    except Exception as exc:  # noqa: BLE001 - workflow sees non-zero rc
        logger.error("Local ARB check failed: %s", exc)
        return 1
    if args.json:
        print(json.dumps(result))
    else:
        print(f"ARB (Anti-Rollback): {result['arb_index']}")
        print(f"Major Version: {result['major']}")
        print(f"Minor Version: {result['minor']}")
        print(f"Partition: {result['partition']}")
        print(f"Partitions: {json.dumps(result['partitions'], sort_keys=True)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
