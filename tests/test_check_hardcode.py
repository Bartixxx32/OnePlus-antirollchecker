from check_hardcode import is_result_hardcoded


def _result(version_name, product_name=""):
    return {
        "ota_metadata": {
            "version_name": version_name,
            "product_name": product_name,
        }
    }


def test_exact_hardcode_version_is_flagged():
    assert is_result_hardcoded(
        _result("CPH2467_11.0.0.1700(EX01)")) is True


def test_older_version_of_same_model_is_not_flagged():
    # Model has hardcoded newer builds, but this exact version is not.
    assert is_result_hardcoded(
        _result("CPH2467_11.0.0.1400(EX01)")) is False


def test_non_hardcoded_model_is_not_flagged():
    assert is_result_hardcoded(
        _result("CPH2581_14.0.0.800(EX01)", "OnePlus 12")) is False


def test_product_name_matches_hardcode_rules():
    assert is_result_hardcoded(
        _result("MT2111_14.0.0.2702(EX01)", "OnePlus 9RT")) is True
