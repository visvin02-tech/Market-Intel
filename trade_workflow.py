"""Fail-closed trade workflow preflight; no broker/order execution."""
import os
from typing import Literal
from fastapi import APIRouter
from pydantic import BaseModel, Field
from market_data_sources import configured_prices
from readiness import database_probe

router = APIRouter(prefix="/api/trade", tags=["trade-workflow"])

class TradePreflight(BaseModel):
    symbol: str = Field(min_length=1, max_length=32)
    horizon: Literal["SHORT", "MID", "LONG"]
    capital_inr: float = Field(gt=0)
    max_risk_pct: float = Field(gt=0, le=2, description="Risk budget; hard capped at 2% per idea.")
    planned_entry: float | None = Field(default=None, gt=0)
    invalidation_price: float | None = Field(default=None, gt=0)

@router.post("/preflight")
def trade_preflight(req: TradePreflight):
    price_data = configured_prices()
    symbols = {str(p.get("symbol", "")).upper(): p for p in price_data.get("prices", [])}
    price = symbols.get(req.symbol.upper())
    db = database_probe()
    gates = {
        "fresh_market_price": bool(price_data.get("fresh") and price),
        "persistent_database": bool(db.get("configured") and db.get("reachable")),
        "research_engine": bool(os.getenv("MARKETINTEL_RESEARCH_API_URL") and os.getenv("MARKETINTEL_RESEARCH_API_TOKEN")),
        "risk_inputs": bool(req.planned_entry and req.invalidation_price and req.invalidation_price < req.planned_entry),
        "risk_policy": req.max_risk_pct <= 2,
        "broker_execution": False
    }
    missing = [name for name, passed in gates.items() if not passed]
    if missing:
        verdict = "NO TRADE"
        stage = "BLOCKED"
    else:
        # The current release has no autonomous research or broker execution adapter.
        verdict = "NO TRADE — RESEARCH/EXECUTION NOT IMPLEMENTED"
        stage = "PREFLIGHT_ONLY"
        missing.extend(["independent fundamental/valuation/governance/peer analysis", "human approval and broker adapter"])
    return {"symbol": req.symbol.upper(), "horizon": req.horizon, "capital_inr": req.capital_inr,
            "risk_budget_inr": round(req.capital_inr * req.max_risk_pct / 100, 2),
            "verified_live_price": price if price and price_data.get("fresh") else None,
            "gates": gates, "missing_gates": missing, "stage": stage, "verdict": verdict,
            "orders_placed": False, "message": "Preflight only. No trade recommendation or order is generated; all failed gates remain NO TRADE."}
