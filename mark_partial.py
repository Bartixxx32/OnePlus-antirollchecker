"""Downgrade an ARB 0 from an xbl_config-only check (.img/.7z) to unknown."""
import json

with open("result.json") as f:
    result = json.load(f)
if str(result.get("arb_index")).strip() == "0":
    result.update(arb_index="-1", arb_detected=False, partial=True)
    with open("result.json", "w") as f:
        json.dump(result, f)
