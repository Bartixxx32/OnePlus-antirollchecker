from unittest.mock import patch

from bs4 import BeautifulSoup

from fetch_firmware import (
    get_signed_url_springer,
    parse_springer_package_details,
    resolve_springer_package_url,
)


RESULT_WITHOUT_URL = """
<div id="resultBox" data-url="">
  <form method="post" action="/index.php?view=ota&amp;ota_action=package" id="otaPackageForm">
    <input type="hidden" name="k" value="abc123">
    <input type="hidden" name="csrf" value="def456">
    <button type="submit">Download OTA package</button>
  </form>
</div>
"""

RESULT_WITH_URL = """
<div id="resultBox" data-url="https://cdn.example.com/firmware.zip?a=1&amp;b=2"></div>
"""


RESULT_MANUAL_ONLY = """
<div id="resultBox" data-url="" data-manual="1" data-link-ready="0"
     data-ota-key="key123" data-csrf="csrf456"></div>
"""


class FakeResponse:
    def __init__(self, text="", status_code=200, headers=None, json_data=None):
        self.text = text
        self.status_code = status_code
        self.headers = headers or {}
        self._json_data = json_data

    def json(self):
        return self._json_data

    @property
    def is_redirect(self):
        return self.status_code in (301, 302, 303, 307, 308) and "Location" in self.headers

    def raise_for_status(self):
        if self.status_code >= 400:
            raise RuntimeError(f"HTTP {self.status_code}")


class FakeSession:
    def __init__(self, responses):
        self.responses = list(responses)
        self.posts = []

    def post(self, url, **kwargs):
        self.posts.append((url, kwargs))
        return self.responses.pop(0)


class TestResolveSpringerPackageUrl:
    def test_follows_package_form_redirect(self):
        session = FakeSession([
            FakeResponse(
                status_code=303,
                headers={"Location": "https://cdn.example.com/firmware.zip?token=xyz"},
            )
        ])
        soup = BeautifulSoup(RESULT_WITHOUT_URL, "html.parser")

        url = resolve_springer_package_url(soup, session, {"User-Agent": "test"})

        assert url == "https://cdn.example.com/firmware.zip?token=xyz"
        assert len(session.posts) == 1
        called_url, kwargs = session.posts[0]
        assert called_url == "https://roms.danielspringer.at/index.php?view=ota&ota_action=package"
        assert kwargs["data"] == {"k": "abc123", "csrf": "def456"}
        assert kwargs["allow_redirects"] is False

    def test_uses_url_from_direct_response(self):
        session = FakeSession([FakeResponse(text=RESULT_WITH_URL)])
        soup = BeautifulSoup(RESULT_WITHOUT_URL, "html.parser")

        url = resolve_springer_package_url(soup, session, {})

        assert url == "https://cdn.example.com/firmware.zip?a=1&b=2"

    def test_returns_none_without_package_form(self):
        soup = BeautifulSoup('<div id="resultBox" data-url=""></div>', "html.parser")

        assert resolve_springer_package_url(soup, FakeSession([]), {}) is None

    def test_manual_only_build_resolves_via_resolve_json(self):
        session = FakeSession([
            FakeResponse(json_data={
                "ok": True,
                "url": "https://gauss-componentotamanual.example.com/fw.zip",
                "manual": True,
                "expires_at": 0,
            })
        ])
        soup = BeautifulSoup(RESULT_MANUAL_ONLY, "html.parser")

        url = resolve_springer_package_url(
            soup, session,
            {"User-Agent": "test",
             "Content-Type": "application/x-www-form-urlencoded"},
        )

        assert url == "https://gauss-componentotamanual.example.com/fw.zip"
        called_url, kwargs = session.posts[0]
        assert called_url == (
            "https://roms.danielspringer.at/index.php"
            "?view=ota&ota_action=resolve_json"
        )
        assert kwargs["files"] == {
            "k": (None, "key123"), "csrf": (None, "csrf456"),
        }
        assert "Content-Type" not in kwargs["headers"]


class TestGetSignedUrlSpringer:
    def test_falls_back_to_package_form_when_data_url_missing(self):
        session = FakeSession([
            FakeResponse(text=RESULT_WITHOUT_URL),
            FakeResponse(
                status_code=303,
                headers={"Location": "https://cdn.example.com/firmware.zip?token=xyz"},
            ),
        ])

        with patch("fetch_firmware.requests.Session", return_value=session), \
             patch(
                 "fetch_firmware.get_springer_versions",
                 return_value=(["PYB110_17.0.0.155(CN01)", "PYB110_17.0.0.152(CN01)"], "OP 16"),
             ):
            result = get_signed_url_springer("16", "CN", "PYB110_17.0.0.155(CN01)")

        assert result == {
            "url": "https://cdn.example.com/firmware.zip?token=xyz",
            "version": "PYB110_17.0.0.155(CN01)",
            "md5": None,
            "ota_version": None,
        }
        assert session.posts[0][1]["data"]["version_index"] == "0"
        assert session.posts[1][1]["allow_redirects"] is False

    def test_keeps_using_data_url_when_present(self):
        session = FakeSession([FakeResponse(text=RESULT_WITH_URL)])

        with patch("fetch_firmware.requests.Session", return_value=session), \
             patch(
                 "fetch_firmware.get_springer_versions",
                 return_value=(["PYB110_17.0.1.201(CN01)"], "OP 16"),
             ):
            result = get_signed_url_springer("16", "CN", "PYB110_17.0.1.201(CN01)")

        assert result["url"] == "https://cdn.example.com/firmware.zip?a=1&b=2"
        assert len(session.posts) == 1


RESULT_WITH_DETAILS = """
<div id="resultBox" data-url="https://cdn.example.com/firmware.zip"></div>
<dl class="ota-package-details">
  <div><dt>OTA build</dt><dd><code>CPH2653_11.H.08_3080_202611130254</code></dd></div>
  <div><dt>MD5</dt><dd><code>D046F4E15477E949DAB6D949F9F8272A</code></dd></div>
  <div><dt>Published</dt><dd>7 Dec 2026, 11:58 UTC</dd></div>
</dl>
"""


class TestParseSpringerPackageDetails:
    def test_extracts_md5_and_ota_build(self):
        assert parse_springer_package_details(RESULT_WITH_DETAILS) == {
            "md5": "d046f4e15477e949dab6d949f9f8272a",
            "ota_version": "CPH2653_11.H.08_3080_202611130254",
        }

    def test_missing_details_return_none(self):
        assert parse_springer_package_details(RESULT_WITH_URL) == {
            "md5": None,
            "ota_version": None,
        }


def test_filter_versions_by_model_splits_sibling_models():
    from fetch_firmware import filter_versions_by_model
    versions = ["PMA120_17.0.2.300(CN01)", "PMA110_17.0.2.300(CN01)",
                "PMA120_17.0.1.200(CN01)", "PMA110_17.0.1.200(CN01)"]
    assert filter_versions_by_model(versions, "Find X9 Ultra", "CN") == [
        "PMA110_17.0.2.300(CN01)", "PMA110_17.0.1.200(CN01)"]
    assert filter_versions_by_model(versions, "Find X9 Ultra Satellite", "CN") == [
        "PMA120_17.0.2.300(CN01)", "PMA120_17.0.1.200(CN01)"]


def test_filter_versions_by_model_keeps_unprefixed_listings():
    from fetch_firmware import filter_versions_by_model
    versions = ["17.0.2.300(EX01)", "17.0.1.200(EX01)"]
    assert filter_versions_by_model(versions, "Find X9 Ultra", "EU") == versions
