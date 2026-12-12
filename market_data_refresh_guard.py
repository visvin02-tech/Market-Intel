"""Fail-closed validation for the MarketIntel source-refresh workflow."""

def require_api_token(token):
    """Return a configured token or raise without ever printing its value."""
    if not isinstance(token, str) or not token.strip():
        raise RuntimeError("MARKETINTEL_API_TOKEN is required; refusing to skip source refresh.")
    return token


def require_fresh_price_response(payload):
    """Reject HTTP-200 refresh responses that did not produce verified fresh prices."""
    if not isinstance(payload, dict):
        raise RuntimeError("Refresh response must be a JSON object.")
    market_data = payload.get("market_data")
    if not isinstance(market_data, dict):
        raise RuntimeError("Refresh response is missing market_data.")
    prices = market_data.get("prices")
    if (
        payload.get("decision_gate") != "PASS"
        or market_data.get("connected") is not True
        or market_data.get("fresh") is not True
        or not isinstance(prices, list)
        or not prices
    ):
        raise RuntimeError(
            "Refresh returned no fresh connected price batch; retaining NO TRADE."
        )
    return len(prices)
