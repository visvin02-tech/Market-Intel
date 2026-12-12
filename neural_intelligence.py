"""MarketIntel V18 Neural Intelligence layer.

Deterministic, auditable orchestration primitives. This module does not fetch
market data, authenticate source truth, forecast probabilities, or place orders.
All externally supplied facts remain provisional until independently verified.
"""
from __future__ import annotations

import json
import os
import re
import uuid
from datetime import datetime, timezone
from typing import Any, Literal
from urllib.parse import urlparse

from fastapi import APIRouter, Body, HTTPException, Query
from pydantic import BaseModel, Field, field_validator

router = APIRouter(prefix="/api/neural", tags=["v18-neural-intelligence"])
SPECIALISTS = [
    "MACRO", "FUNDAMENTAL", "TECHNICAL", "SECTOR", "NEWS",
    "RISK", "SCENARIO", "DECISION", "ETF", "BROKER", "INSTRUMENT",
]


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _db():
    # Resolve the existing application's DB adapter at request/startup time;
    # this avoids creating a parallel database or bypassing V13 migrations.
    from main import connect
    return connect()


def initialize_neural_schema() -> None:
    c = _db()
    try:
        c.execute("""CREATE TABLE IF NOT EXISTS neural_events (
            id TEXT PRIMARY KEY, event_type TEXT NOT NULL, subject TEXT NOT NULL,
            occurred_at TEXT NOT NULL, recorded_at TEXT NOT NULL,
            payload TEXT NOT NULL, evidence TEXT NOT NULL, verification TEXT NOT NULL
        )""")
        c.execute("""CREATE TABLE IF NOT EXISTS neural_edges (
            id TEXT PRIMARY KEY, source TEXT NOT NULL, target TEXT NOT NULL,
            relation TEXT NOT NULL, impact_weight REAL NOT NULL,
            evidence TEXT NOT NULL, verification TEXT NOT NULL, recorded_at TEXT NOT NULL
        )""")
        c.execute("""CREATE TABLE IF NOT EXISTS neural_runs (
            id TEXT PRIMARY KEY, run_type TEXT NOT NULL, subject TEXT NOT NULL,
            status TEXT NOT NULL, result TEXT NOT NULL, created_at TEXT NOT NULL
        )""")
        c.execute("""CREATE TABLE IF NOT EXISTS neural_memory (
            id TEXT PRIMARY KEY, domain TEXT NOT NULL, subject TEXT NOT NULL,
            lesson TEXT NOT NULL, evidence TEXT NOT NULL, validation TEXT NOT NULL,
            outcome TEXT NOT NULL, created_at TEXT NOT NULL
        )""")
        c.commit()
    finally:
        c.close()


def _https_list(values: list[str]) -> list[str]:
    clean = []
    for value in values:
        parsed = urlparse(value)
        if parsed.scheme != "https" or not parsed.netloc:
            raise ValueError("Evidence references must be absolute HTTPS URLs.")
        clean.append(value)
    return clean


class EventIn(BaseModel):
    event_type: str = Field(min_length=2, max_length=80)
    subject: str = Field(min_length=1, max_length=160)
    occurred_at: str = Field(min_length=10, max_length=40)
    payload: dict[str, Any] = Field(default_factory=dict)
    evidence: list[str] = Field(default_factory=list)
    verification: Literal["UNVERIFIED", "PRIMARY_SOURCE_REVIEWED", "INDEPENDENTLY_CORROBORATED"] = "UNVERIFIED"

    @field_validator("evidence")
    @classmethod
    def validate_evidence(cls, value):
        return _https_list(value)


class EdgeIn(BaseModel):
    source: str = Field(min_length=1, max_length=160)
    target: str = Field(min_length=1, max_length=160)
    relation: str = Field(min_length=2, max_length=100)
    impact_weight: float = Field(ge=-1.0, le=1.0)
    evidence: list[str] = Field(default_factory=list)
    verification: Literal["UNVERIFIED", "PRIMARY_SOURCE_REVIEWED", "INDEPENDENTLY_CORROBORATED"] = "UNVERIFIED"

    @field_validator("evidence")
    @classmethod
    def validate_evidence(cls, value):
        return _https_list(value)


class PropagationIn(BaseModel):
    origin: str = Field(min_length=1, max_length=160)
    shock_pct: float = Field(ge=-100, le=100)
    horizon: Literal["SHORT", "MID", "LONG"]
    max_hops: int = Field(default=2, ge=1, le=5)


