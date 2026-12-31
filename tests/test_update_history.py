import json
import os
import pytest
import tempfile
from pathlib import Path
from unittest.mock import patch, MagicMock
from update_history import (
    load_history,
    normalize_package_type,
    save_history,
    update_history_entry,
)


class TestLoadHistory:
    def test_load_existing_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = Path(tmpdir) / "test.json"
            data = {"history": [{"version": "1.0"}]}
            with open(file_path, "w") as f:
                json.dump(data, f)
            result = load_history(file_path)
            assert result == data

    def test_load_non_existent_file(self):
        result = load_history(Path("/nonexistent/path.json"))
        assert result == {"history": []}

    def test_load_empty_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = Path(tmpdir) / "empty.json"
            with open(file_path, "w") as f:
                f.write("{}")
            result = load_history(file_path)
            assert result == {}


class TestSaveHistory:
    def test_save_creates_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = Path(tmpdir) / "nested" / "test.json"
            data = {"history": [{"version": "1.0"}]}
            save_history(file_path, data)
            assert file_path.exists()
            with open(file_path) as f:
                assert json.load(f) == data

    def test_save_overwrites_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = Path(tmpdir) / "test.json"
            with open(file_path, "w") as f:
                json.dump({"old": "data"}, f)
            data = {"history": [{"version": "2.0"}]}
            save_history(file_path, data)
            with open(file_path) as f:
                assert json.load(f) == data


