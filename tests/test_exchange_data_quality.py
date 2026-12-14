# CI revalidation marker: schema-v4, manifest, and fail-closed exchange-data acceptance tests.
from datetime import date, timedelta
import sqlite3

import pytest
from fastapi import HTTPException

import exchange_intelligence
import historical_intelligence


def _rows(n=600, adjustment_status="RAW_UNADJUSTED", manifest=""):
    start = date(2024, 1, 1)
    rows = []
    price = 100.0
    for i in range(n):
        day = start + timedelta(days=i)
        price *= 1.001
        rows.append({
            "trade_date": day.isoformat(),
            "open": price * 0.999,
            "high": price * 1.005,
            "low": price * 0.995,
            "close": price,
            "volume": 100000,
            "source_url": "https://nsearchives.nseindia.com/test.csv",
            "dataset_class": "historical_validation_dataset",
            "adjustment_status": adjustment_status,
            "adjustment_manifest_sha256": manifest,
            "adjusted_open": price * 0.999 if adjustment_status == "ADJUSTED_TOTAL_RETURN" else None,
            "adjusted_high": price * 1.005 if adjustment_status == "ADJUSTED_TOTAL_RETURN" else None,
            "adjusted_low": price * 0.995 if adjustment_status == "ADJUSTED_TOTAL_RETURN" else None,
            "adjusted_close": price if adjustment_status == "ADJUSTED_TOTAL_RETURN" else None,
        })
    return rows


def test_exchange_schema_v4_tags_raw_data_and_dataset_class(monkeypatch, tmp_path):
    db = tmp_path / "exchange.sqlite"
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setenv("MARKETINTEL_DB", str(db))
    result = exchange_intelligence._upsert_bars([{
        "exchange": "NSE", "symbol": "TEST", "trade_date": "2026-01-02",
        "open": 100.0, "high": 102.0, "low": 99.0, "close": 101.0,
        "volume": 1000, "source_url": "https://nsearchives.nseindia.com/test.csv",
        "dataset_class": "historical_validation_dataset",
    }])
    assert result["accepted_rows"] == 1
    rows = exchange_intelligence._bars("NSE", "TEST", "2026-01-01", "2026-01-03")
    assert rows[0]["dataset_class"] == "historical_validation_dataset"
    assert rows[0]["adjustment_status"] == "RAW_UNADJUSTED"
    assert rows[0]["adjusted_close"] is None
    conn, _ = exchange_intelligence._db()
    try:
        version = conn.execute("SELECT MAX(version) AS v FROM schema_migrations").fetchone()["v"]
    finally:
        conn.close()
    assert version == 4


def test_stored_historical_decision_fails_closed_on_raw_bars(monkeypatch):
    monkeypatch.setattr(exchange_intelligence, "_bars", lambda *args: _rows())
    with pytest.raises(HTTPException) as exc:
        historical_intelligence.historical_decision_from_store("TEST")
    assert exc.value.status_code == 422
    assert exc.value.detail["code"] == "UNADJUSTED_DATA"


def test_stored_historical_decision_requires_one_adjustment_manifest(monkeypatch):
    rows = _rows(adjustment_status="ADJUSTED_TOTAL_RETURN", manifest="a" * 64)
    rows[-1]["adjustment_manifest_sha256"] = "b" * 64
    monkeypatch.setattr(exchange_intelligence, "_bars", lambda *args: rows)
    with pytest.raises(HTTPException) as exc:
        historical_intelligence.historical_decision_from_store("TEST")
    assert exc.value.status_code == 422
    assert exc.value.detail["code"] == "ADJUSTMENT_MANIFEST_MISMATCH"


def test_backtest_fails_closed_on_raw_bars(monkeypatch):
    monkeypatch.setattr(exchange_intelligence, "_bars", lambda *args: _rows())
    req = exchange_intelligence.BacktestRequest(
        symbols=["TEST"], start_date="2024-01-01", end_date="2025-09-01"
    )
    result = exchange_intelligence.run_backtest(req)
    assert result["results"]["TEST"]["status"] == "BLOCKED_UNADJUSTED_DATA"
    assert result["results"]["TEST"]["trade_execution"] is False

def test_stored_historical_decision_requires_registered_adjustment_manifest(monkeypatch):
    rows = _rows(adjustment_status="ADJUSTED_TOTAL_RETURN", manifest="a" * 64)
    monkeypatch.setattr(exchange_intelligence, "_bars", lambda *args: rows)
    monkeypatch.setattr(exchange_intelligence, "verify_adjustment_manifest", lambda _hash: False)
    with pytest.raises(HTTPException) as exc:
        historical_intelligence.historical_decision_from_store("TEST")
    assert exc.value.status_code == 422
    assert exc.value.detail["code"] == "UNVERIFIED_ADJUSTMENT_MANIFEST"


