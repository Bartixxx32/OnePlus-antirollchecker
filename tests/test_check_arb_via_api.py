"""Identity, retry and fallback policy for check_arb_via_api."""
import hashlib
import json
from unittest.mock import patch

import pytest
import requests

import check_arb_via_api as mod

VERSION = "CPH2747_17.0.2.301(EX01)"
SEED = "CPH2747_11.C.86_1860_202611250543"
FOREIGN_SEED = "CPH2653_11.H.10_3100_202612081708"
OTHER_OWN_SEED = "CPH2747_11.C.80_1800_202610290518"
MD5 = "f" * 32


class FakeResponse:
    def __init__(self, status_code=200, content=b"", headers=None, data=None):
        self.status_code = status_code
        self.content = content
        self.headers = headers or {}
        self._data = data or {}

    def json(self):
        return self._data

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(str(self.status_code), response=self)


class FakeSession:
    """queue: list of FakeResponse/exception, or callable(method,url,kw)."""

    def __init__(self, queue):
        self.queue = queue
        self.calls = []

    def request(self, method, url, **kwargs):
        self.calls.append((method, url, kwargs))
        if callable(self.queue):
            return self.queue(method, url, kwargs)
        item = self.queue.pop(0)
        if isinstance(item, Exception):
            raise item
        return item


@pytest.fixture(autouse=True)
def no_sleep():
    with patch.object(mod.time, "sleep"):
        yield


def v2_data(**overrides):
    data = {
        "arb_index": "1", "arb_detected": True,
        "major": "4", "minor": "0", "partition": "tz",
        "partitions": {"tz": 1, "xbl_config": 0},
        "md5": MD5, "ota_version": SEED,
    }
    data.update(overrides)
    return data


def v2_ok(**overrides):
    return FakeResponse(data=v2_data(**overrides))


@pytest.mark.parametrize("status", [408, 429, 502, 503, 504])
def test_v2_retries_transient_status(status):
    session = FakeSession([FakeResponse(status), FakeResponse(status),
                           v2_ok()])
    result = mod.check_arb_via_v2("16", "CN", VERSION, session=session)
    assert result["arb_index"] == "1"
    assert result["ota_version"] == SEED
    assert len(session.calls) == 3


def test_v2_gives_up_after_retries():
    session = FakeSession([FakeResponse(502)] * mod._ATTEMPTS)
    with pytest.raises(requests.HTTPError):
        mod.check_arb_via_v2("16", "CN", VERSION, session=session)
    assert len(session.calls) == mod._ATTEMPTS


def test_v2_no_retry_on_404():
    session = FakeSession([FakeResponse(404)])
    with pytest.raises(requests.HTTPError):
        mod.check_arb_via_v2("16", "CN", VERSION, session=session)
    assert len(session.calls) == 1


def test_v2_accepts_matching_seed_and_md5():
    session = FakeSession([v2_ok()])
    result = mod.check_arb_via_v2(
        "15", "EU", VERSION, md5=MD5, ota_version=SEED, session=session)
    assert result["ota_version"] == SEED
    assert result["md5"] == MD5


def test_v2_rejects_foreign_package():
    session = FakeSession([FakeResponse(data=v2_data(
        ota_version=FOREIGN_SEED))])
    with pytest.raises(mod.ArbIdentityError, match="identity mismatch"):
        mod.check_arb_via_v2("15", "EU", VERSION, md5=MD5, session=session)


def test_v2_rejects_missing_seed():
    data = v2_data()
    data.pop("ota_version")
    session = FakeSession([FakeResponse(data=data)])
    with pytest.raises(mod.ArbIdentityError, match="no OTA build seed"):
        mod.check_arb_via_v2("15", "EU", VERSION, md5=MD5, session=session)


def test_v2_accepts_seed_channel_letter_alias():
    # Find X9 Ultra 17.0.0.101: Springer seed ...11.A.10..., package
    # metadata ...11.C.10..., same MD5/build/timestamp. Same build,
    # not a foreign package; MD5 check stays exact.
    session = FakeSession([v2_ok(
        ota_version="CPH2841_11.C.10_1100_202610181148")])
    result = mod.check_arb_via_v2(
        "Find X9 Ultra", "SG", "CPH2841_17.0.0.101(EX01)", md5=MD5,
        ota_version="CPH2841_11.A.10_1100_202610181148", session=session)
    assert result["ota_version"] == "CPH2841_11.C.10_1100_202610181148"


