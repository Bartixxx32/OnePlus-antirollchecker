import importlib.util
import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

from config import DEVICE_METADATA


def _load_resolve_device():
    bot_path = Path(__file__).resolve().parent.parent / "bot" / "bot_listener.py"
    stubs = {
        "aiohttp": MagicMock(),
        "telegram": MagicMock(),
        "telegram.ext": MagicMock(),
    }
    with patch.dict(sys.modules, stubs):
        spec = importlib.util.spec_from_file_location("bot_listener_under_test", bot_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module.resolve_device


resolve_device = _load_resolve_device()


class TestResolveDevice:
    def test_find_x9_ultra_jp_suffix(self):
        did, name, region = resolve_device("Find X9 Ultra JP", DEVICE_METADATA)
        assert (did, name, region) == ("Find X9 Ultra", "Oppo Find X9 Ultra", "JP")

    def test_find_x9_ultra_my_suffix(self):
        did, name, region = resolve_device("Oppo Find X9 Ultra MY", DEVICE_METADATA)
        assert (did, name, region) == ("Find X9 Ultra", "Oppo Find X9 Ultra", "MY")

    def test_find_x9_ultra_default_region(self):
        did, name, region = resolve_device("Find X9 Ultra", DEVICE_METADATA)
        assert (did, name, region) == ("Find X9 Ultra", "Oppo Find X9 Ultra", "EU")

    def test_find_x9_ultra_satellite_exact_name(self):
        did, name, region = resolve_device("Oppo Find X9 Ultra Satellite", DEVICE_METADATA)
        assert (did, name, region) == (
            "Find X9 Ultra Satellite",
            "Oppo Find X9 Ultra Satellite",
            "CN",
        )

    def test_find_x9_ultra_satellite_by_model(self):
        did, name, region = resolve_device("PMA120", DEVICE_METADATA)
        assert (did, name, region) == (
            "Find X9 Ultra Satellite",
            "Oppo Find X9 Ultra Satellite",
            "CN",
        )

    def test_device_without_standard_default_region_falls_back(self):
        did, name, region = resolve_device("Find N3", DEVICE_METADATA)
        assert did == "Find N3"
        assert name == "Oppo Find N3"
        assert region in DEVICE_METADATA["Find N3"]["models"]

    def test_unsupported_explicit_region_returns_none(self):
        did, name, region = resolve_device("OnePlus 15 JP", DEVICE_METADATA)
        assert (did, name, region) == ("15", "OnePlus 15", None)

    def test_unsupported_explicit_region_with_model_number_returns_none(self):
        did, name, region = resolve_device("PMA120 JP", DEVICE_METADATA)
        assert (did, name, region) == (
            "Find X9 Ultra Satellite",
            "Oppo Find X9 Ultra Satellite",
            None,
        )

    def test_partial_query_prefers_name_containing_query(self):
        did, name, region = resolve_device("oppo find x9 ultra sat", DEVICE_METADATA)
        assert (did, name, region) == (
            "Find X9 Ultra Satellite",
            "Oppo Find X9 Ultra Satellite",
            "CN",
        )

    def test_new_springer_devices_resolve(self):
        assert resolve_device("Oppo Reno16 EU", DEVICE_METADATA) == (
            "Reno16", "Oppo Reno16", "EU")
        assert resolve_device("Find N6 JP", DEVICE_METADATA) == (
            "Find N6", "Oppo Find N6", "JP")
        assert resolve_device("Nord CE6", DEVICE_METADATA)[0] == "Nord CE6"
        assert resolve_device("Turbo 6V", DEVICE_METADATA)[0] == "Turbo 6V"
