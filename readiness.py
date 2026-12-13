"""Read-only production readiness checks; never exposes secret values."""
import os
import sqlite3
from pathlib import Path
from fastapi import APIRouter

router = APIRouter(prefix="/api/system", tags=["system-readiness"])
REQUIRED_TABLES = {"direction_ledger", "audit", "schema_migrations"}

def programme_logbook_enabled():
    return os.getenv("MARKETINTEL_ENABLE_PROGRAMME_LOGBOOK", "").strip().lower() in {"1", "true", "yes"}

def database_probe():
    url = os.getenv("DATABASE_URL", "").strip()
    required_tables = set(REQUIRED_TABLES)
    logbook_required = programme_logbook_enabled()
    if logbook_required:
        required_tables.add("programme_logbook")
    if url:
        try:
            import psycopg
            with psycopg.connect(url, connect_timeout=5, sslmode="require") as conn:
                with conn.cursor() as cur:
                    cur.execute("SELECT 1")
                    cur.fetchone()
                    cur.execute(
                        "SELECT table_name FROM information_schema.tables "
                        "WHERE table_schema = current_schema() AND table_type = 'BASE TABLE'"
                    )
                    tables = sorted(row[0] for row in cur.fetchall())
                    missing = sorted(required_tables - set(tables))
                    migration_version = 0
                    if "schema_migrations" in tables:
                        cur.execute("SELECT COALESCE(MAX(version), 0) FROM schema_migrations")
                        migration_version = int(cur.fetchone()[0])
                    market_data_bar_rows = 0
                    market_data_evidence_rows = 0
                    if "mi_exchange_bars" in tables:
                        cur.execute("SELECT COUNT(*) FROM mi_exchange_bars")
                        market_data_bar_rows = int(cur.fetchone()[0])
                    if "mi_exchange_evidence" in tables:
                        cur.execute("SELECT COUNT(*) FROM mi_exchange_evidence")
                        market_data_evidence_rows = int(cur.fetchone()[0])
            return {
                "configured": True, "reachable": True, "engine": "postgresql",
                "persistence": "database", "schema_ready": not missing,
                "tables": tables, "missing_tables": missing,
                "migration_version": migration_version,
                "programme_logbook_required": logbook_required,
                "programme_logbook_present": "programme_logbook" in tables,
            "market_data_bar_rows": conn.execute("SELECT COUNT(*) FROM mi_exchange_bars").fetchone()[0] if "mi_exchange_bars" in tables else 0,
            "market_data_evidence_rows": conn.execute("SELECT COUNT(*) FROM mi_exchange_evidence").fetchone()[0] if "mi_exchange_evidence" in tables else 0,
                "market_data_bar_rows": market_data_bar_rows,
                "market_data_evidence_rows": market_data_evidence_rows,
            }
        except Exception as exc:
            return {
                "configured": True, "reachable": False, "engine": "postgresql",
                "persistence": "unknown", "schema_ready": False,
                "error_class": type(exc).__name__,
            }

    path = Path(os.getenv("MARKETINTEL_DB", "marketintel_v12.db"))
    if not path.exists():
        return {
            "configured": False, "reachable": False, "engine": "sqlite",
            "persistence": "ephemeral_on_render", "schema_ready": False,
            "path_exists": False,
            "warning": "DATABASE_URL is not configured; Render filesystem is ephemeral.",
            "programme_logbook_required": logbook_required,
            "programme_logbook_present": "programme_logbook" in tables,
        }
    try:
        conn = sqlite3.connect(str(path))
        try:
            rows = conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
            ).fetchall()
            tables = sorted(row[0] for row in rows)
            market_data_bar_rows = conn.execute("SELECT COUNT(*) FROM mi_exchange_bars").fetchone()[0] if "mi_exchange_bars" in tables else 0
            market_data_evidence_rows = conn.execute("SELECT COUNT(*) FROM mi_exchange_evidence").fetchone()[0] if "mi_exchange_evidence" in tables else 0
        finally:
            conn.close()
        missing = sorted(required_tables - set(tables))
        return {
            "configured": False, "reachable": True, "engine": "sqlite",
            "persistence": "ephemeral_on_render", "schema_ready": not missing,
            "path_exists": True, "tables": tables, "missing_tables": missing,
            "programme_logbook_required": logbook_required,
            "programme_logbook_present": "programme_logbook" in tables,
            "market_data_bar_rows": market_data_bar_rows,
            "market_data_evidence_rows": market_data_evidence_rows,
            "warning": "DATABASE_URL is not configured; Render filesystem is ephemeral.",
        }
    except Exception as exc:
        return {
            "configured": False, "reachable": False, "engine": "sqlite",
            "persistence": "unknown", "schema_ready": False,
            "error_class": type(exc).__name__,
        }

