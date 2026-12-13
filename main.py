"""MarketIntel evidence-gated intelligence API."""
import os, sqlite3, json, secrets, hashlib
from datetime import datetime, timezone
from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, FileResponse
from pydantic import BaseModel, Field
from marketintel_direction import build_direction

app = FastAPI(title="MarketIntel", version="18.0.0")
from consumer_voc import router as consumer_voc_router
from ipo_decision import router as ipo_router
from ipo_demand_intelligence import router as ipo_demand_router
from ipo_feed import router as ipo_feed_router
from market_data_sources import router as market_data_router
from market_open_verification import router as market_open_router
from readiness import router as readiness_router
from trade_workflow import router as trade_router
from decision_scenarios import router as decision_scenarios_router
from marketintel_market_sensing import router as market_sensing_router
from pre_inflection_intelligence import router as pre_inflection_router
from exchange_intelligence import router as exchange_intelligence_router, BACKTEST as backtest_router
from forecast_integration import router as forecast_engine_router
from neural_intelligence import router as neural_router, initialize_neural_schema
from storage_architecture import router as storage_router
from risk_plan import router as risk_plan_router
from historical_intelligence import router as historical_intelligence_router
app.include_router(consumer_voc_router)
app.include_router(ipo_router)
app.include_router(ipo_demand_router)
app.include_router(ipo_feed_router)
app.include_router(market_data_router)
app.include_router(market_open_router)
app.include_router(readiness_router)
app.include_router(trade_router)
app.include_router(decision_scenarios_router)
app.include_router(market_sensing_router)
app.include_router(pre_inflection_router)
app.include_router(exchange_intelligence_router)
app.include_router(backtest_router)
app.include_router(forecast_engine_router)
app.include_router(neural_router)
app.include_router(storage_router)
app.include_router(risk_plan_router)
app.include_router(historical_intelligence_router)
DB_PATH = os.getenv("MARKETINTEL_DB", "marketintel_v12.db")

def initialize_database_schema():
    """Create the minimum durable ledger schema idempotently at application startup.

    Existing rows are preserved. CREATE TABLE IF NOT EXISTS plus a version ledger
    makes this safe to repeat on every deploy/restart.
    """
    c = connect()
    try:
        c.execute("CREATE TABLE IF NOT EXISTS schema_migrations(version INTEGER PRIMARY KEY, applied_at TEXT NOT NULL, description TEXT NOT NULL)")
        applied = c.execute("SELECT version FROM schema_migrations WHERE version=?", (1,)).fetchone()
        if applied is None:
            c.execute(
                "INSERT INTO schema_migrations(version, applied_at, description) VALUES(?,?,?)",
                (1, datetime.now(timezone.utc).isoformat(), "Initial direction ledger and audit schema")
            )
        logbook_enabled = os.getenv("MARKETINTEL_ENABLE_PROGRAMME_LOGBOOK", "").lower() == "true"
        applied2 = c.execute("SELECT version FROM schema_migrations WHERE version=?", (2,)).fetchone()
        if applied2 is None and logbook_enabled:
            if isinstance(c, PgCompat):
                c.execute("""CREATE TABLE IF NOT EXISTS programme_logbook (
                    id BIGSERIAL PRIMARY KEY, created_at TEXT NOT NULL, event_type TEXT NOT NULL,
                    summary TEXT NOT NULL, status TEXT NOT NULL, repo_branch TEXT NOT NULL,
                    commit_sha TEXT NOT NULL, deploy_id TEXT NOT NULL, workflow_run_id TEXT NOT NULL,
                    source_manifest_sha256 TEXT NOT NULL, details TEXT NOT NULL,
                    previous_hash TEXT NOT NULL, entry_hash TEXT NOT NULL UNIQUE)""")
                c.execute("""CREATE OR REPLACE FUNCTION mi_programme_logbook_reject_mutation()
                    RETURNS trigger LANGUAGE plpgsql AS $$
                    BEGIN RAISE EXCEPTION 'programme_logbook is append-only'; END; $$""")
                c.execute("DROP TRIGGER IF EXISTS mi_programme_logbook_no_mutation ON programme_logbook")
                c.execute("""CREATE TRIGGER mi_programme_logbook_no_mutation
                    BEFORE UPDATE OR DELETE ON programme_logbook
                    FOR EACH ROW EXECUTE FUNCTION mi_programme_logbook_reject_mutation()""")
            else:
                c.execute("""CREATE TABLE IF NOT EXISTS programme_logbook (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, created_at TEXT NOT NULL, event_type TEXT NOT NULL,
                    summary TEXT NOT NULL, status TEXT NOT NULL, repo_branch TEXT NOT NULL,
                    commit_sha TEXT NOT NULL, deploy_id TEXT NOT NULL, workflow_run_id TEXT NOT NULL,
                    source_manifest_sha256 TEXT NOT NULL, details TEXT NOT NULL,
                    previous_hash TEXT NOT NULL, entry_hash TEXT NOT NULL UNIQUE)""")
                c.execute("""CREATE TRIGGER IF NOT EXISTS mi_programme_logbook_no_update
                    BEFORE UPDATE ON programme_logbook BEGIN
                    SELECT RAISE(ABORT, 'programme_logbook is append-only'); END""")
                c.execute("""CREATE TRIGGER IF NOT EXISTS mi_programme_logbook_no_delete
                    BEFORE DELETE ON programme_logbook BEGIN
                    SELECT RAISE(ABORT, 'programme_logbook is append-only'); END""")
            c.execute(
                "INSERT INTO schema_migrations(version, applied_at, description) VALUES(?,?,?)",
                (2, datetime.now(timezone.utc).isoformat(), "Append-only hash-chained programme logbook")
            )
        c.commit()
    finally:
        c.close()

