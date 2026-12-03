from pathlib import Path
from readiness import readiness
from trade_workflow import TradePreflight, trade_preflight

def test_dashboard_asset_exists_and_has_readiness_view():
    path = Path(__file__).resolve().parents[1] / "dashboard.html"
    assert path.exists()
    assert "Production readiness" in path.read_text(encoding="utf-8")

def test_readiness_never_returns_secret_values(monkeypatch):
    monkeypatch.setenv("MARKETINTEL_API_TOKEN", "test-secret-not-to-return")
    body = readiness()
    assert "test-secret-not-to-return" not in str(body)
    assert body["checks"]["api_token"]["configured_on_render"] is True

def test_trade_preflight_fails_closed_when_data_unconfigured(monkeypatch):
    monkeypatch.delenv("MARKET_DATA_JSON_URL", raising=False)
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.delenv("MARKETINTEL_RESEARCH_API_URL", raising=False)
    monkeypatch.delenv("MARKETINTEL_RESEARCH_API_TOKEN", raising=False)
    monkeypatch.setattr("trade_workflow.configured_prices", lambda: {"fresh": False, "prices": []})
    req = TradePreflight(symbol="INFY", horizon="MID", capital_inr=25000, max_risk_pct=1.0)
    result = trade_preflight(req)
    assert result["verdict"] == "NO TRADE"
    assert result["orders_placed"] is False
    assert result["missing_gates"]
