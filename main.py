"""MarketIntel evidence-gated intelligence API."""
import os, sqlite3, json, secrets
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