@app.on_event("startup")
def initialize_persistent_schema():
    # If DATABASE_URL is set but invalid/unreachable, fail startup rather than
    # silently claiming persistence while writing to an ephemeral SQLite file.
    initialize_database_schema()
    initialize_neural_schema()

@app.middleware("http")
async def secure_mutations(request: Request, call_next):
    if request.method in {"POST","PUT","PATCH","DELETE"}:
        token = os.getenv("MARKETINTEL_API_TOKEN", "")
        if not token:
            return JSONResponse(status_code=503, content={"detail":"Write API disabled until MARKETINTEL_API_TOKEN is configured."})
        header = request.headers.get("authorization","")
        if not header.startswith("Bearer ") or not secrets.compare_digest(header[7:],token):
            return JSONResponse(status_code=401, content={"detail":"Bearer token required."})
    return await call_next(request)

class PgCompat:
    def __init__(self,url):
        import psycopg
        from psycopg.rows import dict_row
        self.conn=psycopg.connect(url,sslmode="require",row_factory=dict_row)
    def execute(self,sql,params=()):
        return self.conn.execute(sql.replace("?","%s"),params)
    def commit(self): self.conn.commit()
    def close(self): self.conn.close()
    def __enter__(self): return self
    def __exit__(self,typ,val,tb):
        if typ is None:self.conn.commit()
        else:self.conn.rollback()
        self.conn.close()