def test_v2_rejects_seed_alias_with_different_build():
    session = FakeSession([v2_ok(
        ota_version="CPH2841_11.C.12_1120_202611051008")])
    with pytest.raises(mod.ArbIdentityError, match="identity mismatch"):
        mod.check_arb_via_v2(
            "Find X9 Ultra", "SG", "CPH2841_17.0.0.101(EX01)", md5=MD5,
            ota_version="CPH2841_11.A.10_1100_202610181148",
            session=session)


def test_seeds_equivalent_only_letter_may_differ():
    assert mod._seeds_equivalent(SEED, SEED)
    assert mod._seeds_equivalent(
        "CPH2841_11.A.10_1100_202610181148",
        "CPH2841_11.C.10_1100_202610181148")
    assert not mod._seeds_equivalent(SEED, OTHER_OWN_SEED)
    assert not mod._seeds_equivalent(SEED, FOREIGN_SEED)
    assert not mod._seeds_equivalent(SEED, "")
    assert not mod._seeds_equivalent("", "")


def test_v2_rejects_explicit_seed_mismatch():
    session = FakeSession([v2_ok()])
    with pytest.raises(mod.ArbIdentityError, match="identity mismatch"):
        mod.check_arb_via_v2("15", "EU", VERSION, md5=MD5,
                             ota_version=OTHER_OWN_SEED, session=session)


def test_v2_rejects_md5_mismatch():
    session = FakeSession([v2_ok(md5="e" * 32)])
    with pytest.raises(mod.ArbMD5Mismatch, match="MD5 mismatch"):
        mod.check_arb_via_v2("15", "EU", VERSION, md5=MD5, session=session)


def test_v2_rejects_missing_md5_when_requested():
    session = FakeSession([v2_ok(md5=None)])
    with pytest.raises(mod.ArbMD5Mismatch, match="no MD5"):
        mod.check_arb_via_v2("15", "EU", VERSION, md5=MD5, session=session)


def test_retry_after_capped_and_jittered():
    resp = FakeResponse(429, headers={"Retry-After": "3600"})
    wait = mod._retry_wait(0, resp)
    assert 60 <= wait <= 90


def fake_parse(blob):
    return {
        b"xbl0": {"arb": 0, "major": 4, "minor": 0},
        b"tz1": {"arb": 1, "major": 4, "minor": 0},
        b"tz0": {"arb": 0, "major": 3, "minor": 0},
        b"xbl1": {"arb": 1, "major": 4, "minor": 0},
        b"uefi1": {"arb": 1, "major": 4, "minor": 0},
        b"hyp2": {"arb": 2, "major": 4, "minor": 0},
        b"km0": {"arb": 0, "major": 4, "minor": 0},
        b"rd0": {"arb": 0, "major": 4, "minor": 0},
    }.get(blob)


def session_for(blobs, names=None, ota_for=None, md5_for=None,
                fail_for=(), empty_for=()):
    """Fake API: manifest listing plus extract-partition with headers."""
    present = list(names if names is not None else blobs.keys())
    ota_for = ota_for or {}
    md5_for = md5_for or {}
    fail_for = set(fail_for)
    empty_for = set(empty_for)

    def handler(method, url, kwargs):
        if url.endswith("/ota/partitions"):
            return FakeResponse(data=[
                {"name": name, "size": len(blobs.get(name, b""))}
                for name in present
            ])
        if url.endswith("/ota/v2/extract-partition"):
            name = kwargs["params"]["partition"]
            if name in fail_for:
                return FakeResponse(500)
            blob = b"" if name in empty_for else blobs.get(name, b"")
            headers = {}
            seed = ota_for.get(name, SEED)
            if seed is not None:
                headers["X-Ota-Version"] = seed
            if name in md5_for:
                if md5_for[name] is not None:
                    headers["X-Md5"] = md5_for[name]
            else:
                headers["X-Md5"] = hashlib.md5(blob).hexdigest()
            req_md5 = kwargs["params"].get("md5")
            if req_md5:
                if md5_for.get("_fw") is not None:
                    headers["X-Fw-Md5"] = md5_for["_fw"]
                else:
                    headers["X-Fw-Md5"] = req_md5
            return FakeResponse(content=blob, headers=headers)
        raise AssertionError(f"unexpected request {method} {url}")

    return FakeSession(handler)