class ResearchQualityIn(BaseModel):
    subject: str = Field(min_length=1, max_length=160)
    horizon: Literal["SHORT", "MID", "LONG"]
    primary_sources: list[str] = Field(default_factory=list)
    independent_origins: list[str] = Field(default_factory=list)
    contrary_evidence: list[str] = Field(default_factory=list)
    critical_gaps: list[str] = Field(default_factory=list)
    analyst_verified: bool = False
    as_of: str | None = None

    @field_validator("primary_sources", "contrary_evidence")
    @classmethod
    def validate_urls(cls, value):
        return _https_list(value)


class InstrumentIn(BaseModel):
    symbol: str = Field(min_length=1, max_length=40)
    name: str = Field(min_length=1, max_length=160)
    instrument_type: Literal["EQUITY", "ETF", "INDEX", "DEBT", "REIT", "INVIT", "DERIVATIVE", "OTHER"]
    exchange: str = Field(default="NSE", max_length=20)
    evidence: list[str] = Field(default_factory=list)

    @field_validator("evidence")
    @classmethod
    def validate_evidence(cls, value):
        return _https_list(value)


class ETFIn(BaseModel):
    symbol: str = Field(min_length=1, max_length=40)
    benchmark: str
    expense_ratio_pct: float | None = Field(default=None, ge=0, le=10)
    tracking_difference_pct: float | None = Field(default=None, ge=-20, le=20)
    aum_inr_cr: float | None = Field(default=None, ge=0)
    avg_daily_turnover_inr: float | None = Field(default=None, ge=0)
    bid_ask_spread_pct: float | None = Field(default=None, ge=0, le=20)
    evidence: list[str] = Field(default_factory=list)

    @field_validator("evidence")
    @classmethod
    def validate_evidence(cls, value):
        return _https_list(value)


class BrokerIn(BaseModel):
    broker: str
    brokerage_pct: float | None = Field(default=None, ge=0)
    platform_fee_inr: float | None = Field(default=None, ge=0)
    dp_charge_inr: float | None = Field(default=None, ge=0)
    outage_history: str | None = None
    support_quality: str | None = None
    evidence: list[str] = Field(default_factory=list)

    @field_validator("evidence")
    @classmethod
    def validate_evidence(cls, value):
        return _https_list(value)


def _save_run(run_type: str, subject: str, status: str, result: dict) -> str:
    run_id = str(uuid.uuid4())
    c = _db()
    try:
        c.execute(
            "INSERT INTO neural_runs(id,run_type,subject,status,result,created_at) VALUES(?,?,?,?,?,?)",
            (run_id, run_type, subject, status, json.dumps(result, ensure_ascii=False), _now()),
        )
        c.commit()
    finally:
        c.close()
    return run_id


@router.get("/health")
def neural_health():
    initialize_neural_schema()
    return {
        "version": "18.0.0",
        "layer": "NEURAL_LINK",
        "status": "AVAILABLE",
        "specialists": SPECIALISTS,
        "capabilities": ["event_ledger", "relationship_graph", "scenario_propagation",
                         "research_quality_gate", "neural_memory", "instrument_classification",
                         "etf_diagnostics", "broker_comparison", "historical_only_predictive_decisions"],
        "limitations": ["no_live_feed_claim", "no_source_authentication", "no_probability_claim",
                        "no_broker_execution", "historical_bars_require_independent_provenance"],
    }


@router.post("/events")
def add_event(req: EventIn):
    initialize_neural_schema()
    event_id = str(uuid.uuid4())
    c = _db()
    try:
        c.execute(
            "INSERT INTO neural_events(id,event_type,subject,occurred_at,recorded_at,payload,evidence,verification) VALUES(?,?,?,?,?,?,?,?)",
            (event_id, req.event_type, req.subject, req.occurred_at, _now(),
             json.dumps(req.payload, ensure_ascii=False), json.dumps(req.evidence), req.verification),
        )
        c.commit()
    finally:
        c.close()
    return {"event_id": event_id, "status": "RECORDED_UNDER_DECLARED_VERIFICATION", "verification": req.verification}


@router.get("/events")
def list_events(limit: int = 50):
    limit = max(1, min(limit, 200))
    initialize_neural_schema()
    c = _db()
    try:
        rows = c.execute("SELECT * FROM neural_events ORDER BY recorded_at DESC LIMIT ?", (limit,)).fetchall()
        return {"items": [{k: r[k] for k in ["id","event_type","subject","occurred_at","recorded_at","verification"]} |
                          {"payload": json.loads(r["payload"]), "evidence": json.loads(r["evidence"])} for r in rows]}
    finally:
        c.close()


