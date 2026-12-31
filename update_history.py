#!/usr/bin/env python3
"""
Update JSON history files with new ARB check results.
"""

import json
import argparse
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict
from config import DEVICE_METADATA, get_display_name, get_model_number
from hardcode_rules import version_sort_key
from check_arb_via_api import _is_legacy_seed

def load_history(history_file: Path) -> Dict:
    """Load existing history JSON or create new structure."""
    if history_file.exists():
        with open(history_file, 'r') as f:
            return json.load(f)
    return {"history": []}

def save_history(history_file: Path, data: Dict):
    """Save history JSON."""
    history_file.parent.mkdir(parents=True, exist_ok=True)
    with open(history_file, 'w') as f:
        json.dump(data, f, indent=2)

def coerce_int(value, default: int = -1) -> int:
    """Parse an int from CLI/JSON values, treating Unknown as ``default``."""
    if value is None:
        return default
    if isinstance(value, bool):
        return int(value)
    if isinstance(value, int):
        return value
    text = str(value).strip().lower()
    if text in ("", "none", "null", "unknown", "?", "error", "n/a"):
        return default
    try:
        return int(text)
    except ValueError:
        try:
            return int(float(text))
        except ValueError:
            return default


def normalize_package_type(value):
    """Return ``incremental``/``full`` or ``None`` for unknown values."""
    if not value:
        return None
    value = str(value).strip().lower()
    if value in ("incremental", "delta", "incremental_ota", "incremental-ota"):
        return "incremental"
    if value in ("full", "full_ota", "full-ota"):
        return "full"
    return None


def _model_of(value):
    """Model prefix of a version or OTA seed (EEA is a region suffix)."""
    if not value or "_" not in str(value):
        return None
    model = str(value).split("_", 1)[0].strip().upper()
    return model[:-3] if model.endswith("EEA") else model


def _seed_valid_for_version(seed, version):
    """A seed must carry a model prefix and agree with version's model."""
    if not seed or not str(seed).strip():
        return False
    seed_model = _model_of(seed)
    version_model = _model_of(version)
    if not seed_model:
        return False
    if version_model and seed_model != version_model:
        return False
    return True


