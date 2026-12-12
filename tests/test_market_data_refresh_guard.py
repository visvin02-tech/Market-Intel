import pytest

from market_data_refresh_guard import (
    require_api_token,
    require_fresh_price_response,
)


@pytest.mark.parametrize("token", [None, "", "   "])
def test_missing_or_blank_refresh_token_fails_closed(token):
    with pytest.raises(RuntimeError, match="MARKETINTEL_API_TOKEN is required"):
        require_api_token(token)


def test_configured_refresh_token_is_accepted_without_logging_it():
    token = "unit-test-token"
    assert require_api_token(token) == token


def test_http_200_without_connected_prices_fails_closed():
    payload = {
        "decision_gate": "NO TRADE",
        "market_data": {"connected": False, "fresh": None, "prices": []},
    }
    with pytest.raises(RuntimeError, match="no fresh connected price batch"):
        require_fresh_price_response(payload)


def test_connected_but_stale_prices_fail_closed():
    payload = {
        "decision_gate": "NO TRADE",
        "market_data": {"connected": True, "fresh": False, "prices": [{"symbol": "NIFTY"}]},
    }
    with pytest.raises(RuntimeError, match="no fresh connected price batch"):
        require_fresh_price_response(payload)


def test_fresh_connected_price_batch_passes():
    payload = {
        "decision_gate": "PASS",
        "market_data": {
            "connected": True,
            "fresh": True,
            "prices": [{"symbol": "NIFTY", "price": 25000}],
        },
    }
    assert require_fresh_price_response(payload) == 1
