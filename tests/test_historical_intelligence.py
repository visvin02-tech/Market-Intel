from datetime import datetime, timedelta, timezone

import pytest
from fastapi.testclient import TestClient

from historical_intelligence import HistoricalDecisionRequest, _hac_mean_interval, router
from fastapi import FastAPI

app = FastAPI()
app.include_router(router)
client = TestClient(app)


def make_bars(n=900, trend=0.0008):
    start = datetime(2018, 1, 1, tzinfo=timezone.utc)
    bars = []
    price = 100.0
    for i in range(n):
        # Deterministic trend with a small cyclical component; no random seed.
        daily = trend + 0.002 * ((i % 17) - 8) / 8
        price *= 1 + daily
        bars.append({
            "timestamp": (start + timedelta(days=i)).isoformat(),
            "open": price * 0.999,
            "high": price * 1.005,
            "low": price * 0.995,
            "close": price,
            "volume": 100000 + (i % 11) * 3000,
        })
    # Keep final timestamp no later than current time.
    now = datetime.now(timezone.utc)
    if datetime.fromisoformat(bars[-1]["timestamp"]) > now:
        for i, row in enumerate(bars):
            row["timestamp"] = (now - timedelta(days=n-i)).isoformat()
    return bars


def test_historical_health_does_not_require_live_feed():
    response = client.get("/api/historical/health")
    assert response.status_code == 200
    assert response.json()["mode"] == "HISTORICAL_ONLY"
    assert response.json()["live_market_feed_required"] is False


def test_historical_decision_returns_horizon_outputs_without_fabricated_probabilities():
    response = client.post("/api/historical/decision", json={
        "symbol": "TEST", "bars": make_bars(),
        "horizons": ["SHORT", "MID", "LONG"],
    })
    assert response.status_code == 200
    data = response.json()
    assert data["mode"] == "HISTORICAL_ONLY"
    assert set(data["horizon_decisions"]) == {"SHORT", "MID", "LONG"}
    assert data["policy"]["probabilities_fabricated"] is False
    assert data["policy"]["orders_placed"] is False
    assert data["as_of"] == make_bars()[-1]["timestamp"]


def test_rejects_non_chronological_bars():
    bars = make_bars()
    bars[10], bars[11] = bars[11], bars[10]
    with pytest.raises(ValueError):
        HistoricalDecisionRequest(symbol="TEST", bars=bars)


def test_rejects_naive_timestamps():
    bars = make_bars()
    bars[0]["timestamp"] = "2024-01-01T00:00:00"
    with pytest.raises(ValueError):
        HistoricalDecisionRequest(symbol="TEST", bars=bars)


def test_hac_lower_bound_is_not_above_mean():
    values = [0.01, 0.02, 0.015, 0.01, 0.03, 0.02] * 10
    avg, se, lower = _hac_mean_interval(values, 5)
    assert avg > 0
    assert se is not None and se >= 0
    assert lower <= avg


def test_insufficient_history_rejected():
    with pytest.raises(ValueError):
        HistoricalDecisionRequest(symbol="TEST", bars=make_bars(599))


def test_main_application_mounts_historical_only_routes():
    from main import app as marketintel_app
    paths = set(marketintel_app.openapi()["paths"])
    assert "/api/historical/health" in paths
    assert "/api/historical/decision" in paths
    assert "/api/historical/decision/{symbol}" in paths