class TestUpdateHistoryEntry:
    def test_add_new_version_as_current(self):
        history = {"history": []}
        added_new = update_history_entry(history, "14.0.0.800", 0, 3, 1, is_historical=False)
        assert added_new is True
        assert len(history["history"]) == 1
        entry = history["history"][0]
        assert entry["version"] == "14.0.0.800"
        assert entry["arb"] == 0
        assert entry["major"] == 3
        assert entry["minor"] == 1
        assert entry["status"] == "current"
        assert "first_seen" in entry
        assert "last_checked" in entry

    def test_add_new_version_with_md5(self):
        history = {"history": []}
        update_history_entry(history, "14.0.0.800", 0, 3, 1, md5="abc123")
        assert history["history"][0]["md5"] == "abc123"

    def test_add_existing_version_returns_false(self):
        history = {"history": [{"version": "14.0.0.800", "arb": 0, "major": 3, "minor": 1,
                                "first_seen": "2024-01-01", "last_checked": "2024-01-01",
                                "status": "current", "md5": "oldmd5"}]}
        result = update_history_entry(history, "14.0.0.800", 0, 3, 1)
        assert result is False

    def test_add_existing_updates_last_checked(self):
        history = {"history": [{"version": "14.0.0.800", "arb": 0, "major": 3, "minor": 1,
                                "first_seen": "2024-01-01", "last_checked": "2024-01-01",
                                "status": "current"}]}
        update_history_entry(history, "14.0.0.800", 0, 3, 1)
        assert history["history"][0]["last_checked"] != "2024-01-01"

    def test_new_current_archives_old(self):
        history = {"history": [{"version": "14.0.0.700", "arb": 0, "major": 3, "minor": 1,
                                "first_seen": "2024-01-01", "last_checked": "2024-01-01",
                                "status": "current"}]}
        update_history_entry(history, "14.0.0.800", 0, 3, 1)
        statuses = {e["version"]: e["status"] for e in history["history"]}
        assert statuses["14.0.0.800"] == "current"
        assert statuses["14.0.0.700"] == "archived"

    def test_historical_entry_does_not_archive(self):
        history = {"history": [{"version": "14.0.0.700", "arb": 0, "major": 3, "minor": 1,
                                "first_seen": "2024-01-01", "last_checked": "2024-01-01",
                                "status": "current"}]}
        update_history_entry(history, "13.0.0.500", 1, 2, 1, is_historical=True)
        assert history["history"][0]["status"] == "current"

    def test_warning_on_md5_change(self, capsys):
        history = {"history": [{"version": "14.0.0.800", "arb": 0, "major": 3, "minor": 1,
                                "first_seen": "2024-01-01", "last_checked": "2024-01-01",
                                "status": "current", "md5": "oldmd5"}]}
        update_history_entry(history, "14.0.0.800", 0, 3, 1, md5="newmd5")
        captured = capsys.readouterr()
        assert "WARNING" in captured.out
        assert "MD5 changed" in captured.out

    def test_no_warning_on_first_md5(self, capsys):
        history = {"history": [{"version": "14.0.0.800", "arb": 0, "major": 3, "minor": 1,
                                "first_seen": "2024-01-01", "last_checked": "2024-01-01",
                                "status": "current"}]}
        update_history_entry(history, "14.0.0.800", 0, 3, 1, md5="firstmd5")
        captured = capsys.readouterr()
        assert "WARNING" not in captured.out

    def test_sort_current_first(self):
        history = {"history": [
            {"version": "14.0.0.700", "arb": 0, "major": 3, "minor": 1,
             "first_seen": "2024-02-01", "last_checked": "2024-02-01", "status": "archived"},
        ]}
        update_history_entry(history, "14.0.0.800", 0, 3, 1)
        assert history["history"][0]["status"] == "current"
        assert history["history"][0]["version"] == "14.0.0.800"

    def test_historical_entry_appended_not_inserted(self):
        history = {"history": [
            {"version": "14.0.0.800", "arb": 0, "major": 3, "minor": 1,
             "first_seen": "2024-01-01", "last_checked": "2024-01-01", "status": "current"},
        ]}
        update_history_entry(history, "13.0.0.500", 1, 2, 0, is_historical=True)
        assert history["history"][-1]["version"] == "13.0.0.500"

    def test_new_entry_stores_incremental_package_type(self):
        history = {"history": []}
        update_history_entry(
            history, "16.0.2.401", 0, 3, 0,
            package_type="incremental",
        )

        entry = history["history"][0]
        assert entry["package_type"] == "incremental"
        assert entry["arb_detected"] is True

    def test_unknown_arb_is_stored_as_undetected(self):
        history = {"history": []}
        update_history_entry(history, "14.0.0.1902(EX01)", -1, -1, -1)

        entry = history["history"][0]
        assert entry["arb"] == -1
        assert entry["arb_detected"] is False

    def test_existing_unknown_arb_can_be_recovered(self):
        history = {"history": [{
            "version": "14.0.0.1902(EX01)",
            "arb": -1,
            "major": -1,
            "minor": -1,
            "arb_detected": False,
            "first_seen": "2024-01-01",
            "last_checked": "2024-01-01",
            "status": "current",
        }]}
        update_history_entry(history, "14.0.0.1902(EX01)", 0, 3, 0)

        entry = history["history"][0]
        assert entry["arb"] == 0
        assert entry["arb_detected"] is True

    def test_existing_entry_learns_package_type(self):
        history = {"history": [{
            "version": "16.0.2.401",
            "arb": 0,
            "major": 3,
            "minor": 0,
            "first_seen": "2024-01-01",
            "last_checked": "2024-01-01",
            "status": "current",
        }]}
        update_history_entry(
            history, "16.0.2.401", 0, 3, 0,
            package_type="incremental",
        )

        assert history["history"][0]["package_type"] == "incremental"

    def test_package_type_normalization(self):
        assert normalize_package_type("incremental") == "incremental"
        assert normalize_package_type("FULL") == "full"
        assert normalize_package_type("unknown") is None
        assert normalize_package_type(None) is None


class TestArbCorrectionUpwards:
    def test_existing_arb_raised_but_never_lowered(self):
        history = {"history": [{
            "version": "PYB110_17.0.2.302(CN01)", "arb": 0, "major": 4,
            "minor": 0, "first_seen": "2026-12-21",
            "last_checked": "2026-12-21", "status": "current",
        }]}
        update_history_entry(history, "PYB110_17.0.2.302(CN01)", 1, 4, 0)
        assert history["history"][0]["arb"] == 1
        update_history_entry(history, "PYB110_17.0.2.302(CN01)", 0, 4, 0)
        assert history["history"][0]["arb"] == 1


