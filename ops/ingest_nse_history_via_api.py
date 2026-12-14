#!/usr/bin/env python3
"""Backfill official NSE EOD bars into MarketIntel through its authenticated ingestion API.

No database credentials are read here. The Render API writes to its already configured
PostgreSQL database. The only credential required is the existing API token supplied
through the GitHub Actions secret MARKETINTEL_API_TOKEN.
"""
from __future__ import annotations

import json
import os
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


DEFAULT_BASE_URL = "https://marketintel-v12-o4qc.onrender.com"
MODEL_CUTOFF = date(2026, 11, 11)
_OIDC_TOKEN_CACHE = {"token": "", "exp": 0}


def _active_bearer_token(token: str) -> str:
    """Refresh GitHub OIDC bearer tokens before expiry during long backfills."""
    request_url = os.getenv("ACTIONS_ID_TOKEN_REQUEST_URL", "")
    request_secret = os.getenv("ACTIONS_ID_TOKEN_REQUEST_TOKEN", "")
    oidc_env_token = os.getenv("MARKETINTEL_GITHUB_OIDC_TOKEN", "")
    if not (request_url and request_secret and oidc_env_token and token == oidc_env_token and token.count(".") == 2):
        return token
    now = time.time()
    cached = _OIDC_TOKEN_CACHE
    if cached["token"] and cached["exp"] > now + 60:
        return cached["token"]
    from urllib.parse import urlencode
    url = request_url + ("&" if "?" in request_url else "?") + urlencode({"audience": "marketintel-nse-ingestion"})
    req = Request(url, headers={"Authorization": "Bearer " + request_secret})
    with urlopen(req, timeout=20) as response:
        refreshed = json.loads(response.read().decode("utf-8"))["value"]
    if not refreshed or refreshed.count(".") != 2:
        raise RuntimeError("GitHub OIDC token refresh failed; no unauthenticated request will be attempted.")
    try:
        import base64
        payload = refreshed.split(".")[1]
        payload += "=" * (-len(payload) % 4)
        claims = json.loads(base64.urlsafe_b64decode(payload.encode("ascii")))
        expiry = int(claims.get("exp", 0))
    except Exception:
        expiry = 0
    _OIDC_TOKEN_CACHE.update({"token": refreshed, "exp": expiry})
    print("::add-mask::" + refreshed)
    return refreshed


def request_json(method: str, url: str, token: str, payload: dict | None = None, timeout: int = 600) -> dict:
    headers = {"Accept": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + _active_bearer_token(token)
    data = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload, separators=(",", ":")).encode("utf-8")
    req = Request(url, data=data, headers=headers, method=method)
    try:
        with urlopen(req, timeout=timeout) as response:
            raw = response.read().decode("utf-8")
            return json.loads(raw) if raw else {}
    except HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"{method} {url.split('?')[0]} returned HTTP {exc.code}: {body[:500]}") from exc
    except URLError as exc:
        raise RuntimeError(f"{method} {url.split('?')[0]} network error: {exc.reason}") from exc


def choose_window(mode: str, start_text: str, end_text: str) -> tuple[date, date, int, str]:
    if mode == "daily":
        end = datetime.now(timezone.utc).date() - timedelta(days=1)
        start = end - timedelta(days=7)
        return start, end, 10, "post_cutoff_monitoring"
    start = date.fromisoformat(start_text or "2020-01-01")
    end = date.fromisoformat(end_text or MODEL_CUTOFF.isoformat())
    if end > MODEL_CUTOFF:
        raise ValueError(f"Historical model backfill must not exceed cutoff {MODEL_CUTOFF.isoformat()}. Use daily mode for post-cutoff monitoring.")
    if start >= end:
        raise ValueError("start_date must be earlier than end_date")
    return start, end, 30, "historical_validation_dataset"


