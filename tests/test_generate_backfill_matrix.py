import json

from generate_backfill_matrix import (
    filter_checked_entries,
    parse_max_versions,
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