@router.post("/edges")
def add_edge(req: EdgeIn):
    initialize_neural_schema()
    edge_id = str(uuid.uuid4())
    c = _db()
    try:
        c.execute(
            "INSERT INTO neural_edges(id,source,target,relation,impact_weight,evidence,verification,recorded_at) VALUES(?,?,?,?,?,?,?,?)",
            (edge_id, req.source, req.target, req.relation, req.impact_weight,
             json.dumps(req.evidence), req.verification, _now()),
        )
        c.commit()
    finally:
        c.close()
    return {"edge_id": edge_id, "status": "RECORDED", "verification": req.verification}


@router.get("/graph")
def get_graph(limit: int = 250):
    limit = max(1, min(limit, 1000))
    initialize_neural_schema()
    c = _db()
    try:
        edges = c.execute("SELECT * FROM neural_edges ORDER BY recorded_at DESC LIMIT ?", (limit,)).fetchall()
        nodes = sorted({v for e in edges for v in (e["source"], e["target"])})
        return {"nodes": nodes, "edges": [
            {"id": e["id"], "source": e["source"], "target": e["target"],
             "relation": e["relation"], "impact_weight": e["impact_weight"],
             "verification": e["verification"], "evidence": json.loads(e["evidence"])} for e in edges
        ]}
    finally:
        c.close()


@router.post("/scenarios/propagate")
def propagate_scenario(req: PropagationIn):
    initialize_neural_schema()
    c = _db()
    try:
        rows = c.execute("SELECT * FROM neural_edges").fetchall()
        adjacency: dict[str, list] = {}
        for row in rows:
            adjacency.setdefault(row["source"], []).append(row)
        frontier = [(req.origin, req.shock_pct, 0)]
        visited = {req.origin}
        impacts = []
        while frontier:
            node, shock, depth = frontier.pop(0)
            if depth >= req.max_hops:
                continue
            for edge in adjacency.get(node, []):
                target = edge["target"]
                if target in visited:
                    continue
                propagated = shock * float(edge["impact_weight"])
                visited.add(target)
                item = {"entity": target, "from": node, "relation": edge["relation"],
                        "illustrative_impact_pct": round(propagated, 4), "hop": depth + 1,
                        "verification": edge["verification"], "evidence": json.loads(edge["evidence"])}
                impacts.append(item)
                frontier.append((target, propagated, depth + 1))
        verified = all(x["verification"] == "INDEPENDENTLY_CORROBORATED" and x["evidence"] for x in impacts)
        result = {"origin": req.origin, "shock_pct": req.shock_pct, "horizon": req.horizon,
                  "impacts": impacts, "status": "RESEARCH_ONLY" if verified else "PROVISIONAL_UNVERIFIED",
                  "probabilities": None, "note": "Illustrative graph propagation, not a price forecast; missing edges are unknown, not zero."}
        run_id = _save_run("SCENARIO_PROPAGATION", req.origin, result["status"], result)
        return {"run_id": run_id, **result}
    finally:
        c.close()


@router.post("/research/quality")
def research_quality(req: ResearchQualityIn):
    independent = len({x.strip().lower() for x in req.independent_origins if x.strip()})
    primary_count = len(req.primary_sources)
    coverage = min(100, round((min(primary_count, 2) * 25) + (min(independent, 2) * 20)
                               + (15 if req.contrary_evidence else 0) + (20 if req.as_of else 0)))
    blockers = list(req.critical_gaps)
    if primary_count == 0:
        blockers.append("PRIMARY_SOURCE_MISSING")
    if independent < 2:
        blockers.append("TWO_INDEPENDENT_ORIGINS_NOT_ESTABLISHED")
    if not req.contrary_evidence:
        blockers.append("CONTRARY_EVIDENCE_REVIEW_MISSING")
    if not req.as_of:
        blockers.append("AS_OF_DATE_MISSING")
    # analyst_verified is an assertion, not an authentication mechanism.
    passed = req.analyst_verified and not blockers
    result = {"subject": req.subject, "horizon": req.horizon, "coverage_score": coverage,
              "independent_origin_count": independent, "primary_source_count": primary_count,
              "status": "READY_FOR_HUMAN_REVIEW" if passed else "PROVISIONAL_NO_ACTION",
              "action": "REVIEW_REQUIRED" if passed else "NO_TRADE",
              "blockers": blockers, "sources": req.primary_sources + req.contrary_evidence,
              "policy": "This checks submitted evidence coverage only; it does not fetch URLs or prove authenticity, independence, or truth."}
    run_id = _save_run("RESEARCH_QUALITY", req.subject, result["status"], result)
    return {"run_id": run_id, **result}


