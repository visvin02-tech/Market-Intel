from fastapi.testclient import TestClient
from main import app
from trade_workflow import TradePreflight

client = TestClient(app)

def test_dashboard_route_available():
    response = client.get("/dashboard")
    assert response.status_code == 200
    assert "Production readiness" in response.text

def test_readiness_does_not_expose_secret_values():
    response = client.get("/api/system/readiness")
    assert response.status_code == 200
    body = response.json()
    assert "checks" in body
    assert "MARKETINTEL_API_TOKEN" not in str(body.get("checks", {}).get("api_token", {})).replace("configured_on_render", "")

def test_trade_preflight_fails_closed_when_data_unconfigured(monkeypatch):
    monkeypatch.delenv("MARKET_DATA_JSON_URL", raising=False)
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.delenv("MARKETINTEL_RESEARCH_API_URL", raising=False)
    monkeypatch.delenv("MARKETINTEL_RESEARCH_API_TOKEN", raising=False)
    monkeypatch.setattr("trade_workflow.configured_prices", lambda: {"fresh": False, "prices": []})
    req = TradePreflight(symbol="INFY", horizon="MID", capital_inr=25000, max_risk_pct=1.0)
    result = client.post("/api/trade/preflight", json=req.model_dump()).json()
    assert result["verdict"] == "NO TRADE"
    assert result["orders_placed"] is False
    assert result["missing_gates"]
