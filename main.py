"""MarketIntel evidence-gated intelligence API."""
import os, sqlite3, json, secrets, re
from datetime import datetime, timezone
from pathlib import Path
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse, FileResponse
from pydantic import BaseModel, Field
from marketintel_direction import build_direction

app = FastAPI(title="MarketIntel", version="18.0.0")
from consumer_voc import router as consumer_voc_router
from ipo_decision import router as ipo_router
from ipo_demand_intelligence import router as ipo_demand_router
from ipo_feed import router as ipo_feed_router
from ipo_prelisting import router as ipo_prelisting_router
from ipo_evidence_provenance import router as ipo_evidence_router
from ipo_intelligence_v2 import router as ipo_v2_router
from ipo_lifecycle_ledger import router as ipo_lifecycle_router
from ipo_orchestration import router as ipo_orchestration_router
from ipo_financial_analysis import router as ipo_financial_router
from ipo_filing_ingestion import router as ipo_filing_router
from ipo_subscription_ingestion import router as ipo_subscription_router
from ipo_local_document_underwriting import router as ipo_local_underwriting_router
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
app.include_router(ipo_prelisting_router)
app.include_router(ipo_evidence_router)
app.include_router(ipo_v2_router)
app.include_router(ipo_lifecycle_router)
app.include_router(ipo_orchestration_router)
app.include_router(ipo_financial_router)
app.include_router(ipo_filing_router)
app.include_router(ipo_subscription_router)
app.include_router(ipo_local_underwriting_router)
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
        applied_v3 = c.execute("SELECT version FROM schema_migrations WHERE version=?", (3,)).fetchone()
        if applied_v3 is None:
            c.execute(
                "INSERT INTO schema_migrations(version, applied_at, description) VALUES(?,?,?)",
                (3, datetime.now(timezone.utc).isoformat(), "Canonical append-only development and deployment logbook")
            )
        if os.getenv("DATABASE_URL", "").strip():
            c.execute("""CREATE OR REPLACE FUNCTION prevent_development_logbook_mutation()
                RETURNS trigger LANGUAGE plpgsql AS $$
                BEGIN RAISE EXCEPTION 'development_logbook is append-only'; END; $$""")
            c.execute("DROP TRIGGER IF EXISTS development_logbook_no_update ON development_logbook")
            c.execute("CREATE TRIGGER development_logbook_no_update BEFORE UPDATE OR DELETE ON development_logbook FOR EACH ROW EXECUTE FUNCTION prevent_development_logbook_mutation()")
        else:
            c.execute("""CREATE TRIGGER IF NOT EXISTS development_logbook_no_update
                BEFORE UPDATE ON development_logbook BEGIN SELECT RAISE(ABORT, 'development_logbook is append-only'); END""")
            c.execute("""CREATE TRIGGER IF NOT EXISTS development_logbook_no_delete
                BEFORE DELETE ON development_logbook BEGIN SELECT RAISE(ABORT, 'development_logbook is append-only'); END""")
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
    is_admin_logbook = request.url.path.startswith("/api/admin/")
    if is_admin_logbook or request.method in {"POST","PUT","PATCH","DELETE"}:
        token = os.getenv("MARKETINTEL_API_TOKEN", "")
        header = request.headers.get("authorization","")
        bearer = header[7:] if header.startswith("Bearer ") else ""
        valid_api_token = bool(token and bearer and secrets.compare_digest(bearer, token))
        valid_actions_oidc = False
        if not valid_api_token and bearer:
            from github_oidc import verify_github_actions_oidc
            valid_actions_oidc = verify_github_actions_oidc(bearer, request.method, request.url.path)
        if not valid_api_token and not valid_actions_oidc:
            if not token:
                return JSONResponse(status_code=503, content={"detail":"Write API disabled until an authorised API token or narrowly-scoped GitHub Actions OIDC identity is configured."})
            return JSONResponse(status_code=401, content={"detail":"Bearer token or authorised GitHub Actions identity required."})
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
        c.execute("""CREATE TABLE IF NOT EXISTS development_logbook(
            id BIGSERIAL PRIMARY KEY, recorded_at TIMESTAMPTZ NOT NULL, event_type TEXT NOT NULL,
            actor TEXT NOT NULL, repository TEXT NOT NULL, branch TEXT, commit_sha TEXT,
            deployment_id TEXT, workflow_run_id TEXT, status TEXT NOT NULL, details JSONB NOT NULL DEFAULT '{}'::jsonb
        )""")
        c.execute("CREATE INDEX IF NOT EXISTS idx_development_logbook_recorded_at ON development_logbook(recorded_at)")
        return c
    c=sqlite3.connect(DB_PATH);c.row_factory=sqlite3.Row
    c.execute("""CREATE TABLE IF NOT EXISTS direction_ledger(id INTEGER PRIMARY KEY,created_at TEXT NOT NULL,domain TEXT NOT NULL,subject TEXT NOT NULL,direction TEXT NOT NULL,payload TEXT NOT NULL)""")
    c.execute("""CREATE TABLE IF NOT EXISTS audit(id INTEGER PRIMARY KEY,created_at TEXT NOT NULL,event TEXT NOT NULL,payload TEXT NOT NULL)""")
    c.execute("""CREATE TABLE IF NOT EXISTS development_logbook(
        id INTEGER PRIMARY KEY AUTOINCREMENT, recorded_at TEXT NOT NULL, event_type TEXT NOT NULL,
        actor TEXT NOT NULL, repository TEXT NOT NULL, branch TEXT, commit_sha TEXT,
        deployment_id TEXT, workflow_run_id TEXT, status TEXT NOT NULL, details TEXT NOT NULL
    )""")
    c.execute("CREATE INDEX IF NOT EXISTS idx_development_logbook_recorded_at ON development_logbook(recorded_at)")
    return c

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
    return {"service":"MarketIntel","version":"18.0.0","status":"running","dashboard":"/dashboard","docs":"/docs","health":"/api/health","market_open_verification":["/api/market-open/sources","/api/market-open/verify"],"readiness":"/api/system/readiness","trade_preflight":"/api/trade/preflight","decision_scenarios":"/api/decision/scenarios","exchange_intelligence":"/api/exchange-intelligence/health","backtesting":"/api/backtest/health","risk_plan":"/api/risk-plan/health","historical_intelligence":"/api/historical/health","historical_decision":"/api/historical/decision","historical_decision_from_store":"/api/historical/decision/{symbol}","consumer_voc":["/api/consumer/testimony","/api/consumer/reviews/run","/api/consumer/problem-statements","/api/consumer/research-queue"],"ipo":["/api/ipo/health","/api/ipo/filings/health","/api/ipo/filings/ingest-discovered","/api/ipo/subscriptions/health","/api/ipo/financials/health","/api/ipo/feed","/api/ipo/feed/health","/api/ipo/feed/refresh","/api/ipo/apply-vs-wait","/api/ipo/rank","/api/ipo/demand-health","/api/ipo/demand-assessment","/api/ipo/prelisting-health","/api/ipo/prelisting-recommendation"]}

