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


def test_startup_schema_bootstrap_is_idempotent_and_creates_required_tables(monkeypatch, tmp_path):
    import sqlite3
    import main

    db_path = tmp_path / "marketintel-test.db"
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setenv("MARKETINTEL_ENABLE_PROGRAMME_LOGBOOK", "true")
    monkeypatch.setattr(main, "DB_PATH", str(db_path))

    main.initialize_database_schema()
    main.initialize_database_schema()

    conn = sqlite3.connect(str(db_path))
    try:
        tables = {
            row[0] for row in conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            ).fetchall()
        }
        assert {"direction_ledger", "audit", "schema_migrations", "programme_logbook"} <= tables
        versions = conn.execute("SELECT version FROM schema_migrations").fetchall()
        assert versions == [(1,), (2,)]
        triggers = {row[0] for row in conn.execute("SELECT name FROM sqlite_master WHERE type='trigger'").fetchall()}
        assert {"mi_programme_logbook_no_update", "mi_programme_logbook_no_delete"} <= triggers
    finally:
        conn.close()



def test_readiness_requires_programme_logbook_when_enabled(monkeypatch, tmp_path):
    import main
    from readiness import database_probe

    db_path = tmp_path / "readiness-logbook.db"
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setenv("MARKETINTEL_ENABLE_PROGRAMME_LOGBOOK", "true")
    monkeypatch.setenv("MARKETINTEL_DB", str(db_path))
    monkeypatch.setattr(main, "DB_PATH", str(db_path))
    main.initialize_database_schema()

    result = database_probe()
    assert result["schema_ready"] is True
    assert result["programme_logbook_required"] is True
    assert result["programme_logbook_present"] is True
