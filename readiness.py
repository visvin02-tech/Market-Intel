"""Read-only production readiness checks; never exposes secret values."""
import os
import sqlite3
from pathlib import Path
from urllib.parse import urlparse
from fastapi import APIRouter

router = APIRouter(prefix="/api/system", tags=["system-readiness"])
REQUIRED_TABLES = {"direction_ledger", "audit", "schema_migrations"}


def database_identity(url):
    host = (urlparse(url).hostname or "").lower()
    provider = "PostgreSQL-compatible"
    detected_region = ""
    if host.endswith(".neon.tech"):
        provider = "Neon"
        region_map = {
            "us-west-2": "oregon", "us-east-2": "ohio",
            "eu-central-1": "frankfurt", "ap-southeast-1": "singapore",
            "us-east-1": "virginia", "eu-west-1": "ireland",
        }
        for marker, region in region_map.items():
            if marker in host:
                detected_region = region
                break
    elif host.endswith(".supabase.co"):
        provider = "Supabase"
    elif host.endswith(".render.com"):
        provider = "Render"
        for region in ("oregon", "singapore", "frankfurt", "ohio", "virginia"):
            if region in host:
                detected_region = region
                break
    elif "prisma-data.net" in host:
        provider = "Prisma Postgres"
    elif "aivencloud.com" in host:
        provider = "Aiven"
    override = os.getenv("MARKETINTEL_DATABASE_REGION", "").strip().lower()
    region = override or detected_region or "UNKNOWN"
    return {
        "provider": provider,
        "region": region,
        "region_source": "environment_override" if override else ("hostname" if detected_region else "not_exposed_by_provider_hostname"),
    }

def database_probe():
    url = os.getenv("DATABASE_URL", "").strip()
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
                    missing = sorted(REQUIRED_TABLES - set(tables))
                    migration_version = 0
                    if "schema_migrations" in tables:
                        cur.execute("SELECT COALESCE(MAX(version), 0) FROM schema_migrations")
                        migration_version = int(cur.fetchone()[0])
            logbook_info = {}
            for table_name in ("development_logbook", "programme_logbook"):
                if table_name in tables:
                    with psycopg.connect(url, connect_timeout=5, sslmode="require") as log_conn:
                        with log_conn.cursor() as log_cur:
                            log_cur.execute(f"SELECT COUNT(*) FROM {table_name}")
                            row_count = int(log_cur.fetchone()[0])
                            log_cur.execute(
                                "SELECT column_name, data_type FROM information_schema.columns "
                                "WHERE table_schema = current_schema() AND table_name = %s "
                                "ORDER BY ordinal_position", (table_name,)
                            )
                            columns = [{"name": row[0], "type": row[1]} for row in log_cur.fetchall()]
                    logbook_info[table_name] = {"rows": row_count, "columns": columns}
            return {
                "configured": True, "reachable": True, "engine": "postgresql",
                "persistence": "database", "schema_ready": not missing,
                "provider_region": database_identity(url),
                "tables": tables, "missing_tables": missing,
                "migration_version": migration_version,
                "logbook_tables": logbook_info,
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
        }
    try:
        conn = sqlite3.connect(str(path))
        try:
            rows = conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
            ).fetchall()
            tables = sorted(row[0] for row in rows)
        finally:
            conn.close()
        missing = sorted(REQUIRED_TABLES - set(tables))
        return {
            "configured": False, "reachable": True, "engine": "sqlite",
            "persistence": "ephemeral_on_render", "schema_ready": not missing,
            "path_exists": True, "tables": tables, "missing_tables": missing,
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
    token = bool(os.getenv("MARKETINTEL_API_TOKEN", "").strip())
    research = bool(os.getenv("MARKETINTEL_RESEARCH_API_URL", "").strip())
    research_token = bool(os.getenv("MARKETINTEL_RESEARCH_API_TOKEN", "").strip())
    from storage_architecture import storage_status
    storage = storage_status()
    persistent_db_connected = bool(db.get("configured") and db.get("reachable") and db.get("schema_ready"))
    checks = {
        "object_archive": {"code": "optional_r2_parquet_archive", "connected": storage["object_archive"] == "CONFIGURED", "status": storage["object_archive"], "details": {"missing_variables": storage["r2_missing_variables"], "format": storage["archive_format"]}},
        "market_data_adapter": {"code": "implemented", "connected": provider, "status": "CONFIGURED" if provider else "NOT_CONNECTED"},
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
        "end_to_end_trade": {"code": "fail_closed_preflight", "connected": False, "status": "BLOCKED_NO_TRADE", "missing": ["fresh licensed price feed", "full research engine", "durable database", "validated risk policy", "broker integration is intentionally disabled"]},
        "github_actions_secret": {"status": "OPERATOR_CHECK_REQUIRED", "note": "This service cannot read GitHub repository secret values. Verify current Actions secret configuration."}
    }
    critical_not_ready = (
        not persistent_db_connected or not provider or not token or
        not (research and research_token)
    )
    return {
        "service": "MarketIntel",
        "overall": "NOT_PRODUCTION_READY" if critical_not_ready else "READY_FOR_REVIEW",
        "checks": checks,
        "storage_architecture": storage,
        "policy": "Scenario outputs are calculated from supplied assumptions. This readiness endpoint does not issue a standalone recommendation or place orders; missing/conflicting evidence means NO ACTION."
    }
