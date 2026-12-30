import json

import generate_backfill_matrix
from generate_backfill_matrix import (
    build_backfill_entries,
    filter_checked_entries,
    parse_max_versions,
    select_unchecked_versions,
    select_versions,
    split_into_shards,
)


class TestParseMaxVersions:
    def test_numeric_value(self):
        assert parse_max_versions("10") == 10

    def test_zero_means_all(self):
        assert parse_max_versions("0") is None

    def test_all_keywords_mean_all(self):
        assert parse_max_versions("all") is None
        assert parse_max_versions("wszystko") is None
        assert parse_max_versions("") is None

    def test_invalid_value_uses_default(self):
        assert parse_max_versions("abc") == 10

    def test_negative_means_all(self):
        assert parse_max_versions("-3") is None


class TestSelectVersions:
    def test_takes_newest_n(self):
        versions = ["v5", "v4", "v3", "v2", "v1"]

        assert select_versions(versions, 2) == ["v5", "v4"]

    def test_none_returns_all(self):
        versions = ["v5", "v4", "v3"]

        assert select_versions(versions, None) == versions

    def test_zero_returns_all(self):
        versions = ["v5", "v4", "v3"]

        assert select_versions(versions, 0) == versions

    def test_more_than_available_returns_all(self):
        versions = ["v2", "v1"]

        assert select_versions(versions, 10) == versions


class TestSplitIntoShards:
    def test_splits_all_items_without_loss_or_duplication(self):
        items = list(range(10))

        shards = split_into_shards(items, 4)

        assert [len(shard) for shard in shards] == [3, 3, 2, 2]
        assert sorted(item for shard in shards for item in shard) == items

    def test_empty_input_produces_empty_shards(self):
        assert split_into_shards([], 4) == [[], [], [], []]

    def test_single_shard_keeps_everything_together(self):
        items = ["a", "b", "c"]

        assert split_into_shards(items, 1) == [items]


class TestFilterCheckedEntries:
    def test_drops_checked_keeps_missing_and_unknown(self, tmp_path):
        (tmp_path / "13_IN.json").write_text(json.dumps({"history": [
            {"version": "v2", "arb": 1},
            {"version": "v1", "arb": -1},
        ]}))
        entries = [
            {"device": "13", "variant": "IN", "version": "v3"},
            {"device": "13", "variant": "IN", "version": "v2"},
            {"device": "13", "variant": "IN", "version": "v1"},
            {"device": "13", "variant": "EU", "version": "v2"},
        ]

        kept = filter_checked_entries(entries, history_dir=str(tmp_path))

        assert [e["version"] for e in kept] == ["v3", "v1", "v2"]


class TestFilterBeforeSelect:
    def test_select_unchecked_reaches_older_missing(self):
        versions = [f"v{i}" for i in range(12, 0, -1)]
        checked = {f"v{i}" for i in range(12, 2, -1)}

        assert select_unchecked_versions(versions, checked, 10) == ["v2", "v1"]

    def _setup_springer(self, monkeypatch, tmp_path, history):
        (tmp_path / "13_IN.json").write_text(json.dumps({"history": history}))
        monkeypatch.setattr(
            generate_backfill_matrix, "DEVICE_METADATA",
            {"13": {"name": "OnePlus 13", "models": {"IN": "CPH2649"}}},
        )
        versions = [f"v{i}" for i in range(12, 0, -1)]
        monkeypatch.setattr(
            generate_backfill_matrix, "get_springer_versions",
            lambda *args, **kwargs: (versions, None),
        )

    def test_backfill_reaches_older_missing_when_newest_checked(
        self, monkeypatch, tmp_path
    ):
        history = [{"version": f"v{i}", "arb": 1} for i in range(12, 2, -1)]
        self._setup_springer(monkeypatch, tmp_path, history)

        entries = build_backfill_entries(
            max_versions=10, history_dir=str(tmp_path)
        )

        assert [e["version"] for e in entries] == ["v2", "v1"]

    def test_unknown_arb_counts_as_missing_and_takes_slot(
        self, monkeypatch, tmp_path
    ):
        history = [{"version": f"v{i}", "arb": 1} for i in range(12, 3, -1)]
        history.append({"version": "v3", "arb": -1})
        self._setup_springer(monkeypatch, tmp_path, history)

        entries = build_backfill_entries(
            max_versions=2, history_dir=str(tmp_path)
        )

        assert [e["version"] for e in entries] == ["v3", "v2"]

    def test_force_recheck_selects_newest(self, monkeypatch, tmp_path):
        history = [{"version": f"v{i}", "arb": 1} for i in range(12, 2, -1)]
        self._setup_springer(monkeypatch, tmp_path, history)

        entries = build_backfill_entries(
            max_versions=3, skip_checked=False, history_dir=str(tmp_path)
        )

        assert [e["version"] for e in entries] == ["v12", "v11", "v10"]

    def test_ou_na_filters_before_select(self, monkeypatch, tmp_path):
        (tmp_path / "13_NA.json").write_text(json.dumps({"history": [
            {"version": "v3", "arb": 1},
            {"version": "v2", "arb": 1},
        ]}))
        monkeypatch.setattr(
            generate_backfill_matrix, "DEVICE_METADATA",
            {"13": {"name": "OnePlus 13", "models": {"NA": "CPH2655"}}},
        )
        packages = [
            {"version": f"v{i}", "url": f"https://example.test/v{i}.zip"}
            for i in (3, 2, 1)
        ]
        monkeypatch.setattr(
            generate_backfill_matrix, "get_na_packages",
            lambda *args, **kwargs: packages,
        )

        entries = build_backfill_entries(
            max_versions=2, history_dir=str(tmp_path)
        )

        assert [e["version"] for e in entries] == ["v1"]
