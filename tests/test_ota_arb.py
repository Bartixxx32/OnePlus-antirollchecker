import lzma

from ota_arb import _decompress


class TestDecompress:
    def test_replace_is_passthrough(self):
        assert _decompress(b"raw-bytes", 0) == b"raw-bytes"

    def test_replace_xz(self):
        payload = b"xbl-config-image" * 32

        assert _decompress(lzma.compress(payload), 8) == payload

    def test_replace_bz(self):
        import bz2

        payload = b"xbl-config-image" * 32

        assert _decompress(bz2.compress(payload), 1) == payload

    def test_unknown_operation_returns_none(self):
        assert _decompress(b"data", 99) is None


class TestSelectMaxArb:
    def test_tz_bump_wins_over_xbl_config_zero(self):
        # OnePlus 16 17.0.2.302: xbl_config arb=0, tz arb=1.
        from ota_arb import select_max_arb
        results = {
            "xbl_config": {"arb": 0, "major": 4, "minor": 0,
                           "partition": "xbl_config"},
            "tz": {"arb": 1, "major": 4, "minor": 0, "partition": "tz"},
        }
        best = select_max_arb(results)
        assert best["arb"] == 1
        assert best["partition"] == "tz"

    def test_tie_keeps_xbl_config(self):
        from ota_arb import select_max_arb
        results = {
            "xbl_config": {"arb": 1, "major": 3, "minor": 0,
                           "partition": "xbl_config"},
            "tz": {"arb": 1, "major": 3, "minor": 0, "partition": "tz"},
        }
        assert select_max_arb(results)["partition"] == "xbl_config"