def run_backfill(start: date, end: date, mode: str, api_base: str, token: str, requester=request_json, max_sessions: int = 30) -> dict:
    if os.getenv("MARKETINTEL_NSE_DATA_RIGHTS_APPROVED", "false").lower() != "true":
        raise RuntimeError("NSE data-rights review is not approved; no data ingestion will be attempted.")
    if not token:
        raise RuntimeError("MARKETINTEL_API_TOKEN or MARKETINTEL_GITHUB_OIDC_TOKEN is required; no unauthenticated ingest will be attempted.")
    base = api_base.rstrip("/")
    admin = requester("GET", base + "/api/admin/development-logbook?limit=1", token)
    if not isinstance(admin, dict) or "items" not in admin:
        raise RuntimeError("Authenticated development logbook preflight did not return the expected response.")
    readiness = requester("GET", base + "/api/system/readiness", "")
    db_check = readiness.get("checks", {}).get("persistent_database", {})
    db_details = db_check.get("details", {})
    migration_version = int(db_details.get("migration_version", 0))
    if db_check.get("status") != "CONNECTED" or db_details.get("provider_region", {}).get("region") != "oregon":
        raise RuntimeError("Same-region Oregon PostgreSQL readiness is not confirmed; ingestion aborted.")
    if migration_version < 4 or db_details.get("schema_ready") is not True:
        raise RuntimeError(f"Schema migration v4 is required before NSE ingestion; found version {migration_version}.")
    before = requester("GET", base + "/api/exchange-intelligence/health", "")
    before_database = str(before.get("database", "")).lower()
    if "postgres" not in before_database:
        raise RuntimeError("Durable PostgreSQL is not confirmed by exchange-intelligence health; ingestion aborted.")
    before_rows = int(before.get("bar_rows", 0))
    summary = {
        "mode": mode, "start_date": start.isoformat(), "end_date": end.isoformat(),
        "cutoff": MODEL_CUTOFF.isoformat(), "dataset_class": "post_cutoff_monitoring" if mode == "daily" else "historical_validation_dataset",
        "source": "Official NSE EOD full-bhavcopy API", "price_adjustment": "RAW_UNADJUSTED",
        "bar_rows_before": before_rows, "rows_ingested": 0, "sessions_attempted": 0,
        "errors": [], "batches": [],
    }
    cursor = start
    while cursor <= end:
        window_end = min(cursor + timedelta(days=364), end)
        while cursor <= window_end:
            payload = {"start_date": cursor.isoformat(), "end_date": window_end.isoformat(), "max_sessions": max_sessions}
            result = requester("POST", base + "/api/exchange-intelligence/ingest/nse-history", token, payload)
            batch = {
                "requested_start": result.get("requested_start", cursor.isoformat()),
                "requested_end": result.get("requested_end", window_end.isoformat()),
                "trading_days_attempted": int(result.get("trading_days_attempted", 0)),
                "rows_ingested": int(result.get("rows_ingested", 0)),
                "status": result.get("status", "UNKNOWN"),
                "errors": result.get("errors", []),
                "next_start_date": result.get("next_start_date"),
            }
            summary["batches"].append(batch)
            summary["rows_ingested"] += batch["rows_ingested"]
            summary["sessions_attempted"] += batch["trading_days_attempted"]
            summary["errors"].extend(batch["errors"])
            next_text = batch["next_start_date"]
            if next_text:
                next_date = date.fromisoformat(next_text)
                if next_date <= cursor:
                    raise RuntimeError("NSE ingestion API returned a non-advancing next_start_date.")
                cursor = next_date
            else:
                cursor = window_end + timedelta(days=1)
            time.sleep(0.25)
        # Next 365-day window begins at the day after the completed window.
    after = requester("GET", base + "/api/exchange-intelligence/health", "")
    summary["bar_rows_after"] = int(after.get("bar_rows", 0))
    summary["evidence_rows_after"] = int(after.get("evidence_rows", 0))
    summary["database"] = after.get("database", "UNKNOWN")
    error_rate = len(summary["errors"]) / max(summary["sessions_attempted"], 1)
    summary["error_rate"] = round(error_rate, 4)
    database_name = str(summary["database"]).lower()
    durable_postgres = "postgres" in database_name
    if summary["rows_ingested"] <= 0 or summary["bar_rows_after"] <= 0:
        status = "FAIL"
    elif summary["bar_rows_after"] < before_rows or not durable_postgres:
        status = "FAIL"
    elif error_rate > 0.25:
        status = "PARTIAL"
    elif summary["errors"]:
        status = "PARTIAL"
    else:
        status = "PASS"
    summary["status"] = status
    summary["completed_at_utc"] = datetime.now(timezone.utc).isoformat()
    event_type = "NSE_EOD_DAILY_INGEST" if mode == "daily" else "NSE_EOD_HISTORICAL_BACKFILL"
    log_entry = {
        "event_type": event_type,
        "actor": "MarketIntel GitHub Actions",
        "repository": os.getenv("GITHUB_REPOSITORY", "visvin02-tech/Market-Intel"),
        "branch": os.getenv("GITHUB_REF_NAME", ""),
        "commit_sha": os.getenv("GITHUB_SHA", ""),
        "workflow_run_id": os.getenv("GITHUB_RUN_ID", ""),
        "status": status,
        "details": {
            "mode": mode, "start_date": summary["start_date"], "end_date": summary["end_date"],
            "rows_ingested": summary["rows_ingested"], "bar_rows_after": summary["bar_rows_after"],
            "sessions_attempted": summary["sessions_attempted"], "error_count": len(summary["errors"]),
            "error_rate": summary["error_rate"], "source": summary["source"],
            "price_adjustment": summary["price_adjustment"], "dataset_class": summary["dataset_class"],
            "model_cutoff": MODEL_CUTOFF.isoformat(), "database": summary["database"],
        },
    }
    summary["logbook_append"] = requester("POST", base + "/api/admin/development-logbook", token, log_entry)
    return summary


def main() -> int:
    token = os.getenv("MARKETINTEL_API_TOKEN", "") or os.getenv("MARKETINTEL_GITHUB_OIDC_TOKEN", "")
    api_base = os.getenv("MARKETINTEL_API_BASE_URL", DEFAULT_BASE_URL)
    event_name = os.getenv("GITHUB_EVENT_NAME", "")
    mode = os.getenv("MODE", "daily" if event_name == "schedule" else "backfill").strip().lower()
    if mode not in {"backfill", "daily"}:
        raise SystemExit("MODE must be backfill or daily")
    start, end, max_sessions, dataset_class = choose_window(mode, os.getenv("START_DATE", ""), os.getenv("END_DATE", ""))
    result = run_backfill(start, end, mode, api_base, token, max_sessions=max_sessions)
    result["dataset_class"] = dataset_class
    out = Path("artifacts")
    out.mkdir(parents=True, exist_ok=True)
    (out / "nse_history_backfill.json").write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k not in {"errors", "batches"}}, indent=2))
    return 0 if result["status"] in {"PASS", "PARTIAL"} else 1


if __name__ == "__main__":
    sys.exit(main())
