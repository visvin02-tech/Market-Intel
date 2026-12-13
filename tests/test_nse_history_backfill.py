from datetime import date

from ops.ingest_nse_history_via_api import choose_window, run_backfill


def test_backfill_uses_bounded_windows_and_logs_to_database():
    calls = []

    def fake_request(method, url, token, payload=None, timeout=600):
        calls.append((method, url, payload))
        if url.endswith("/api/admin/development-logbook?limit=1"):
            return {"items": []}
        if url.endswith("/api/exchange-intelligence/health"):
            return {"bar_rows": 100 if len(calls) < 5 else 110, "evidence_rows": 0, "database": "PostgreSQL", "database_size_bytes": 100_000_000 if len(calls) < 5 else 110_000_000}
        if url.endswith("/api/exchange-intelligence/ingest/nse-history"):
            return {
                "requested_start": payload["start_date"], "requested_end": payload["end_date"],
                "trading_days_attempted": 20, "rows_ingested": 10, "errors": [],
                "next_start_date": None, "status": "SUCCESS",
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


def test_backfill_stops_before_free_tier_storage_soft_limit():
    calls = []

    def fake_request(method, url, token, payload=None, timeout=600):
        calls.append((method, url, payload))
        if url.endswith("/api/admin/development-logbook?limit=1"):
            return {"items": []}
        if url.endswith("/api/exchange-intelligence/health"):
            size = 100_000_000 if len(calls) < 4 else 810_000_000
            return {"bar_rows": 100, "evidence_rows": 0, "database": "PostgreSQL", "database_size_bytes": size}
        if url.endswith("/api/exchange-intelligence/ingest/nse-history"):
            return {"trading_days_attempted": 20, "rows_ingested": 10, "errors": [],
                    "next_start_date": None, "status": "SUCCESS"}
        if url.endswith("/api/admin/development-logbook"):
            return {"id": 100, "status": "recorded"}
        raise AssertionError(url)

    result = run_backfill(date(2026, 1, 1), date(2026, 1, 31), "backfill",
                          "https://example.invalid", "test-token", requester=fake_request,
                          soft_limit_bytes=800_000_000)
    assert result["storage_limit_reached"] is True
    assert result["status"] == "PARTIAL"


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
