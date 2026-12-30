#!/usr/bin/env python3
"""Report whether result.json is a manually hardcode-protected package.

Undetectable ARB is a manual flag from hardcode_rules (confirmed downgrade
brick reports), not an automatic parser result. This helper maps the package
metadata version/model to the hardcode_rules device id and checks only that
exact version, avoiding the old "any version of this model is hardcoded"
false positive.
"""

import argparse
import json
import sys
from pathlib import Path

from config import DEVICE_METADATA, OOS_MAPPING
from hardcode_rules import is_hardcode_protected


def _version_of(result):
    meta = result.get("ota_metadata") or {}
    for value in (
        meta.get("version_name"),
        meta.get("version_name_show"),
        meta.get("display-version"),
        result.get("version"),
    ):
        if value:
            return str(value).strip()
    return ""


def _model_prefixes(version):
    if not version:
        return set()
    if "_" in version:
        prefix = version.split("_", 1)[0].strip().upper()
    else:
        prefix = ""
    if not prefix:
        return set()
    prefixes = {prefix}
    if prefix.endswith("EEA"):
        prefixes.add(prefix[:-3])
    return prefixes


def is_result_hardcoded(result):
    version = _version_of(result)
    if not version:
        return False
    meta = result.get("ota_metadata") or {}
    product_names = {
        str(meta.get(key) or "").strip()
        for key in ("product_name", "pre-device")
        if meta.get(key)
    }
    prefixes = _model_prefixes(version)

    for device_id, device_meta in DEVICE_METADATA.items():
        models = {
            str(model).strip().upper()
            for model in (device_meta.get("models") or {}).values()
            if model
        }
        models_without_eea = {
            model[:-3] if model.endswith("EEA") else model for model in models
        }
        names = {
            str(device_meta.get("name") or "").strip(),
            str(device_id).strip(),
        }
        matches_model = bool(prefixes & (models | models_without_eea))
        matches_name = bool(product_names & names)
        if not (matches_model or matches_name):
            continue
        oos_key = OOS_MAPPING.get(device_id, device_id)
        if is_hardcode_protected(oos_key, version):
            return True
    return False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("result_file", nargs="?", default="result.json")
    args = parser.parse_args()
    result = {}
    path = Path(args.result_file)
    if path.exists():
        try:
            result = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            result = {}
    print(f"is_hardcoded={str(is_result_hardcoded(result)).lower()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