@router.get("/readiness")
def readiness():
    db = database_probe()
    provider = bool(os.getenv("MARKET_DATA_JSON_URL", "").strip())
    programme_enabled = programme_logbook_enabled()
    programme_logbook_present = "programme_logbook" in db.get("tables", [])
    programme_logbook_ok = (not programme_enabled) or programme_logbook_present
    stored_market_bars = int(db.get("market_data_bar_rows", 0) or 0)
    stored_market_evidence = int(db.get("market_data_evidence_rows", 0) or 0)
    token = bool(os.getenv("MARKETINTEL_API_TOKEN", "").strip())
    research = bool(os.getenv("MARKETINTEL_RESEARCH_API_URL", "").strip())
    research_token = bool(os.getenv("MARKETINTEL_RESEARCH_API_TOKEN", "").strip())
    from storage_architecture import storage_status
    storage = storage_status()
    persistent_db_connected = bool(db.get("configured") and db.get("reachable") and db.get("schema_ready"))
    checks = {
        "object_archive": {"code": "optional_r2_parquet_archive", "connected": storage["object_archive"] == "CONFIGURED", "status": storage["object_archive"], "details": {"missing_variables": storage["r2_missing_variables"], "format": storage["archive_format"]}},
        "market_data_adapter": {
            "code": "official_eod_connector_v1",
            "connected": provider or stored_market_bars > 0,
            "status": "CONFIGURED" if provider else ("EOD_HISTORY_INGESTED" if stored_market_bars > 0 else "IMPLEMENTED_NOT_INGESTED"),
            "details": {
                "external_provider_url_configured": provider,
                "official_nse_eod_backfill": "AVAILABLE",
                "stored_bar_rows": stored_market_bars,
                "stored_evidence_rows": stored_market_evidence,
                "note": "Public EOD backfill is implemented; no historical bars are currently stored in the production database."
            }
        },
        "programme_logbook": {
            "required": programme_enabled,
            "connected": programme_logbook_ok,
            "status": "CONNECTED" if programme_logbook_ok and programme_enabled else ("NOT_ENABLED" if not programme_enabled else "MISSING"),
            "details": {"table_present": programme_logbook_present}
        },
        "persistent_database": {
            "code": "implemented_v2", "connected": persistent_db_connected,
            "status": "CONNECTED" if persistent_db_connected else "NOT_CONNECTED",
            "details": db,
        },
        "api_token": {"code": "implemented", "configured_on_render": token, "status": "CONFIGURED" if token else "MISSING"},
        "historical_predictive_decisions": {"code": "historical_only_v1", "connected": True, "status": "AVAILABLE", "path": "/api/historical/decision", "live_market_feed_required": False, "note": "Historical-only OHLCV forecasting is available independently of the live price adapter; caller-supplied provenance remains unauthenticated."},
        "scenario_decision_engine": {"code": "implemented_v1", "connected": True, "status": "AVAILABLE", "path": "/api/decision/scenarios", "note": "Probability-weighted BEAR/BASE/BULL Apply-or-Buy vs Wait/Avoid, risk limits, expected rupee outcomes and evidence fail-closed gate. Requires analyst-entered, sourced scenario assumptions."},
        "full_intelligence": {"code": "partial_api_foundation", "connected": research and research_token, "status": "CONNECTED" if research and research_token else "NOT_CONNECTED", "missing": [] if research and research_token else ["authorized research/evidence provider", "automated filings and source ingestion", "independent evidence verification", "historical comparable-outcome probability calibration"]},
        "dashboard": {"code": "deployed_builtin_dashboard", "connected": True, "status": "AVAILABLE", "path": "/dashboard", "features": ["readiness", "scenario decision lab"]},
        "end_to_end_trade": {
            "code": "fail_closed_preflight", "connected": False, "status": "BLOCKED_NO_TRADE",
            "missing": (["fresh licensed price feed"] if not provider else [])
                      + (["full research engine"] if not (research and research_token) else [])
                      + (["durable database"] if not persistent_db_connected else [])
                      + ["validated risk policy", "broker integration is intentionally disabled"]
        },
        "github_actions_secret": {"status": "OPERATOR_CHECK_REQUIRED", "note": "This service cannot read GitHub repository secret values. Verify current Actions secret configuration."}
    }
    critical_not_ready = (
        not persistent_db_connected or not provider or not token or
        not (research and research_token) or not programme_logbook_ok
    )
    return {
        "service": "MarketIntel",
        "overall": "NOT_PRODUCTION_READY" if critical_not_ready else "READY_FOR_REVIEW",
        "checks": checks,
        "storage_architecture": storage,
        "policy": "Scenario outputs are calculated from supplied assumptions. This readiness endpoint does not issue a standalone recommendation or place orders; missing/conflicting evidence means NO ACTION."
    }