def update_history_entry(
    history: Dict,
    version: str,
    arb: int,
    major: int,
    minor: int,
    is_historical: bool = False,
    md5: str = None,
    package_type: str = None,
    ota_version: str = None,
    allow_arb_decrease: bool = False,
) -> bool:
    """
    Update or add a version to history.

    ``arb`` may be ``-1`` when a package is valid but its ARB record cannot
    be parsed; such entries are kept and marked ``arb_detected: false``.
    """
    today = datetime.now().strftime("%Y-%m-%d")
    package_type = normalize_package_type(package_type)
    arb_detected = arb is not None and int(arb) >= 0

    # Cache-poisoning guard (2026-12-30): a result checked from a
    # foreign package carries that package's ota_version seed. A seed
    # must have a model prefix and agree with the version's model; a
    # missing/malformed/foreign seed is not evidence about this package.
    # Never store such a seed and never change ARB from it.
    # Legacy Oxygen/Hydrogen seeds carry no model code. The checker has
    # already matched them to the expected seed; require the package MD5
    # and no conflict with a stored one. They are not stored.
    if ota_version and _is_legacy_seed(ota_version) and md5 and all(
            e.get('md5') in (None, '', md5)
            for e in history['history'] if e['version'] == version):
        ota_version = None
    invalid_seed = bool(
        ota_version and not _seed_valid_for_version(ota_version, version))
    if invalid_seed:
        print(f"WARNING: ignoring invalid/foreign ota_version {ota_version} "
              f"for {version} (possible cache poisoning)")
        ota_version = None
        arb_detected = False
        arb = -1
        # Nor may its MD5 be stored, or the entry become current.
        md5 = None
        is_historical = True

    # Check if version already exists
    for entry in history['history']:
        if entry['version'] == version:
            entry['last_checked'] = today
            previous_seed = entry.get('ota_version')
            previous_md5 = entry.get('md5')
            # Update MD5 if provided and check for changes
            if md5:
                if entry.get('md5') and entry['md5'] != md5:
                    print(f"WARNING: MD5 changed for version {version}: {entry['md5']} -> {md5}")
                entry['md5'] = md5

            # A later run may learn the package type or recover an ARB value
            # that an older parser could not read.
            if package_type:
                entry['package_type'] = package_type
            if ota_version:
                if entry.get('ota_version') and entry['ota_version'] != ota_version:
                    print(f"WARNING: OTA version changed for {version}: {entry['ota_version']} -> {ota_version}")
                entry['ota_version'] = ota_version
            # ARB corrections normally go upwards: a tz-only bump was
            # previously recorded as 0 from xbl_config alone. A downward
            # correction is allowed only when explicitly requested
            # (allow_arb_decrease) and backed by a valid seed that matches
            # the entry's trusted identity and MD5. This lets an operator
            # repair a false ARB 1 caused by a foreign package without
            # letting ordinary noisy checks erase a real bump.
            current_arb = coerce_int(entry.get('arb'), -1)
            if arb_detected:
                new_arb = int(arb)
                if new_arb > current_arb:
                    entry['arb'] = new_arb
                    entry['major'] = int(major)
                    entry['minor'] = int(minor)
                    entry['arb_detected'] = True
                elif new_arb < current_arb:
                    existing_seed = previous_seed
                    existing_seed_valid = bool(
                        existing_seed
                        and _seed_valid_for_version(existing_seed, version))
                    seed_matches = bool(
                        ota_version
                        and (not existing_seed_valid
                             or existing_seed == ota_version))
                    existing_md5 = (previous_md5 or '').lower()
                    incoming_md5 = (md5 or '').lower()
                    md5_matches = (
                        not existing_md5
                        or bool(incoming_md5 and existing_md5 == incoming_md5)
                    )
                    if (allow_arb_decrease and ota_version
                            and seed_matches and md5_matches):
                        print(f"WARNING: lowering ARB for {version}: "
                              f"{current_arb} -> {new_arb} "
                              f"(controlled correction, seed={ota_version})")
                        entry['arb'] = new_arb
                        entry['major'] = int(major)
                        entry['minor'] = int(minor)
                        entry['arb_detected'] = True
                    else:
                        print(f"WARNING: refusing to lower ARB for "
                              f"{version}: {current_arb} -> {new_arb}")
            elif current_arb < 0:
                entry['arb_detected'] = False

            # If this is a live (non-historical) check of an archived
            # version, promote it back to current when it is newer than the
            # current entry. This repairs backfilled/current mismatches (for
            # example OnePlus 8 NA where the newer incremental was archived)
            # without demoting a newer current version on an old re-check.
            if not is_historical and entry.get('status') != 'current':
                other_current = [
                    e.get('version', '') for e in history['history']
                    if e is not entry and e.get('status') == 'current'
                ]
                if (not other_current
                        or version_sort_key(version)
                        > max(version_sort_key(v) for v in other_current)):
                    for other in history['history']:
                        if other.get('status') == 'current':
                            other['status'] = 'archived'
                    entry['status'] = 'current'

            # Sort before returning
            history['history'].sort(key=lambda x: (x['status'] == 'current', x['first_seen'], x['version']), reverse=True)
            return False

    # A live check only makes this the current version when it is not older
    # than the existing current entry; an older package must not demote a
    # newer current version (e.g. OnePlus 8 NA F.67 vs 13.1 incremental).
    incoming_is_current = not is_historical
    if not is_historical:
        current_versions = [
            e.get('version', '') for e in history['history']
            if e.get('status') == 'current'
        ]
        if (current_versions
                and version_sort_key(version)
                < max(version_sort_key(v) for v in current_versions)):
            incoming_is_current = False

    # New version - add it
    new_entry = {
        "version": version,
        "arb": int(arb),
        "major": int(major),
        "minor": int(minor),
        "arb_detected": arb_detected,
        "first_seen": today,
        "last_checked": today,
        "status": "current" if incoming_is_current else "archived"
    }

    if package_type:
        new_entry["package_type"] = package_type

    if md5:
        new_entry["md5"] = md5
    if ota_version:
        new_entry["ota_version"] = ota_version
    
    if incoming_is_current:
        # Mark all existing as archived because we found a NEW current version
        for entry in history['history']:
            entry['status'] = 'archived'
        history['history'].insert(0, new_entry)
    else:
        # Historical/older than current: append, sorting will fix position
        history['history'].append(new_entry)
    
    # Final sorting: status 'current' first, then first_seen DESC, then version DESC
    history['history'].sort(key=lambda x: (x['status'] == 'current', x['first_seen'], x['version']), reverse=True)
    return incoming_is_current

