from datetime import date

import ops.ingest_nse_history_via_api as ingest
from ops.ingest_nse_history_via_api import choose_window, run_backfill


def test_backfill_uses_bounded_windows_and_logs_to_database(monkeypatch):
    monkeypatch.setenv('MARKETINTEL_NSE_DATA_RIGHTS_APPROVED','true')
    calls = []

    def fake_request(method, url, token, payload=None, timeout=600):
        calls.append((method, url, payload))
        if url.endswith("/api/admin/development-logbook?limit=1"):
            return {"items": []}
        if url.endswith("/api/system/readiness"):
            return {"checks":{"persistent_database":{"status":"CONNECTED","details":{"migration_version":4,"schema_ready":True,"provider_region":{"region":"oregon"}}}}}
        if url.endswith("/api/exchange-intelligence/health"):
            return {"bar_rows": 100 if sum(1 for c in calls if c[1].endswith("/api/exchange-intelligence/health")) == 1 else 110, "evidence_rows": 0, "database": "PostgreSQL"}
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


def test_backfill_requires_token_before_any_api_call(monkeypatch):
    monkeypatch.setenv('MARKETINTEL_NSE_DATA_RIGHTS_APPROVED','true')
    calls = []
    def fake_request(*args, **kwargs):
        calls.append(args)
        raise AssertionError("no API call is allowed without a token")
    try:
        run_backfill(date(2026, 1, 1), date(2026, 1, 31), "backfill",
                     "https://example.invalid", "", requester=fake_request)
    except RuntimeError as exc:
        assert "MARKETINTEL_API_TOKEN or MARKETINTEL_GITHUB_OIDC_TOKEN is required" in str(exc)
    else:
        raise AssertionError("missing token must fail closed")
    assert calls == []


def test_ingestion_fails_if_database_is_not_durable_postgres_or_bars_missing(monkeypatch):
    monkeypatch.setenv('MARKETINTEL_NSE_DATA_RIGHTS_APPROVED','true')
    calls = []
    def fake_request(method, url, token, payload=None, timeout=600):
        calls.append((method, url, payload))
        if url.endswith("/api/admin/development-logbook?limit=1"):
            return {"items": []}
        if url.endswith("/api/system/readiness"):
            return {"checks":{"persistent_database":{"status":"CONNECTED","details":{"migration_version":4,"schema_ready":True,"provider_region":{"region":"oregon"}}}}}
        if url.endswith("/api/exchange-intelligence/health"):
            return {"bar_rows": 0, "evidence_rows": 0, "database": "SQLite"}
        if url.endswith("/api/exchange-intelligence/ingest/nse-history"):
            return {"requested_start": payload["start_date"], "requested_end": payload["end_date"],
                    "trading_days_attempted": 20, "rows_ingested": 10, "errors": [],
                    "next_start_date": None, "status": "SUCCESS"}
        if url.endswith("/api/admin/development-logbook"):
            return {"id": 100, "status": "recorded"}
        raise AssertionError(url)
    try:
        run_backfill(date(2026, 1, 1), date(2026, 1, 31), "backfill",
                     "https://example.invalid", "test-token", requester=fake_request)
    except RuntimeError as exc:
        assert "Durable PostgreSQL is not confirmed" in str(exc)
    else:
        raise AssertionError("SQLite must be rejected before ingestion")
    assert not any(url.endswith("/api/exchange-intelligence/ingest/nse-history")
                   for _, url, _ in calls)


def test_backfill_blocks_before_any_ingest_when_schema_is_below_v4(monkeypatch):
    monkeypatch.setenv('MARKETINTEL_NSE_DATA_RIGHTS_APPROVED','true')
    calls=[]
    def fake_request(method,url,token,payload=None,timeout=600):
        calls.append((method,url,payload))
        if url.endswith("/api/admin/development-logbook?limit=1"):
            return {"items":[]}
        if url.endswith("/api/system/readiness"):
            return {"checks":{"persistent_database":{"status":"CONNECTED","details":{"migration_version":3,"schema_ready":True,"provider_region":{"region":"oregon"}}}}}
        raise AssertionError("No exchange health or ingest request is allowed before schema v4")
    try:
        run_backfill(date(2026,1,1),date(2026,1,31),"backfill","https://example.invalid","oidc-test-token",requester=fake_request)
    except RuntimeError as exc:
        assert "Schema migration v4 is required" in str(exc)
    else:
        raise AssertionError("Schema v3 must block ingestion")
    assert not any(url.endswith("/api/exchange-intelligence/ingest/nse-history") for _,url,_ in calls)


def test_oidc_bearer_is_refreshed_without_logging_token(monkeypatch):
    import io, json
    monkeypatch.setenv("ACTIONS_ID_TOKEN_REQUEST_URL","https://token.actions.githubusercontent.com/token")
    monkeypatch.setenv("ACTIONS_ID_TOKEN_REQUEST_TOKEN","request-secret")
    monkeypatch.setenv("MARKETINTEL_GITHUB_OIDC_TOKEN","old.header.signature")
    ingest._OIDC_TOKEN_CACHE.update({"token":"","exp":0})
    seen=[]
    def fake_urlopen(req,timeout=0):
        url=req.full_url
        if "token.actions.githubusercontent.com" in url:
            seen.append(("refresh",req.get_header("Authorization")))
            return io.BytesIO(json.dumps({"value":"new.header.signature"}).encode())
        seen.append(("api",req.get_header("Authorization")))
        return io.BytesIO(b'{"status":"ok"}')
    monkeypatch.setattr(ingest,"urlopen",fake_urlopen)
    result=ingest.request_json("GET","https://marketintel.example/api/health","old.header.signature")
    assert result=={"status":"ok"}
    assert seen[0][0]=="refresh"
    assert seen[1]==("api","Bearer new.header.signature")


def test_backfill_blocks_without_data_rights_approval_before_any_api_call(monkeypatch):
    monkeypatch.delenv("MARKETINTEL_NSE_DATA_RIGHTS_APPROVED",raising=False)
    calls=[]
    def fake_request(*args,**kwargs):
        calls.append(args)
        raise AssertionError("No API call is allowed before data-rights approval")
    try:
        run_backfill(date(2026,1,1),date(2026,1,31),"backfill","https://example.invalid","test-token",requester=fake_request)
    except RuntimeError as exc:
        assert "data-rights review is not approved" in str(exc)
    else:
        raise AssertionError("Missing data-rights approval must fail closed")
    assert calls==[]