class TestCachePoisoningGuard:
    """2026-12-30: foreign ota_version seed flipped OP15 EU to ARB 1."""

    def _history(self):
        return {"history": [{
            "version": "CPH2747_17.0.2.301(EX01)", "arb": 0, "major": 3,
            "minor": 0, "arb_detected": True, "first_seen": "2026-12-01",
            "last_checked": "2026-12-01", "status": "current",
            "md5": "f" * 32,
            "ota_version": "CPH2747_11.C.86_1860_202611250543"}]}

    def test_foreign_seed_does_not_raise_arb(self):
        history = self._history()
        update_history_entry(
            history, "CPH2747_17.0.2.301(EX01)", 1, 3, 0,
            md5="f" * 32,
            ota_version="CPH2653_11.H.10_3100_202612081708")
        entry = history["history"][0]
        assert entry["arb"] == 0
        assert entry["ota_version"].startswith("CPH2747")

    def test_foreign_seed_new_entry_is_undetected(self):
        history = {"history": []}
        update_history_entry(
            history, "CPH2747_17.0.2.301(EX01)", 1, 3, 0,
            ota_version="CPH2653_11.H.10_3100_202612081708")
        entry = history["history"][0]
        assert entry["arb"] == -1
        assert entry["arb_detected"] is False
        assert "ota_version" not in entry

    def test_own_seed_still_raises_arb(self):
        # Legit tz-only bump (OP16 style) must still be recorded.
        history = self._history()
        update_history_entry(
            history, "CPH2747_17.0.2.301(EX01)", 1, 3, 0,
            ota_version="CPH2747_11.C.86_1860_202611250543")
        assert history["history"][0]["arb"] == 1

    def test_eea_suffix_is_same_model(self):
        history = {"history": []}
        update_history_entry(
            history, "CPH2609_16.0.5.1302(EX01)", 1, 2, 0,
            ota_version="CPH2609EEA_11.F.34_3400_202612010000")
        entry = history["history"][0]
        assert entry["arb"] == 1
        assert entry["ota_version"].startswith("CPH2609EEA")

    def test_malformed_seed_new_entry_is_undetected(self):
        history = {"history": []}
        update_history_entry(
            history, "CPH2747_17.0.2.301(EX01)", 1, 3, 0,
            ota_version="not-a-build-seed")
        entry = history["history"][0]
        assert entry["arb"] == -1
        assert entry["arb_detected"] is False
        assert "ota_version" not in entry

    def test_malformed_seed_does_not_change_existing(self):
        history = self._history()
        update_history_entry(
            history, "CPH2747_17.0.2.301(EX01)", 1, 3, 0,
            md5="f" * 32, ota_version="seed-without-model")
        entry = history["history"][0]
        assert entry["arb"] == 0
        assert entry["ota_version"] == "CPH2747_11.C.86_1860_202611250543"


class TestControlledArbDecrease:
    def _history(self):
        return {"history": [{
            "version": "CPH2747_17.0.2.301(EX01)", "arb": 1, "major": 3,
            "minor": 0, "arb_detected": True, "first_seen": "2026-12-01",
            "last_checked": "2026-12-01", "status": "current",
            "md5": "f" * 32,
            "ota_version": "CPH2747_11.C.86_1860_202611250543"}]}

    def test_decrease_requires_explicit_flag(self):
        history = self._history()
        update_history_entry(
            history, "CPH2747_17.0.2.301(EX01)", 0, 3, 0,
            md5="f" * 32,
            ota_version="CPH2747_11.C.86_1860_202611250543")
        assert history["history"][0]["arb"] == 1

    def test_controlled_decrease_with_matching_seed_and_md5(self):
        history = self._history()
        update_history_entry(
            history, "CPH2747_17.0.2.301(EX01)", 0, 3, 0,
            md5="f" * 32,
            ota_version="CPH2747_11.C.86_1860_202611250543",
            allow_arb_decrease=True)
        entry = history["history"][0]
        assert entry["arb"] == 0
        assert entry["arb_detected"] is True

    def test_decrease_refused_with_different_seed(self):
        history = self._history()
        update_history_entry(
            history, "CPH2747_17.0.2.301(EX01)", 0, 3, 0,
            md5="f" * 32,
            ota_version="CPH2747_11.C.80_1800_202610290518",
            allow_arb_decrease=True)
        assert history["history"][0]["arb"] == 1

    def test_decrease_refused_with_different_md5(self):
        history = self._history()
        update_history_entry(
            history, "CPH2747_17.0.2.301(EX01)", 0, 3, 0,
            md5="e" * 32,
            ota_version="CPH2747_11.C.86_1860_202611250543",
            allow_arb_decrease=True)
        assert history["history"][0]["arb"] == 1

    def test_decrease_refused_without_seed(self):
        history = self._history()
        update_history_entry(
            history, "CPH2747_17.0.2.301(EX01)", 0, 3, 0,
            md5="f" * 32, allow_arb_decrease=True)
        assert history["history"][0]["arb"] == 1

    def test_decrease_repairs_poisoned_entry_with_matching_package(self):
        # History entries poisoned by a foreign seed can be repaired when
        # an operator supplies the real package seed and MD5.
        history = {"history": [{
            "version": "CPH2747_17.0.2.301(EX01)", "arb": 1, "major": 3,
            "minor": 0, "arb_detected": True, "first_seen": "2026-12-01",
            "last_checked": "2026-12-01", "status": "current",
            "md5": "f" * 32,
            "ota_version": "CPH2653_11.H.10_3100_202612081708"}]}
        update_history_entry(
            history, "CPH2747_17.0.2.301(EX01)", 0, 3, 0,
            md5="f" * 32,
            ota_version="CPH2747_11.C.86_1860_202611250543",
            allow_arb_decrease=True)
        entry = history["history"][0]
        assert entry["arb"] == 0
        assert entry["ota_version"] == "CPH2747_11.C.86_1860_202611250543"


