"""Local ZIP ARB checker tests (best-effort over parseable partitions)."""

import hashlib
import zipfile

import pytest

import check_local_zip as mod

VERSION = "CPH2747_17.0.2.301(EX01)"
SEED = "CPH2747_11.C.86_1860_202611250543"
FOREIGN_SEED = "CPH2653_11.H.10_3100_202612081708"
OTHER_OWN_SEED = "CPH2747_11.C.80_1800_202610290518"
PARSE = {
    b"xbl0": {"arb": 0, "major": 4, "minor": 0},
    b"tz1": {"arb": 1, "major": 4, "minor": 0},
    b"uefi2": {"arb": 2, "major": 4, "minor": 0},
}


class FakeManifest:
    def __init__(self, names):
        self.partitions = [
            type("P", (), {"partition_name": n, "operations": []})()
            for n in names
        ]


def make_zip(tmp_path, metadata=None, name="ota.zip"):
    path = tmp_path / name
    meta = metadata if metadata is not None else {
        "ota_version": SEED,
        "version_name": VERSION,
        "pre-device": "OP15",
        "product_name": "OnePlus 15",
        "post-build": "CPH2747_17.0.2.301",
    }
    with zipfile.ZipFile(path, "w") as archive:
        if meta:
            body = "".join(f"{k}={v}\n" for k, v in meta.items())
            archive.writestr("META-INF/com/android/metadata", body)
        archive.writestr("payload.bin", b"placeholder")
    return path


def fake_extract_factory(blobs, fail=()):
    def extract(zip_path, tools_dir, output_dir, name):
        if name in fail:
            raise mod.LocalArbError(f"Could not extract {name}")
        out = output_dir / f"{name}.img"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(blobs.get(name, b"junk"))
        return out
    return extract


def run_analyze(tmp_path, monkeypatch, names, blobs, metadata=None,
                fail=(), **kwargs):
    zip_path = make_zip(tmp_path, metadata)
    monkeypatch.setattr(mod, "manifest_from_zip",
                        lambda p: FakeManifest(names))
    monkeypatch.setattr(mod, "parse_elf64_arb",
                        lambda data: PARSE.get(data))
    monkeypatch.setattr(mod, "extract_partition",
                        fake_extract_factory(blobs, fail=fail))
    return mod.analyze_zip(zip_path, tmp_path / "tools",
                           tmp_path / "out", **kwargs), zip_path


def test_checks_all_present_candidates_and_takes_max(tmp_path, monkeypatch):
    blobs = {"xbl_config": b"xbl0", "tz": b"tz1", "uefi": b"uefi2",
             "abl": b"elf32-junk"}
    result, zip_path = run_analyze(
        tmp_path, monkeypatch,
        ["xbl_config", "tz", "uefi", "abl", "boot"], blobs,
        version=VERSION, expected_ota=SEED)
    assert result["arb_index"] == "2"
    assert result["partition"] == "uefi"
    assert result["partitions"] == {"xbl_config": 0, "tz": 1, "uefi": 2}
    assert result["ota_version"] == SEED
    assert result["ota_metadata"]["ota_version"] == SEED
    assert result["ota_metadata"]["version_name"] == VERSION
    assert result["ota_metadata"]["pre-device"] == "OP15"
    assert result["md5"] == hashlib.md5(zip_path.read_bytes()).hexdigest()


def test_known_unparseable_abl_and_xbl_config_skipped(tmp_path, monkeypatch):
    result, _ = run_analyze(
        tmp_path, monkeypatch, ["xbl_config", "tz", "abl"],
        {"xbl_config": b"mbn-junk", "tz": b"tz1", "abl": b"elf32-junk"},
        version=VERSION, expected_ota=SEED)
    assert result["partitions"] == {"tz": 1}


def test_tz_present_unparseable_fails_closed(tmp_path, monkeypatch):
    with pytest.raises(mod.LocalArbError):
        run_analyze(
        tmp_path, monkeypatch, ["xbl_config", "tz"],
            {"xbl_config": b"xbl0", "tz": b"junk"})


def test_other_present_unparseable_is_skipped(tmp_path, monkeypatch):
    result, _ = run_analyze(
        tmp_path, monkeypatch, ["xbl_config", "uefi"],
        {"xbl_config": b"xbl0", "uefi": b"junk"})
    assert result["arb_index"] == "0"
    assert result["partitions"] == {"xbl_config": 0}


def test_extraction_failure_fails_closed(tmp_path, monkeypatch):
    with pytest.raises(mod.LocalArbError):
        run_analyze(
        tmp_path, monkeypatch, ["xbl_config", "tz"],
            {"xbl_config": b"xbl0", "tz": b"tz1"}, fail=["tz"])


def test_all_extractions_failing_fails_closed(tmp_path, monkeypatch):
    with pytest.raises(mod.LocalArbError, match="Could not extract"):
        run_analyze(tmp_path, monkeypatch, ["xbl_config", "tz"],
                    {"xbl_config": b"xbl0", "tz": b"tz1"},
                    fail=["xbl_config", "tz"])


