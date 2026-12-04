"""Read-only production readiness checks; never exposes secret values."""
import os
from pathlib import Path
from fastapi import APIRouter

router = APIRouter(prefix="/api/system", tags=["system-readiness"])

def database_probe():
    url = os.getenv("DATABASE_URL", "").strip()
    if url:
        try:
            import psycopg
            with psycopg.connect(url, connect_timeout=5, sslmode="require") as conn:
                with conn.cursor() as cur:
                    cur.execute("SELECT 1")
                    cur.fetchone()
            return {"configured": True, "reachable": True, "engine": "postgresql", "persistence": "database"}
        except Exception as exc:
            return {"configured": True, "reachable": False, "engine": "postgresql", "persistence": "unknown",
                    "error_class": type(exc).__name__}
    path = Path(os.getenv("MARKETINTEL_DB", "marketintel_v12.db"))
    return {"configured": False, "reachable": True, "engine": "sqlite", "persistence": "ephemeral_on_render",
            "path_exists": path.exists(), "warning": "DATABASE_URL is not configured; Render filesystem is ephemeral."}

@router.get("/readiness")
def readiness():
    db = database_probe()
    provider = bool(os.getenv("MARKET_DATA_JSON_URL", "").strip())
    token = bool(os.getenv("MARKETINTEL_API_TOKEN", "").strip())
    research = bool(os.getenv("MARKETINTEL_RESEARCH_API_URL", "").strip())
    research_token = bool(os.getenv("MARKETINTEL_RESEARCH_API_TOKEN", "").strip())
    checks = {
        "market_data_adapter": {"code": "implemented", "connected": provider, "status": "CONFIGURED" if provider else "NOT_CONNECTED"},
        "persistent_database": {"code": "implemented", "connected": bool(db.get("configured") and db.get("reachable")), "status": "CONNECTED" if db.get("configured") and db.get("reachable") else "NOT_CONNECTED", "details": db},
        "api_token": {"code": "implemented", "configured_on_render": token, "status": "CONFIGURED" if token else "MISSING"},
        "scenario_decision_engine": {"code": "implemented_v1", "connected": True, "status": "AVAILABLE", "path": "/api/decision/scenarios", "note": "Probability-weighted BEAR/BASE/BULL Apply-or-Buy vs Wait/Avoid, risk limits, expected rupee outcomes and evidence fail-closed gate. Requires analyst-entered, sourced scenario assumptions."},
        "full_intelligence": {"code": "partial_api_foundation", "connected": research and research_token, "status": "CONNECTED" if research and research_token else "NOT_CONNECTED", "missing": [] if research and research_token else ["authorized research/evidence provider", "automated filings and source ingestion", "independent evidence verification", "historical comparable-outcome probability calibration"]},
        "dashboard": {"code": "deployed_builtin_dashboard", "connected": True, "status": "AVAILABLE", "path": "/dashboard", "features": ["readiness", "scenario decision lab"]},
        "end_to_end_trade": {"code": "fail_closed_preflight", "connected": False, "status": "BLOCKED_NO_TRADE", "missing": ["fresh licensed price feed", "full research engine", "durable database", "validated risk policy", "broker integration is intentionally disabled"]},
        "github_actions_secret": {"status": "OPERATOR_CHECK_REQUIRED", "note": "This service cannot read GitHub repository secret values. The last monitor reported MARKETINTEL_API_TOKEN missing; verify current Actions secret configuration."}
    }
    return {"service": "MarketIntel", "overall": "NOT_PRODUCTION_READY" if any(
        checks[k].get("status") in {"NOT_CONNECTED", "MISSING", "BLOCKED_NO_TRADE"} for k in
        ["market_data_adapter", "persistent_database", "api_token", "full_intelligence", "end_to_end_trade"]
    ) else "READY_FOR_REVIEW", "checks": checks,
            "policy": "Scenario outputs are calculated from supplied assumptions. This readiness endpoint does not issue a standalone recommendation or place orders; missing/conflicting evidence means NO ACTION."}