class TestCurrentVersionRestoration:
    def test_archived_newer_version_promoted_on_live_check(self):
        history = {"history": [
            {
                "version": "IN2015_11_F.67", "arb": -1, "major": -1,
                "minor": -1, "arb_detected": False,
                "first_seen": "2026-12-30", "last_checked": "2026-12-30",
                "status": "current",
            },
            {
                "version": "IN2015_13.1.0.593(EX01)", "arb": -1,
                "major": -1, "minor": -1, "arb_detected": False,
                "first_seen": "2026-11-09", "last_checked": "2026-12-30",
                "status": "archived",
            },
        ]}
        update_history_entry(
            history, "IN2015_13.1.0.593(EX01)", -1, -1, -1)
        statuses = {e["version"]: e["status"] for e in history["history"]}
        assert statuses["IN2015_13.1.0.593(EX01)"] == "current"
        assert statuses["IN2015_11_F.67"] == "archived"

    def test_older_live_version_does_not_demote_current(self):
        history = {"history": [
            {
                "version": "IN2015_13.1.0.593(EX01)", "arb": -1,
                "major": -1, "minor": -1, "arb_detected": False,
                "first_seen": "2026-11-09", "last_checked": "2026-12-30",
                "status": "current",
            },
            {
                "version": "IN2015_11_F.67", "arb": -1, "major": -1,
                "minor": -1, "arb_detected": False,
                "first_seen": "2026-12-30", "last_checked": "2026-12-30",
                "status": "archived",
            },
        ]}
        update_history_entry(history, "IN2015_11_F.67", -1, -1, -1)
        statuses = {e["version"]: e["status"] for e in history["history"]}
        assert statuses["IN2015_13.1.0.593(EX01)"] == "current"
        assert statuses["IN2015_11_F.67"] == "archived"

    def test_older_new_version_is_added_as_archived(self):
        history = {"history": [{
            "version": "IN2015_13.1.0.593(EX01)", "arb": -1,
            "major": -1, "minor": -1, "arb_detected": False,
            "first_seen": "2026-11-09", "last_checked": "2026-12-30",
            "status": "current",
        }]}
        added = update_history_entry(history, "IN2015_11_F.67", -1, -1, -1)
        assert added is False
        statuses = {e["version"]: e["status"] for e in history["history"]}
        assert statuses["IN2015_13.1.0.593(EX01)"] == "current"
        assert statuses["IN2015_11_F.67"] == "archived"


def test_foreign_seed_does_not_touch_md5():
    history = {"history": [{"version": "ABC1_1", "arb": 1, "md5": "good",
                            "status": "current", "first_seen": "2026-01-01"}]}
    update_history_entry(history, "ABC1_1", 0, 3, 0,
                         ota_version="ZZZ9_11.A.1", md5="foreign")
    assert history["history"][0]["md5"] == "good"


def test_legacy_oxygen_seed_records_arb():
    history = {"history": []}
    update_history_entry(
        history, "GM1905_11_H.41", 1, 3, 0, md5="a" * 32,
        ota_version="OnePlus7Oxygen_14.P.41_GLO_4410_2303231755")
    entry = history["history"][0]
    assert entry["arb"] == 1
    assert "ota_version" not in entry
