# CI revalidation: schema-v4 preflight, raw-data tagging, and durable PostgreSQL guards.
from datetime import date
from pathlib import Path

from ops.ingest_nse_history_via_api import choose_window, run_backfill


def test_backfill_uses_bounded_windows_and_logs_to_database():
    calls = []

    def fake_request(method, url, token, payload=None, timeout=600):
        calls.append((method, url, payload))
        if url.endswith("/api/admin/development-logbook?limit=1"):
            return {"items": []}
        if url.endswith("/api/exchange-intelligence/health"):
            return {"bar_rows": 100 if len(calls) < 5 else 110, "evidence_rows": 0, "database": "PostgreSQL", "schema_version": 4}
        if url.endswith("/api/exchange-intelligence/ingest/nse-history"):
            return {
                "requested_start": payload["start_date"], "requested_end": payload["end_date"],
                "trading_days_attempted": 20, "rows_ingested": 10, "errors": [],
                "next_start_date": None, "status": "SUCCESS",
                "dataset_class": payload["dataset_class"], "adjustment_status": "RAW_UNADJUSTED",
            }
        if url.endswith("/api/admin/development-logbook"):
            return {"id": 99, "status": "recorded"}
        raise AssertionError(url)

    result = run_backfill(date(2026, 1, 1), date(2026, 1, 31), "backfill",
                          "https://example.invalid", "test-token", requester=fake_request)
    assert result["rows_ingested"] == 10
    assert result["status"] == "PASS"
    assert result["logbook_append"]["id"] == 99
    ingest_calls = [c for c in calls if c[1].endswith("/api/exchange-intelligence/ingest/nse-history")]
    assert len(ingest_calls) == 1
    assert ingest_calls[0][2]["max_sessions"] == 30
    assert ingest_calls[0][2]["dataset_class"] == "historical_validation_dataset"


def test_backfill_rejects_end_after_historical_cutoff():
    try:
        choose_window("backfill", "2020-01-01", "2026-11-12")
    except ValueError as exc:
        assert "cutoff" in str(exc)
    else:
        raise AssertionError("post-cutoff backfill should be rejected")


def test_daily_mode_is_labeled_post_cutoff_monitoring():
    start, end, sessions, dataset_class = choose_window("daily", "", "")
    assert start < end
    assert sessions == 10
    assert dataset_class == "post_cutoff_monitoring"
    assert start > date(2026, 11, 11)

def test_backfill_requires_token_before_any_api_call():
    calls = []

    def fake_request(*args, **kwargs):
        calls.append(args)
        raise AssertionError("no API call is allowed without a token")

    try:
        run_backfill(date(2026, 1, 1), date(2026, 1, 31), "backfill",
                     "https://example.invalid", "", requester=fake_request)
    except RuntimeError as exc:
        assert "MARKETINTEL_API_TOKEN is required" in str(exc)
    else:
        raise AssertionError("missing token must fail closed")
    assert calls == []


def test_ingestion_fails_if_database_is_not_durable_postgres():
    calls = []

    def fake_request(method, url, token, payload=None, timeout=600):
        calls.append((method, url, payload))
        if url.endswith("/api/admin/development-logbook?limit=1"):
            return {"items": []}
        if url.endswith("/api/exchange-intelligence/health"):
            return {"bar_rows": 0, "evidence_rows": 0, "database": "SQLite", "schema_version": 4}
        raise AssertionError(url)

    try:
        run_backfill(date(2026, 1, 1), date(2026, 1, 31), "backfill",
                     "https://example.invalid", "test-token", requester=fake_request)
    except RuntimeError as exc:
        assert "not durable PostgreSQL" in str(exc)
    else:
        raise AssertionError("SQLite must be rejected before ingestion")
    assert not any(url.endswith("/api/exchange-intelligence/ingest/nse-history")
                   for _, url, _ in calls)

def test_nse_ingestion_workflow_requires_documented_source_authorization():
    workflow = (Path(__file__).resolve().parents[1] / ".github" / "workflows" / "nse-history-backfill.yml").read_text()
    assert "NSE_DATA_AUTOMATION_AUTHORIZED == 'true'" in workflow
    assert "NSE_DATA_AUTHORIZATION_REFERENCE != ''" in workflow
    assert "source_rights_approved:" in workflow
    assert "default: false" in workflow