@app.get("/dashboard")
def dashboard():
    return FileResponse(Path(__file__).resolve().parent / "dashboard.html", media_type="text/html")

@app.get("/neural")
def neural_dashboard():
    return FileResponse(Path(__file__).resolve().parent / "neural_dashboard.html", media_type="text/html")

@app.get("/api/health")
def health():
    return {"status":"ok","service":"MarketIntel","version":"18.0.0","direction_api":"ready","decision_scenarios":"probability-weighted apply/buy vs wait vs avoid; evidence-gated","consumer_voc":"testimony review API ready","ipo_decision_engine":"evidence-gated candidate comparison plus pre-listing APPLY/APPLY SPECULATIVELY/WAIT/AVOID engine; live share-price feed not required for IPO application decisions","ipo_business_demand_qib":"business-pull, consumer demand, unit economics, valuation and institutional-conviction assessment mounted at /api/ipo/demand-health","ipo_filing_ingestion":"official PDF retrieval and page-level extraction; claim verification remains manual","ipo_subscription_ingestion":"official NSE/BSE JSON adapter; polling requires reviewed endpoint configuration","ipo_financial_analysis":"audited-input ratio calculator; no automated recommendation","database":"postgres_configured" if os.getenv("DATABASE_URL") else "sqlite_ephemeral","market_data":"provider configured; live validation at /api/market-data/snapshot" if os.getenv("MARKET_DATA_JSON_URL") else "NOT CONNECTED","api_token":"configured" if os.getenv("MARKETINTEL_API_TOKEN") else "MISSING","dashboard":"/dashboard","trade_workflow":"fail-closed preflight only; no broker orders","market_sensing":"/api/market-sensing/health","market_sensing_status":"mounted; inputs remain evidence-gated","pre_inflection":"/api/pre-inflection/health","pre_inflection_status":"evidence-scoring API mounted; live discovery not connected","exchange_intelligence":"/api/exchange-intelligence/health","historical_backtesting":"/api/backtest/health","historical_predictive_decisions":"/api/historical/health","historical_mode":"HISTORICAL_ONLY; no live market feed required","risk_plan":"conditional entry and position-risk planner at /api/risk-plan/health","release_commit":os.getenv("RENDER_GIT_COMMIT","unknown")}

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


