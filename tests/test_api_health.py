import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from main import health


def test_health_endpoint_reports_service_and_fail_closed_market_data():
    payload = health()
    assert payload["status"] == "ok"
    assert payload["service"] == "MarketIntel"
    assert payload["direction_api"] == "ready"
    # Market prices must not be represented as live until a provider is wired.
    assert payload["market_data"].startswith("NOT CONNECTED")