@router.post("/instruments/classify")
def classify_instrument(req: InstrumentIn):
    result = {"symbol": req.symbol.upper(), "name": req.name, "instrument_type": req.instrument_type,
              "exchange": req.exchange.upper(), "evidence": req.evidence,
              "status": "UNVERIFIED" if not req.evidence else "EVIDENCE_REFERENCED",
              "note": "Classification is based on supplied inputs; verify against exchange instrument master."}
    run_id = _save_run("INSTRUMENT_CLASSIFICATION", req.symbol, result["status"], result)
    return {"run_id": run_id, **result}


@router.post("/etf/diagnostic")
def etf_diagnostic(req: ETFIn):
    missing = [k for k, v in {"expense_ratio_pct": req.expense_ratio_pct,
                              "tracking_difference_pct": req.tracking_difference_pct,
                              "aum_inr_cr": req.aum_inr_cr,
                              "avg_daily_turnover_inr": req.avg_daily_turnover_inr,
                              "bid_ask_spread_pct": req.bid_ask_spread_pct}.items() if v is None]
    result = {"symbol": req.symbol.upper(), "benchmark": req.benchmark,
              "inputs": req.model_dump(), "missing_metrics": missing,
              "status": "PROVISIONAL_NO_RANKING" if missing or not req.evidence else "READY_FOR_COMPARATIVE_REVIEW",
              "note": "Compare ETFs tracking the same benchmark; use dated factsheets and exchange liquidity data. No ETF is recommended from incomplete inputs."}
    run_id = _save_run("ETF_DIAGNOSTIC", req.symbol, result["status"], result)
    return {"run_id": run_id, **result}


@router.post("/brokers/compare")
def compare_brokers(brokers: list[BrokerIn] = Body(...)):
    if len(brokers) < 2 or len(brokers) > 20:
        raise HTTPException(status_code=422, detail="Provide between 2 and 20 brokers for comparison.")
    rows = []
    for b in brokers:
        missing = [k for k, v in b.model_dump().items() if k not in {"broker","evidence"} and v is None]
        rows.append({"broker": b.broker, "inputs": b.model_dump(), "missing_metrics": missing,
                     "status": "PROVISIONAL" if missing or not b.evidence else "READY_FOR_REVIEW"})
    result = {"comparisons": rows, "ranking": None,
              "note": "No ranking is produced without comparable, dated tariff schedules, service evidence and outage/support records."}
    run_id = _save_run("BROKER_COMPARISON", "BROKER_SET", "PROVISIONAL", result)
    return {"run_id": run_id, **result}


@router.post("/memory")
def add_memory(domain: str, subject: str, lesson: str, evidence: list[str] = [], validation: str = "UNVALIDATED", outcome: str = "PENDING"):
    if len(lesson.strip()) < 12:
        raise HTTPException(status_code=422, detail="Lesson must contain at least 12 characters.")
    evidence = _https_list(evidence)
    memory_id = str(uuid.uuid4())
    c = _db()
    try:
        c.execute("INSERT INTO neural_memory(id,domain,subject,lesson,evidence,validation,outcome,created_at) VALUES(?,?,?,?,?,?,?,?)",
                  (memory_id, domain.upper(), subject, lesson, json.dumps(evidence), validation, outcome, _now()))
        c.commit()
    finally:
        c.close()
    return {"memory_id": memory_id, "status": "STORED", "validation": validation, "note": "Memory does not auto-modify decision rules or model weights."}


@router.get("/memory")
def list_memory(domain: str | None = None, limit: int = 50):
    limit = max(1, min(limit, 200))
    initialize_neural_schema()
    c = _db()
    try:
        if domain:
            rows = c.execute("SELECT * FROM neural_memory WHERE domain=? ORDER BY created_at DESC LIMIT ?", (domain.upper(), limit)).fetchall()
        else:
            rows = c.execute("SELECT * FROM neural_memory ORDER BY created_at DESC LIMIT ?", (limit,)).fetchall()
        return {"items": [{"id": r["id"], "domain": r["domain"], "subject": r["subject"], "lesson": r["lesson"],
                           "evidence": json.loads(r["evidence"]), "validation": r["validation"],
                           "outcome": r["outcome"], "created_at": r["created_at"]} for r in rows]}
    finally:
        c.close()


@router.get("/runs")
def list_runs(limit: int = 50):
    limit = max(1, min(limit, 200))
    initialize_neural_schema()
    c = _db()
    try:
        rows = c.execute("SELECT * FROM neural_runs ORDER BY created_at DESC LIMIT ?", (limit,)).fetchall()
        return {"items": [{"id": r["id"], "run_type": r["run_type"], "subject": r["subject"],
                           "status": r["status"], "result": json.loads(r["result"]), "created_at": r["created_at"]}
                          for r in rows]}
    finally:
        c.close()