def test_tz_used_when_xbl_config_unparsable():
    # Nord CE 3 Lite: xbl_config is MBN v6, parser returns None.
    session = session_for({"xbl_config": b"v6junk", "tz": b"tz0"})
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        result = mod.check_arb_via_api(
            "u", VERSION, ota_version=SEED, session=session)
    assert result["arb_index"] == "0"
    assert result["partition"] == "tz"
    assert result["partitions"] == {"tz": 0}


def test_max_over_xbl_config_and_tz():
    session = session_for({"xbl_config": b"xbl0", "tz": b"tz1"})
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        result = mod.check_arb_via_api(
            "u", VERSION, ota_version=SEED, session=session)
    assert result["arb_index"] == "1"
    assert result["partition"] == "tz"
    assert result["partitions"] == {"xbl_config": 0, "tz": 1}


def test_all_present_candidates_checked():
    blobs = {
        "xbl_config": b"xbl0", "tz": b"tz1", "xbl": b"xbl1",
        "abl": b"abl-junk", "uefi": b"uefi1", "hyp": b"hyp2",
        "keymaster": b"km0", "xbl_ramdump": b"rd0",
    }
    session = session_for(blobs)
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        result = mod.check_arb_via_api(
            "u", VERSION, ota_version=SEED, session=session)
    assert result["arb_index"] == "2"
    assert result["partition"] == "hyp"
    assert result["partitions"] == {
        "xbl_config": 0, "tz": 1, "xbl": 1,
        "uefi": 1, "hyp": 2, "keymaster": 0, "xbl_ramdump": 0,
    }
    checked = sorted(
        call[2]["params"]["partition"] for call in session.calls
        if call[1].endswith("/extract-partition"))
    assert checked == sorted(blobs)


def test_known_unparseable_abl_is_skipped():
    session = session_for({"xbl_config": b"xbl0", "abl": b"abl-junk"})
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        result = mod.check_arb_via_api(
            "u", VERSION, ota_version=SEED, session=session)
    assert result["partitions"] == {"xbl_config": 0}


def test_present_uefi_unparseable_is_skipped():
    session = session_for({"xbl_config": b"xbl0", "uefi": b"junk"})
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        result = mod.check_arb_via_api(
            "u", VERSION, ota_version=SEED, session=session)
    assert result["arb_index"] == "0"
    assert result["partitions"] == {"xbl_config": 0}


def test_unparsable_tz_is_skipped():
    session = session_for({"xbl_config": b"xbl0", "tz": b"junk"})
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        result = mod.check_arb_via_api(
            "u", VERSION, ota_version=SEED, session=session)
    assert result["arb_index"] == "0"
    assert result["partitions"] == {"xbl_config": 0}


def test_both_unparsable_raises():
    session = session_for({"xbl_config": b"junk", "tz": b"junk"})
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        with pytest.raises(ValueError):
            mod.check_arb_via_api(
                "u", VERSION, ota_version=SEED, session=session)


def test_present_partition_extraction_failure_is_skipped():
    session = session_for({"xbl_config": b"xbl0", "tz": b"tz1"},
                          fail_for=["tz"])
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        result = mod.check_arb_via_api(
            "u", VERSION, ota_version=SEED, session=session)
    assert result["arb_index"] == "0"
    assert result["partitions"] == {"xbl_config": 0}


def test_all_partition_extraction_failures_raise():
    session = session_for({"xbl_config": b"xbl0", "tz": b"tz1"},
                          fail_for=["xbl_config", "tz"])
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        with pytest.raises(ValueError, match="any candidate"):
            mod.check_arb_via_api(
                "u", VERSION, ota_version=SEED, session=session)


def test_legacy_unparseable_hyp_uses_parseable_partitions():
    # OnePlus 9 IN: xbl/tz parse, hyp has legacy unparseable format.
    session = session_for({"xbl_config": b"xbl0", "tz": b"tz0",
                           "xbl": b"junk", "hyp": b"hyp-legacy"})
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        result = mod.check_arb_via_api(
            "u", VERSION, ota_version=SEED, session=session)
    assert result["arb_index"] == "0"
    assert result["partition"] == "xbl_config"
    assert result["partitions"] == {"xbl_config": 0, "tz": 0}


