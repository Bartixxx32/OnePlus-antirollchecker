import json
import re
from pathlib import Path
from typing import Dict, List, Optional
from config import DEVICE_METADATA, DEVICE_ORDER, OOS_MAPPING, HARDWARE_FEATURES
from hardcode_rules import is_hardcode_protected, version_sort_key

def load_history(file_path: Path) -> Dict:
    """Load history from a JSON file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}



def generate_database():
    """Generates a unified database.json from history files."""
    history_dir = Path("data/history")
    if not history_dir.exists():
        print("History directory not found.")
        return

    database = {}

    # Iterate over all JSON files in the history directory
    for file_path in history_dir.glob("*.json"):
        data = load_history(file_path)
        if not data:
            continue

        device_id_raw = data.get("device_id")
        # Resolve canonical ID if possible
        device_id = OOS_MAPPING.get(device_id_raw, device_id_raw)
        
        model = data.get("model")
        device_name = data.get("device")
        region = data.get("region")

        if not model:
            continue
            
        # Initialize model entry if not exists
        if model not in database:
            try:
                # Use raw device_id (e.g. "15", "Nord CE 3 Lite") for sorting as it matches DEVICE_ORDER
                order = DEVICE_ORDER.index(device_id_raw)
            except ValueError:
                order = 999
            
            database[model] = {
                "device_name": device_name,
                "device_order": order,
                "versions": {}
            }
        
        # Process history entries
        for entry in data.get("history", []):
            version_str = entry.get("version")
            if not version_str:
                continue

            if version_str not in database[model]["versions"]:
                arb_value = entry.get("arb", -1)
                arb_detected = entry.get("arb_detected")
                if arb_detected is None:
                    arb_detected = isinstance(arb_value, int) and arb_value >= 0
                database[model]["versions"][version_str] = {
                    "arb": arb_value,
                    "arb_detected": arb_detected,
                    "major": entry.get("major", -1),
                    "minor": entry.get("minor", -1),
                    "md5": entry.get("md5"),
                    "ota_version": entry.get("ota_version"),
                    "package_type": entry.get("package_type"),
                    "is_incremental": entry.get("package_type") == "incremental",
                    "first_seen": entry.get("first_seen"),
                    "last_checked": entry.get("last_checked"),
                    "status": entry.get("status"),
                    "is_hardcoded": is_hardcode_protected(device_id, version_str),
                    "regions": [region]
                }
            else:
                existing = database[model]["versions"][version_str]
                new_package_type = entry.get("package_type")
                if entry.get("ota_version") and not existing.get("ota_version"):
                    existing["ota_version"] = entry["ota_version"]
                if new_package_type and not existing.get("package_type"):
                    existing["package_type"] = new_package_type
                    existing["is_incremental"] = new_package_type == "incremental"
                if region not in existing["regions"]:
                    existing["regions"].append(region)
                    existing_md5 = existing.get("md5")
                    new_md5 = entry.get("md5")
                    # Keep "md5" as a plain string (Android app expects String?).
                    # Per-region hashes go into a separate "md5_by_region" field.
                    if existing_md5 and new_md5 and existing_md5 != new_md5:
                        md5_map = existing.setdefault("md5_by_region", {})
                        for r in existing["regions"]:
                            if r != region and r not in md5_map:
                                md5_map[r] = existing_md5
                        md5_map[region] = new_md5

    # Output versions as an ordered dict keyed by version string (descending order).
    # This maintains backwards compatibility with the Android app which expects
    # Map<String, VersionData>. Python dicts preserve insertion order (3.7+),
    # so the JSON will be sorted correctly for the web frontend as well.
    output_database = {}
    for model, model_data in sorted(database.items()):
        sorted_version_keys = sorted(
            model_data["versions"].keys(),
            key=version_sort_key,
            reverse=True
        )
        sorted_versions_dict = {
            v: model_data["versions"][v]
            for v in sorted_version_keys
        }
        features = HARDWARE_FEATURES.get(model, {})
        output_database[model] = {
            "device_name": model_data["device_name"],
            "device_order": model_data["device_order"],
            "expect_esim": features.get("expect_esim", False),
            "expect_barometer": features.get("expect_barometer", False),
            "versions": sorted_versions_dict
        }

    # Write to database.json
    output_path = Path("data/database.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(output_database, f, indent=2)
    
    print(f"Generated {output_path} with {len(output_database)} models.")

if __name__ == "__main__":
    generate_database()