def test_legacy_unparseable_hyp_uses_parseable_partitions(tmp_path,
                                                           monkeypatch):
    result, _ = run_analyze(
        tmp_path, monkeypatch,
        ["xbl_config", "tz", "xbl", "abl", "uefi", "hyp"],
        {"xbl_config": b"xbl0", "tz": b"tz1", "xbl": b"junk",
         "abl": b"abl", "uefi": b"junk", "hyp": b"hyp-legacy"})
    assert result["arb_index"] == "1"
    assert result["partition"] == "tz"
    assert result["partitions"] == {"xbl_config": 0, "tz": 1}


def test_no_candidate_partitions_fails_closed(tmp_path, monkeypatch):
    with pytest.raises(mod.LocalArbError, match="No ARB candidate"):
        run_analyze(tmp_path, monkeypatch, ["boot", "system"], {})


def test_only_unparseable_abl_fails_closed(tmp_path, monkeypatch):
    with pytest.raises(mod.LocalArbError, match="any candidate"):
        run_analyze(tmp_path, monkeypatch, ["abl"], {"abl": b"elf32"})


def test_missing_seed_fails_closed(tmp_path, monkeypatch):
    with pytest.raises(mod.LocalArbError, match="no OTA build seed"):
        run_analyze(tmp_path, monkeypatch, ["xbl_config"],
                    {"xbl_config": b"xbl0"},
                    metadata={"version_name": VERSION})


def test_malformed_seed_fails_closed(tmp_path, monkeypatch):
    with pytest.raises(mod.LocalArbError, match="Malformed"):
        run_analyze(tmp_path, monkeypatch, ["xbl_config"],
                    {"xbl_config": b"xbl0"},
                    metadata={"ota_version": "seed", "version_name": VERSION})


def test_expected_ota_mismatch_fails_closed(tmp_path, monkeypatch):
    with pytest.raises(mod.LocalArbError, match="identity mismatch"):
        run_analyze(tmp_path, monkeypatch, ["xbl_config"],
                    {"xbl_config": b"xbl0"}, expected_ota=OTHER_OWN_SEED)


def test_foreign_seed_model_fails_closed(tmp_path, monkeypatch):
    with pytest.raises(mod.LocalArbError, match="seed model"):
        run_analyze(tmp_path, monkeypatch, ["xbl_config"],
                    {"xbl_config": b"xbl0"},
                    metadata={"ota_version": FOREIGN_SEED,
                              "version_name": VERSION},
                    version=VERSION)


def test_version_name_mismatch_fails_closed(tmp_path, monkeypatch):
    with pytest.raises(mod.LocalArbError, match="version_name"):
        run_analyze(tmp_path, monkeypatch, ["xbl_config"],
                    {"xbl_config": b"xbl0"},
                    metadata={"ota_version": SEED,
                              "version_name": "CPH2747_17.0.1.100(EX01)"},
                    version=VERSION)


def test_expected_md5_mismatch_fails_closed(tmp_path, monkeypatch):
    with pytest.raises(mod.LocalArbError, match="MD5 mismatch"):
        run_analyze(tmp_path, monkeypatch, ["xbl_config"],
                    {"xbl_config": b"xbl0"}, expected_md5="0" * 32)


def test_missing_ota_metadata_entry_fails_closed(tmp_path, monkeypatch):
    zip_path = make_zip(tmp_path, metadata={})
    with pytest.raises(mod.LocalArbError, match="Could not read OTA metadata"):
        mod.analyze_zip(zip_path, tmp_path / "tools", tmp_path / "out")


def test_expected_ota_channel_letter_alias_accepted():
    # Springer A.10 vs package metadata C.10, same build/timestamp.
    seed = mod.validate_metadata(
        {"ota_version": "CPH2841_11.C.10_1100_202610181148",
         "version_name": "CPH2841_17.0.0.101(EX01)"},
        version="CPH2841_17.0.0.101(EX01)",
        expected_ota="CPH2841_11.A.10_1100_202610181148")
    assert seed == "CPH2841_11.C.10_1100_202610181148"


def test_validate_metadata_legacy_oxygen_seed_alias():
    # OnePlus 7 GLO full-download fallback: package metadata carries
    # the legacy Oxygen seed, Springer the modern one, same build.
    metadata = {
        "ota_version": "OnePlus7Oxygen_14.P.41_GLO_4410_2303231755",
        "version_name": "GM1905_11_H.41",
    }
    seed = mod.validate_metadata(
        metadata, version="GM1905_11_H.41",
        expected_ota="GM1905_11.H.41_4410_202303231755")
    assert seed.startswith("OnePlus7Oxygen")
    with pytest.raises(mod.LocalArbError, match="identity mismatch"):
        mod.validate_metadata(
            metadata, version="GM1905_11_H.41",
            expected_ota="GM1905_11.H.40_4400_202302010000")


def test_dead_models_check_xbl_config_only():
    from arb_parser import xbl_only
    assert xbl_only("KB2005_14.0.0.603(EX01)")
    assert not xbl_only("CPH2747_17.0.2.301(EX01)")