def test_missing_partition_seed_rejected():
    session = session_for({"xbl_config": b"xbl0", "tz": b"tz1"},
                          ota_for={"tz": None})
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        with pytest.raises(mod.ArbIdentityError, match="seed missing"):
            mod.check_arb_via_api(
                "u", VERSION, ota_version=SEED, session=session)


def test_wrong_partition_seed_rejected():
    session = session_for({"xbl_config": b"xbl0", "tz": b"tz1"},
                          ota_for={"tz": OTHER_OWN_SEED})
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        with pytest.raises(mod.ArbIdentityError, match="identity mismatch"):
            mod.check_arb_via_api(
                "u", VERSION, ota_version=SEED, session=session)


def test_missing_partition_md5_rejected():
    session = session_for({"xbl_config": b"xbl0"},
                          md5_for={"xbl_config": None})
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        with pytest.raises(mod.ArbMD5Mismatch, match="no X-Md5"):
            mod.check_arb_via_api(
                "u", VERSION, ota_version=SEED, session=session)


def test_partition_md5_mismatch_rejected():
    session = session_for({"xbl_config": b"xbl0"},
                          md5_for={"xbl_config": "0" * 32})
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        with pytest.raises(mod.ArbMD5Mismatch, match="MD5 mismatch"):
            mod.check_arb_via_api(
                "u", VERSION, ota_version=SEED, session=session)


def test_missing_package_md5_header_rejected():
    session = session_for({"xbl_config": b"xbl0"},
                          md5_for={"_fw": ""})
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        with pytest.raises(mod.ArbMD5Mismatch, match="no package X-Fw-Md5"):
            mod.check_arb_via_api(
                "u", VERSION, md5=MD5, ota_version=SEED, session=session)


def test_package_md5_header_mismatch_rejected():
    session = session_for({"xbl_config": b"xbl0"},
                          md5_for={"_fw": "e" * 32})
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        with pytest.raises(mod.ArbMD5Mismatch, match="Package MD5 mismatch"):
            mod.check_arb_via_api(
                "u", VERSION, md5=MD5, ota_version=SEED, session=session)


def test_inconsistent_seeds_across_partitions_rejected():
    session = session_for({"xbl_config": b"xbl0", "tz": b"tz1"},
                          ota_for={"tz": OTHER_OWN_SEED})
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        with pytest.raises(mod.ArbIdentityError, match="Inconsistent"):
            mod.check_arb_via_api("u", VERSION, session=session)


def test_no_candidate_partitions_rejected():
    session = session_for({"boot": b"boot", "system": b"sys"},
                          names=["boot", "system"])
    with pytest.raises(mod.ArbValidationError, match="No ARB candidate"):
        mod.check_arb_via_api("u", VERSION, session=session)


def _run_main(monkeypatch, v2_impl, fallback_impl):
    calls = []

    def fallback(*args, **kwargs):
        calls.append((args, kwargs))
        return fallback_impl(*args, **kwargs)

    monkeypatch.setattr(mod, "check_arb_via_v2", v2_impl)
    monkeypatch.setattr(mod, "check_arb_via_api", fallback)
    monkeypatch.setattr(mod.sys, "argv", [
        "check_arb_via_api.py",
        "--device-short", "15", "--variant", "EU",
        "--version", VERSION, "--url", "https://cdn/x.zip",
        "--md5", MD5, "--ota-version", SEED, "--json",
    ])
    return mod.main(), calls


def test_main_does_not_fallback_on_validation_error(monkeypatch):
    def v2(*args, **kwargs):
        raise mod.ArbIdentityError("identity mismatch")
    rc, calls = _run_main(monkeypatch, v2, lambda *a, **k: {})
    assert rc == 1 and calls == []


def test_main_does_not_fallback_on_409(monkeypatch):
    def v2(*args, **kwargs):
        raise requests.HTTPError("409", response=FakeResponse(409))
    rc, calls = _run_main(monkeypatch, v2, lambda *a, **k: {})
    assert rc == 1 and calls == []