def connect():
    url=os.getenv("DATABASE_URL","").strip()
    if url:
        c=PgCompat(url)
        c.execute("CREATE TABLE IF NOT EXISTS direction_ledger(id BIGSERIAL PRIMARY KEY,created_at TEXT NOT NULL,domain TEXT NOT NULL,subject TEXT NOT NULL,direction TEXT NOT NULL,payload TEXT NOT NULL)")
        c.execute("CREATE TABLE IF NOT EXISTS audit(id BIGSERIAL PRIMARY KEY,created_at TEXT NOT NULL,event TEXT NOT NULL,payload TEXT NOT NULL)")
        return c
    c=sqlite3.connect(DB_PATH);c.row_factory=sqlite3.Row
    c.execute("""CREATE TABLE IF NOT EXISTS direction_ledger(id INTEGER PRIMARY KEY,created_at TEXT NOT NULL,domain TEXT NOT NULL,subject TEXT NOT NULL,direction TEXT NOT NULL,payload TEXT NOT NULL)""")
    c.execute("""CREATE TABLE IF NOT EXISTS audit(id INTEGER PRIMARY KEY,created_at TEXT NOT NULL,event TEXT NOT NULL,payload TEXT NOT NULL)""")
    return c

class ProgrammeLogbookRequest(BaseModel):
    event_type: str = Field(min_length=3, max_length=64)
    summary: str = Field(min_length=3, max_length=1000)
    status: str = Field(pattern="^(PASS|PARTIAL|BLOCKED|FAIL)$")
    repo_branch: str = Field(default="", max_length=128)
    commit_sha: str = Field(default="", max_length=64)
    deploy_id: str = Field(default="", max_length=128)
    workflow_run_id: str = Field(default="", max_length=128)
    source_manifest_sha256: str = Field(default="", max_length=64)
    details: dict = Field(default_factory=dict)


def _has_secret_key(value):
    forbidden = ("token", "password", "secret", "credential", "connection_string",
                 "database_url", "api_key", "private_key", "authorization")
    if isinstance(value, dict):
        for key, child in value.items():
            if any(term in str(key).lower() for term in forbidden) or _has_secret_key(child):
                return True
    elif isinstance(value, list):
        return any(_has_secret_key(item) for item in value)
    return False