def main():
    parser = argparse.ArgumentParser(description="Update firmware history JSON.")
    
    # Mode 1: Detailed Arguments
    parser.add_argument("device_short", nargs='?', help="Device short code (e.g., 15)")
    parser.add_argument("variant", nargs='?', help="Region variant (CN, EU, GLO, IN)")
    parser.add_argument("version", nargs='?', help="Firmware version string")
    parser.add_argument("arb", nargs='?', help="ARB index (or ? when undetectable)")
    parser.add_argument("major", nargs='?', help="Keymaster major version")
    parser.add_argument("minor", nargs='?', help="Keymaster minor version")
    
    parser.add_argument("--md5", help="MD5 checksum of the firmware", default=None)
    parser.add_argument("--ota-version", help="Internal OTA build (seed)", default=None)
    parser.add_argument(
        "--package-type",
        choices=["incremental", "full", "unknown"],
        default=None,
        help="OTA package type (incremental/full/unknown)",
    )
    
    # Mode 2: JSON Input
    parser.add_argument("--json-file", help="Path to result.json containing the data")
    
    parser.add_argument("--historical", action="store_true", help="Flag to indicate historical data backfill")
    parser.add_argument(
        "--allow-arb-decrease",
        action="store_true",
        help="Allow controlled downward ARB correction with matching seed+MD5",
    )
    
    args = parser.parse_args()
    
    # Data extraction logic
    device_short = args.device_short
    variant = args.variant
    version = args.version
    arb = args.arb
    major = args.major
    minor = args.minor
    package_type = args.package_type
    
    if args.json_file:
        try:
            with open(args.json_file, 'r') as f:
                data = json.load(f)
            # Keys might vary, let's normalize
            # Expecting: device_short, variant, version, arb_index (or arb), major, minor
            device_short = data.get('device_short') or device_short
            variant = data.get('variant') or variant
            version = data.get('version') or version
            arb_value = data.get('arb_index')
            if arb_value is None:
                arb_value = data.get('arb')
            arb = coerce_int(arb_value, -1)
            major = coerce_int(data.get('major'), 0)
            minor = coerce_int(data.get('minor'), 0)
            package_type = package_type or data.get('package_type')
            if not args.md5 and data.get('md5'):
                args.md5 = data.get('md5')
            if not args.ota_version:
                args.ota_version = data.get('ota_version') or (data.get('ota_metadata') or {}).get('ota_version')
        except Exception as e:
            print(f"Error reading JSON file: {e}")
            sys.exit(1)
    else:
        arb = coerce_int(arb, -1)
        major = coerce_int(major, 0)
        minor = coerce_int(minor, 0)

    if not all([device_short, variant, version]):
        parser.print_help()
        sys.exit(1)

    history_file = Path(f"data/history/{device_short}_{variant}.json")
    history = load_history(history_file)
    
    if not history.get('device'):
        history['device'] = get_display_name(device_short)
        history['device_id'] = device_short
        history['region'] = variant
        
        model_num = get_model_number(device_short, variant)
        if model_num == "Unknown" and version and "_" in version:
            # Try to extract from version string (e.g., PKG110_16...)
            extracted = version.split("_")[0]
            if extracted.isalnum() and len(extracted) > 3:
                model_num = extracted
        
        history['model'] = model_num
    
    is_new = update_history_entry(
        history,
        version,
        int(arb),
        int(major),
        int(minor),
        args.historical,
        md5=args.md5,
        package_type=package_type,
        ota_version=args.ota_version,
        allow_arb_decrease=args.allow_arb_decrease,
    )
    save_history(history_file, history)
    
    if is_new:
        print(f"Added new version: {version}")
        # Write to GITHUB_OUTPUT if available
        import os
        if "GITHUB_OUTPUT" in os.environ:
            with open(os.environ["GITHUB_OUTPUT"], "a") as f:
                f.write("is_new=true\n")
    else:
        print(f"Updated existing version: {version}")

if __name__ == '__main__':
    main()