def test_adjusted_stored_decision_remains_non_executable(monkeypatch):
    rows = _rows(adjustment_status="ADJUSTED_TOTAL_RETURN", manifest="a" * 64)
    monkeypatch.setattr(exchange_intelligence, "_bars", lambda *args: rows)
    monkeypatch.setattr(exchange_intelligence, "verify_adjustment_manifest", lambda _hash: True)
    result = historical_intelligence.historical_decision_from_store("TEST")
    assert result["trade_permission"] == "NO_TRADE"
    assert result["execution_eligible"] is False
    assert result["data_provenance"]["provenance_verified"] is True

def test_adjustment_manifest_registry_requires_verified_status(monkeypatch, tmp_path):
    db = tmp_path / "manifest.sqlite"
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setenv("MARKETINTEL_DB", str(db))
    exchange_intelligence._upsert_bars([{
        "exchange": "NSE", "symbol": "TEST", "trade_date": "2026-01-02",
        "open": 100.0, "high": 102.0, "low": 99.0, "close": 101.0,
        "volume": 1000, "source_url": "https://nsearchives.nseindia.com/test.csv",
        "dataset_class": "historical_validation_dataset",
    }])
    manifest = "c" * 64
    conn, _ = exchange_intelligence._db()
    try:
        conn.execute("""INSERT INTO mi_data_manifests
            (manifest_sha256,source,dataset_class,adjustment_status,validation_status,as_of_date,created_at,details)
            VALUES(?,?,?,?,?,?,?,?)""",
            (manifest,"official NSE + validated CA","historical_validation_dataset",
             "ADJUSTED_TOTAL_RETURN","PENDING","2026-11-11","2026-12-13T00:00:00Z","{}"))
        conn.commit()
    finally:
        conn.close()
    assert exchange_intelligence.verify_adjustment_manifest(manifest) is False
    verified_manifest = "d" * 64
    conn, _ = exchange_intelligence._db()
    try:
        conn.execute("""INSERT INTO mi_data_manifests
            (manifest_sha256,source,dataset_class,adjustment_status,validation_status,as_of_date,created_at,details)
            VALUES(?,?,?,?,?,?,?,?)""",
            (verified_manifest,"official NSE + validated CA","historical_validation_dataset",
             "ADJUSTED_TOTAL_RETURN","VERIFIED","2026-11-11","2026-12-13T00:00:00Z","{}"))
        conn.commit()
        with pytest.raises(sqlite3.IntegrityError):
            conn.execute("UPDATE mi_data_manifests SET validation_status='PENDING' WHERE manifest_sha256=?", (verified_manifest,))
        with pytest.raises(Exception):
            conn.execute("DELETE FROM mi_data_manifests WHERE manifest_sha256=?", (verified_manifest,))
    finally:
        conn.close()
    assert exchange_intelligence.verify_adjustment_manifest(verified_manifest) is True

def test_nse_ingest_rejects_historical_data_after_cutoff():
    request = exchange_intelligence.NSEHistoryRequest(
        start_date="2026-11-01", end_date="2026-11-12",
        dataset_class="historical_validation_dataset"
    )
    with pytest.raises(HTTPException) as exc:
        exchange_intelligence.ingest_nse_history(request)
    assert exc.value.status_code == 422


def test_nse_ingest_rejects_monitoring_before_cutoff():
    request = exchange_intelligence.NSEHistoryRequest(
        start_date="2026-11-10", end_date="2026-11-12",
        dataset_class="post_cutoff_monitoring"
    )
    with pytest.raises(HTTPException) as exc:
        exchange_intelligence.ingest_nse_history(request)
    assert exc.value.status_code == 422

def test_postgres_manifest_trigger_uses_valid_dollar_quoting():
    statements = []

    class Result:
        def fetchall(self):
            return []

        def fetchone(self):
            return None

    class FakeConnection:
        def execute(self, statement, params=()):
            statements.append(statement)
            return Result()

        def commit(self):
            pass

    exchange_intelligence._init(FakeConnection(), True)
    function_sql = next(
        statement for statement in statements
        if "CREATE OR REPLACE FUNCTION mi_reject_manifest_mutation" in statement
    )
    assert "LANGUAGE plpgsql AS $$" in function_sql
    assert "END; $$" in function_sql