def append_programme_logbook_entry(req: ProgrammeLogbookRequest):
    if _has_secret_key(req.details):
        from fastapi import HTTPException
        raise HTTPException(status_code=422, detail="Secret-like fields are not permitted in the programme logbook.")
    details_json = json.dumps(req.details, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    if len(details_json.encode("utf-8")) > 12000:
        from fastapi import HTTPException
        raise HTTPException(status_code=413, detail="Logbook details exceed the 12 KB limit.")
    created_at = datetime.now(timezone.utc).isoformat()
    payload = {
        "created_at": created_at, "event_type": req.event_type, "summary": req.summary,
        "status": req.status, "repo_branch": req.repo_branch, "commit_sha": req.commit_sha,
        "deploy_id": req.deploy_id, "workflow_run_id": req.workflow_run_id,
        "source_manifest_sha256": req.source_manifest_sha256, "details": req.details
    }
    canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    with connect() as c:
        previous = c.execute("SELECT entry_hash FROM programme_logbook ORDER BY id DESC LIMIT 1").fetchone()
        previous_hash = previous["entry_hash"] if previous else "GENESIS"
        entry_hash = hashlib.sha256((previous_hash + "\n" + canonical).encode("utf-8")).hexdigest()
        c.execute("""INSERT INTO programme_logbook
            (created_at,event_type,summary,status,repo_branch,commit_sha,deploy_id,workflow_run_id,
             source_manifest_sha256,details,previous_hash,entry_hash)
            VALUES(?,?,?,?,?,?,?,?,?,?,?,?)""",
            (created_at, req.event_type, req.summary, req.status, req.repo_branch, req.commit_sha,
             req.deploy_id, req.workflow_run_id, req.source_manifest_sha256, details_json,
             previous_hash, entry_hash))
    return {"status": "recorded", "created_at": created_at, "entry_hash": entry_hash,
            "previous_hash": previous_hash}


def verify_programme_logbook():
    with connect() as c:
        rows = c.execute("""SELECT created_at,event_type,summary,status,repo_branch,commit_sha,
            deploy_id,workflow_run_id,source_manifest_sha256,details,previous_hash,entry_hash
            FROM programme_logbook ORDER BY id ASC""").fetchall()
    previous_hash = "GENESIS"
    verified = 0
    for row in rows:
        try:
            details = json.loads(row["details"])
            payload = {
                "created_at": row["created_at"], "event_type": row["event_type"],
                "summary": row["summary"], "status": row["status"], "repo_branch": row["repo_branch"],
                "commit_sha": row["commit_sha"], "deploy_id": row["deploy_id"],
                "workflow_run_id": row["workflow_run_id"],
                "source_manifest_sha256": row["source_manifest_sha256"], "details": details
            }
            canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            expected = hashlib.sha256((previous_hash + "\n" + canonical).encode("utf-8")).hexdigest()
            if row["previous_hash"] != previous_hash or row["entry_hash"] != expected:
                return {"valid": False, "verified_entries": verified, "entry_count": len(rows)}
            previous_hash = row["entry_hash"]
            verified += 1
        except Exception:
            return {"valid": False, "verified_entries": verified, "entry_count": len(rows)}
    return {"valid": True, "verified_entries": verified, "entry_count": len(rows),
            "latest_entry_hash": previous_hash if rows else None}


@app.get("/api/programme/logbook/health")
def programme_logbook_health():
    database = "postgres_configured" if os.getenv("DATABASE_URL") else "sqlite_ephemeral"
    if os.getenv("MARKETINTEL_ENABLE_PROGRAMME_LOGBOOK", "").lower() != "true" or database != "postgres_configured":
        return {"status": "blocked", "database": database, "reason": "DURABLE_POSTGRES_AND_EXPLICIT_FEATURE_FLAG_REQUIRED"}
    with connect() as c:
        row = c.execute("SELECT COUNT(*) AS entry_count, MAX(created_at) AS latest_entry_at FROM programme_logbook").fetchone()
    return {"status": "ok", "database": database, "entry_count": row["entry_count"],
            "latest_entry_at": row["latest_entry_at"]}


@app.get("/api/programme/logbook/verify")
def programme_logbook_verify():
    from fastapi import HTTPException
    if os.getenv("MARKETINTEL_ENABLE_PROGRAMME_LOGBOOK", "").lower() != "true" or not os.getenv("DATABASE_URL"):
        raise HTTPException(status_code=503, detail="PROGRAMME_LOGBOOK_NOT_CONFIGURED")
    result = verify_programme_logbook()
    return {"status": "ok" if result["valid"] else "integrity_error", **result}


@app.post("/api/programme/logbook")
def programme_logbook_append(req: ProgrammeLogbookRequest):
    from fastapi import HTTPException
    if os.getenv("MARKETINTEL_ENABLE_PROGRAMME_LOGBOOK", "").lower() != "true" or not os.getenv("DATABASE_URL"):
        raise HTTPException(status_code=503, detail="PROGRAMME_LOGBOOK_NOT_CONFIGURED")
    return append_programme_logbook_entry(req)


class DirectionRequest(BaseModel):
    domain: str
    subject: str
    verified: bool = False
    critical_gaps: list[str] = Field(default_factory=list)
    source_references: list[str] = Field(default_factory=list)
    insight: str = ""
    direction: str = "NO RECOMMENDATION"
    action_now: str = ""
    rationale: str = ""
    risk_controls: list[str] = Field(default_factory=list)
    invalidation: str = ""
    horizon: str = ""
    confidence: str = "UNRATED"
    internal_tasks: list[dict] = Field(default_factory=list)

@app.get("/")
def root():
    return {"service":"MarketIntel","version":"18.0.0","status":"running","dashboard":"/dashboard","docs":"/docs","health":"/api/health","market_open_verification":["/api/market-open/sources","/api/market-open/verify"],"readiness":"/api/system/readiness","trade_preflight":"/api/trade/preflight","decision_scenarios":"/api/decision/scenarios","exchange_intelligence":"/api/exchange-intelligence/health","backtesting":"/api/backtest/health","risk_plan":"/api/risk-plan/health","historical_intelligence":"/api/historical/health","historical_decision":"/api/historical/decision","historical_decision_from_store":"/api/historical/decision/{symbol}","consumer_voc":["/api/consumer/testimony","/api/consumer/reviews/run","/api/consumer/problem-statements","/api/consumer/research-queue"],"ipo":["/api/ipo/health","/api/ipo/feed","/api/ipo/feed/health","/api/ipo/feed/refresh","/api/ipo/apply-vs-wait","/api/ipo/rank","/api/ipo/demand-health","/api/ipo/demand-assessment"]}

@app.get("/dashboard")
def dashboard():
    return FileResponse(Path(__file__).resolve().parent / "dashboard.html", media_type="text/html")

@app.get("/neural")
def neural_dashboard():
    return FileResponse(Path(__file__).resolve().parent / "neural_dashboard.html", media_type="text/html")

@app.get("/api/health")
def health():
    return {"status":"ok","service":"MarketIntel","version":"18.0.0","direction_api":"ready","decision_scenarios":"probability-weighted apply/buy vs wait vs avoid; evidence-gated","consumer_voc":"testimony review API ready","ipo_decision_engine":"evidence-gated candidate comparison; public NSE/BSE feed adapter enabled; live source reachability available at /api/ipo/feed","ipo_business_demand_qib":"business-pull, consumer demand, unit economics, valuation and institutional-conviction assessment mounted at /api/ipo/demand-health","database":"postgres_configured" if os.getenv("DATABASE_URL") else "sqlite_ephemeral","market_data":"provider configured; live validation at /api/market-data/snapshot" if os.getenv("MARKET_DATA_JSON_URL") else "NOT CONNECTED","api_token":"configured" if os.getenv("MARKETINTEL_API_TOKEN") else "MISSING","dashboard":"/dashboard","trade_workflow":"fail-closed preflight only; no broker orders","market_sensing":"/api/market-sensing/health","market_sensing_status":"mounted; inputs remain evidence-gated","pre_inflection":"/api/pre-inflection/health","pre_inflection_status":"evidence-scoring API mounted; live discovery not connected","exchange_intelligence":"/api/exchange-intelligence/health","historical_backtesting":"/api/backtest/health","historical_predictive_decisions":"/api/historical/health","historical_mode":"HISTORICAL_ONLY; no live market feed required","risk_plan":"conditional entry and position-risk planner at /api/risk-plan/health","release_commit":os.getenv("RENDER_GIT_COMMIT","unknown")}

@app.get("/api/intelligence/directions")
def list_directions(domain: str|None=None, limit: int=50):
    limit=max(1,min(limit,200))
    with connect() as c:
        if domain:
            rows=c.execute("SELECT * FROM direction_ledger WHERE domain=? ORDER BY id DESC LIMIT ?",(domain.upper(),limit)).fetchall()
        else:
            rows=c.execute("SELECT * FROM direction_ledger ORDER BY id DESC LIMIT ?",(limit,)).fetchall()
    return {"items":[{"id":r["id"],"created_at":r["created_at"],"direction":json.loads(r["payload"])} for r in rows]}

@app.post("/api/intelligence/direction")
def publish_direction(req: DirectionRequest):
    report=build_direction(**req.model_dump())
    now=datetime.now(timezone.utc).isoformat()
    with connect() as c:
        c.execute("INSERT INTO direction_ledger(created_at,domain,subject,direction,payload) VALUES(?,?,?,?,?)",
          (now,report["domain"],report["subject"],report["direction"],json.dumps(report,ensure_ascii=False)))
        c.execute("INSERT INTO audit(created_at,event,payload) VALUES(?,?,?)",
          (now,"direction_published",json.dumps({"domain":report["domain"],"subject":report["subject"],"status":report["internal_status"]})))
    return {"published_at":now,"direction":report}
