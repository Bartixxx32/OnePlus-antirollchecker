"""Retry on transient 502/503 and tz despite unparsable xbl_config."""
import hashlib
from unittest.mock import patch

import pytest
import requests

import check_arb_via_api as mod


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


def v2_ok():
    return FakeResponse(data={"arb_index": "1", "arb_detected": True,
                              "major": "4", "minor": "0",
                              "partition": "tz",
                              "partitions": {"tz": 1, "xbl_config": 0}})


@pytest.mark.parametrize("status", [408, 429, 502, 503, 504])
def test_v2_retries_transient_status(status):
    session = FakeSession([FakeResponse(status), FakeResponse(status),
                           v2_ok()])
    result = mod.check_arb_via_v2("16", "CN", "v", session=session)
    assert result["arb_index"] == "1"
    assert len(session.calls) == 3


def test_v2_gives_up_after_retries():
    session = FakeSession([FakeResponse(502)] * mod._ATTEMPTS)
    with pytest.raises(requests.HTTPError):
        mod.check_arb_via_v2("16", "CN", "v", session=session)
    assert len(session.calls) == mod._ATTEMPTS


def test_v2_no_retry_on_404():
    session = FakeSession([FakeResponse(404)])
    with pytest.raises(requests.HTTPError):
        mod.check_arb_via_v2("16", "CN", "v", session=session)
    assert len(session.calls) == 1


def partition_response(blob):
    return FakeResponse(content=blob,
                        headers={"X-Md5": hashlib.md5(blob).hexdigest()})


def fake_parse(blob):
    return {b"xbl0": {"arb": 0, "major": 4, "minor": 0},
            b"tz1": {"arb": 1, "major": 4, "minor": 0},
            b"tz0": {"arb": 0, "major": 3, "minor": 0}}.get(blob)


def session_for(blobs):
    def handler(method, url, kwargs):
        return partition_response(blobs[kwargs["params"]["partition"]])
    return FakeSession(handler)


def test_tz_used_when_xbl_config_unparsable():
    # Nord CE 3 Lite: xbl_config is MBN v6, parser returns None.
    session = session_for({"xbl_config": b"v6junk", "tz": b"tz0"})
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        result = mod.check_arb_via_api("u", "v", session=session)
    assert result["arb_index"] == "0"
    assert result["partition"] == "tz"
    assert result["partitions"] == {"tz": 0}


def test_max_over_xbl_config_and_tz():
    session = session_for({"xbl_config": b"xbl0", "tz": b"tz1"})
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        result = mod.check_arb_via_api("u", "v", session=session)
    assert result["arb_index"] == "1"
    assert result["partition"] == "tz"
    assert result["partitions"] == {"xbl_config": 0, "tz": 1}


def test_unparsable_tz_never_reports_safe():
    session = session_for({"xbl_config": b"xbl0", "tz": b"junk"})
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        with pytest.raises(ValueError, match="tz"):
            mod.check_arb_via_api("u", "v", session=session)


def test_both_unparsable_raises():
    session = session_for({"xbl_config": b"junk", "tz": b"junk"})
    with patch.object(mod, "parse_elf64_arb", fake_parse):
        with pytest.raises(ValueError):
            mod.check_arb_via_api("u", "v", session=session)


def test_retry_after_capped_and_jittered():
    resp = FakeResponse(429, headers={"Retry-After": "3600"})
    wait = mod._retry_wait(0, resp)
    assert 60 <= wait <= 90


def test_v2_rejects_foreign_package():
    session = FakeSession([FakeResponse(data={
        "arb_index": "1", "arb_detected": True, "major": "3",
        "minor": "0", "partition": "xbl_config", "partitions": {},
        "md5": "f" * 32,
        "ota_version": "CPH2653_11.H.10_3100_202612081708"})])
    with pytest.raises(ValueError, match="identity mismatch"):
        mod.check_arb_via_v2("15", "EU", "CPH2747_17.0.2.301(EX01)",
                             md5="f" * 32, session=session)


def test_v2_rejects_md5_mismatch():
    session = FakeSession([FakeResponse(data={
        "arb_index": "0", "arb_detected": True, "major": "3",
        "minor": "0", "partition": "xbl_config", "partitions": {},
        "md5": "e" * 32,
        "ota_version": "CPH2747_11.C.86_1860_202611250543"})])
    with pytest.raises(ValueError, match="MD5 mismatch"):
        mod.check_arb_via_v2("15", "EU", "CPH2747_17.0.2.301(EX01)",
                             md5="f" * 32, session=session)