def test_main_does_not_fallback_on_value_error(monkeypatch):
    def v2(*args, **kwargs):
        raise ValueError("deterministic validation failure")
    rc, calls = _run_main(monkeypatch, v2, lambda *a, **k: {})
    assert rc == 1 and calls == []


def test_main_falls_back_on_transient_502(monkeypatch, capsys):
    def v2(*args, **kwargs):
        raise requests.HTTPError("502", response=FakeResponse(502))

    def fallback(*args, **kwargs):
        return {"arb_index": "0", "major": "3", "minor": "0",
                "partition": "tz", "partitions": {"tz": 0},
                "ota_version": SEED}

    rc, calls = _run_main(monkeypatch, v2, fallback)
    assert rc == 0 and len(calls) == 1
    assert calls[0][1]["ota_version"] == SEED
    output = json.loads(capsys.readouterr().out)
    assert output["ota_version"] == SEED
    assert output["device_short"] == "15"


def test_main_falls_back_on_connection_error(monkeypatch, capsys):
    def v2(*args, **kwargs):
        raise requests.ConnectionError("unreachable")

    def fallback(*args, **kwargs):
        return {"arb_index": "0", "major": "3", "minor": "0",
                "partition": "tz", "partitions": {"tz": 0},
                "ota_version": SEED}

    rc, calls = _run_main(monkeypatch, v2, fallback)
    assert rc == 0 and len(calls) == 1
    assert json.loads(capsys.readouterr().out)["ota_version"] == SEED


def test_main_rejects_fallback_result_without_seed(monkeypatch):
    def v2(*args, **kwargs):
        raise requests.HTTPError("502", response=FakeResponse(502))
    rc, calls = _run_main(
        monkeypatch, v2,
        lambda *a, **k: {"arb_index": "0", "major": "3", "minor": "0"})
    assert rc == 1 and len(calls) == 1


@pytest.mark.parametrize("status", [429, 503])
def test_main_busy_returns_transient_exit_without_fallback(monkeypatch, status):
    def v2(*args, **kwargs):
        raise requests.HTTPError(str(status), response=FakeResponse(status))
    rc, calls = _run_main(monkeypatch, v2, lambda *a, **k: {})
    assert rc == mod.TRANSIENT_EXIT and calls == []


def test_main_transient_exit_when_fallback_also_transient(monkeypatch):
    def v2(*args, **kwargs):
        raise requests.HTTPError("502", response=FakeResponse(502))

    def fallback(*args, **kwargs):
        raise requests.ConnectionError("still overloaded")

    rc, calls = _run_main(monkeypatch, v2, fallback)
    assert rc == mod.TRANSIENT_EXIT and len(calls) == 1


def test_main_deterministic_fallback_failure_is_not_transient(monkeypatch):
    def v2(*args, **kwargs):
        raise requests.HTTPError("502", response=FakeResponse(502))

    def fallback(*args, **kwargs):
        raise mod.ArbIdentityError("identity mismatch")

    rc, calls = _run_main(monkeypatch, v2, fallback)
    assert rc == 1 and len(calls) == 1


def test_seeds_equivalent_legacy_oxygen_alias():
    # OnePlus 7 GLO: Springer modern seed vs legacy Oxygen seed in
    # package metadata, same MD5/minor/build/timestamp (YYMMDDHHMM).
    modern = "GM1905_11.H.41_4410_202303231755"
    legacy = "OnePlus7Oxygen_14.P.41_GLO_4410_2303231755"
    assert mod._seeds_equivalent(legacy, modern)
    assert mod._seeds_equivalent(modern, legacy)
    assert not mod._seeds_equivalent(
        "OnePlus7Oxygen_14.P.41_GLO_4411_2303231755", modern)
    assert not mod._seeds_equivalent(
        "OnePlus7Oxygen_14.P.41_GLO_4410_2303231756", modern)


def test_v2_accepts_legacy_oxygen_seed_alias():
    session = FakeSession([v2_ok(
        ota_version="OnePlus7Oxygen_14.P.41_GLO_4410_2303231755")])
    result = mod.check_arb_via_v2(
        "7", "GLO", "GM1905_11_H.41", md5=MD5,
        ota_version="GM1905_11.H.41_4410_202303231755", session=session)
    assert result["ota_version"].startswith("OnePlus7Oxygen")