class DevelopmentLogEntry(BaseModel):
    event_type: str = Field(min_length=2, max_length=80)
    actor: str = Field(default="MarketIntel Automation", max_length=80)
    repository: str = Field(default="visvin02-tech/Market-Intel", max_length=200)
    branch: str | None = Field(default=None, max_length=200)
    commit_sha: str | None = Field(default=None, max_length=64)
    deployment_id: str | None = Field(default=None, max_length=80)
    workflow_run_id: str | None = Field(default=None, max_length=40)
    status: str = Field(pattern="^(PASS|PARTIAL|BLOCKED|FAIL)$")
    details: dict = Field(default_factory=dict)

def _contains_secret_key(value):
    forbidden = ("token", "password", "secret", "credential", "connection_string",
                 "database_url", "api_key", "private_key", "authorization")
    if isinstance(value, dict):
        for key, child in value.items():
            if any(term in str(key).lower() for term in forbidden) or _contains_secret_key(child):
                return True
    elif isinstance(value, list):
        return any(_contains_secret_key(item) for item in value)
    return False


def _contains_secret_value(value):
    patterns = (
        re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/=-]{16,}"),
        re.compile(r"(?i)postgres(?:ql)?://[^\s]+"),
        re.compile(r"(?i)(?:api[_-]?key|token|password|secret)\s*[:=]\s*[^,\s]+"),
    )
    if isinstance(value, dict):
        return any(_contains_secret_value(child) for child in value.values())
    if isinstance(value, list):
        return any(_contains_secret_value(item) for item in value)
    if isinstance(value, str):
        return any(pattern.search(value) for pattern in patterns)
    return False


@app.post("/api/admin/development-logbook")
def append_development_log(entry: DevelopmentLogEntry):
    """Append one immutable engineering/deployment event to the database logbook."""
    if _contains_secret_key(entry.details) or _contains_secret_value(entry.details):
        raise HTTPException(status_code=422, detail="Secret-like logbook fields or values are not permitted.")
    details_json = json.dumps(entry.details, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    if len(details_json.encode("utf-8")) > 12000:
        raise HTTPException(status_code=413, detail="Logbook details exceed the 12 KB limit.")
    now_dt = datetime.now(timezone.utc)
    now = now_dt.isoformat()
    recorded_at = now_dt if os.getenv("DATABASE_URL", "").strip() else now
    details_placeholder = "?::jsonb" if os.getenv("DATABASE_URL", "").strip() else "?"
    with connect() as c:
        row = c.execute(
            f"""INSERT INTO development_logbook(
                recorded_at,event_type,actor,repository,branch,commit_sha,
                deployment_id,workflow_run_id,status,details
            ) VALUES(?,?,?,?,?,?,?,?,?,{details_placeholder}) RETURNING id""",
            (recorded_at, entry.event_type, entry.actor, entry.repository, entry.branch,
             entry.commit_sha, entry.deployment_id, entry.workflow_run_id,
             entry.status, details_json),
        ).fetchone()
        c.execute(
            "INSERT INTO audit(created_at,event,payload) VALUES(?,?,?)",
            (now, "development_logbook_appended",
             json.dumps({"event_type": entry.event_type, "status": entry.status, "commit_sha": entry.commit_sha})),
        )
    return {"id": row["id"], "recorded_at": now, "event_type": entry.event_type, "status": entry.status}

@app.get("/api/admin/development-logbook")
def read_development_log(limit: int = 100):
    limit = max(1, min(limit, 500))
    with connect() as c:
        rows = c.execute(
            "SELECT id,recorded_at,event_type,actor,repository,branch,commit_sha,deployment_id,workflow_run_id,status,details FROM development_logbook ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return {"items": [
        {"id": r["id"], "recorded_at": r["recorded_at"], "event_type": r["event_type"],
         "actor": r["actor"], "repository": r["repository"], "branch": r["branch"],
         "commit_sha": r["commit_sha"], "deployment_id": r["deployment_id"],
         "workflow_run_id": r["workflow_run_id"], "status": r["status"],
         "details": r["details"] if isinstance(r["details"], dict) else json.loads(r["details"])}
        for r in rows
    ]}
