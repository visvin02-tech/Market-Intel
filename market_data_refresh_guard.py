"""Fail-closed validation for the MarketIntel source-refresh credential."""
def require_api_token(token):
    """Return a configured token or raise without ever printing its value."""
    if not isinstance(token, str) or not token.strip():
        raise RuntimeError("MARKETINTEL_API_TOKEN is required; refusing to skip source refresh.")
    return token
