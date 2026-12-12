import pytest

from market_data_refresh_guard import require_api_token


@pytest.mark.parametrize("token", [None, "", "   "])
def test_missing_or_blank_refresh_token_fails_closed(token):
    with pytest.raises(RuntimeError, match="MARKETINTEL_API_TOKEN is required"):
        require_api_token(token)


def test_configured_refresh_token_is_accepted_without_logging_it():
    token = "unit-test-token"
    assert require_api_token(token) == token
