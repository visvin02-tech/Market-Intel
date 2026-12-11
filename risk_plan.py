"""Evidence-gated technical entry and position-risk planner.

Calculates conditional pullback/breakout levels from supplied, timestamped market
inputs. It does not fetch prices, verify source independence, predict returns or
place orders. Missing/insufficient provenance blocks action status.
"""
from datetime import datetime, timezone
from fastapi import APIRouter
from pydantic import BaseModel, Field, model_validator

router = APIRouter(prefix="/api/risk-plan", tags=["Historical Risk & Entry Planner"])


def _dt(value: str):
    try:
        result = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return result.replace(tzinfo=timezone.utc) if result.tzinfo is None else result.astimezone(timezone.utc)
    except (TypeError, ValueError):
        return None


class RiskPlanRequest(BaseModel):
    symbol: str = Field(min_length=1, max_length=32)
    as_of: str
    observed_at: str
    price: float = Field(gt=0)
    sma50: float = Field(gt=0)
    sma200: float = Field(gt=0)
    high_52w: float = Field(gt=0)
    low_52w: float = Field(gt=0)
    atr14: float = Field(gt=0)
    average_volume_20d: float = Field(gt=0)
    current_volume: float = Field(ge=0)
    annualized_volatility_pct: float = Field(gt=0, le=250)
    portfolio_equity_inr: float = Field(gt=0)
    risk_per_trade_pct: float = Field(default=0.5, gt=0, le=2)
    max_position_pct: float = Field(default=10, gt=0, le=10)
    source_references: list[str] = Field(min_length=2, max_length=10)
    source_groups: list[str] = Field(min_length=2, max_length=10)
    primary_source_present: bool = False

    @model_validator(mode="after")
    def validate_ranges(self):
        if self.high_52w < self.low_52w:
            raise ValueError("52-week high must be >= 52-week low.")
        if len({x.strip().lower() for x in self.source_groups if x.strip()}) < 2:
            raise ValueError("At least two distinct source groups are required.")
        if any(not x.startswith("https://") for x in self.source_references):
            raise ValueError("Every source reference must be HTTPS.")
        return self


def _zone(center: float, atr: float):
    return {
        "low": round(max(0.01, center - 0.50 * atr), 2),
        "high": round(center + 0.25 * atr, 2),
        "reference": round(center, 2),
    }


def _size(entry: float, stop: float, equity: float, risk_pct: float, max_position_pct: float):
    per_share_risk = max(0.01, entry - stop)
    risk_budget = equity * risk_pct / 100
    risk_qty = int(risk_budget // per_share_risk)
    position_cap = equity * max_position_pct / 100
    cap_qty = int(position_cap // entry)
    qty = max(0, min(risk_qty, cap_qty))
    return {
        "risk_budget_inr": round(risk_budget, 2),
        "risk_per_share_inr": round(per_share_risk, 2),
        "quantity": qty,
        "position_value_inr": round(qty * entry, 2),
        "planned_stop_loss_inr": round(qty * per_share_risk, 2),
        "position_cap_inr": round(position_cap, 2),
    }


@router.get("/health")
def risk_plan_health():
    return {
        "status": "ready",
        "engine": "conditional pullback/breakout and position sizing",
        "live_market_data": False,
        "source_authenticity_independently_verified": False,
        "orders_placed": False,
    }


@router.post("/build")
def build_risk_plan(req: RiskPlanRequest):
    as_of = _dt(req.as_of)
    observed = _dt(req.observed_at)
    now = datetime.now(timezone.utc)
    if as_of is None or observed is None or as_of > now or observed > now or observed < as_of:
        return {"symbol": req.symbol.upper(), "status": "NO_ACTION", "reason": "Invalid, future or inconsistent market-data timestamps."}

    source_groups = sorted({x.strip().lower() for x in req.source_groups if x.strip()})
    provenance_pass = len(source_groups) >= 2 and req.primary_source_present and len(req.source_references) >= 2
    if not provenance_pass:
        return {"symbol": req.symbol.upper(), "status": "NO_ACTION", "reason": "Evidence provenance gate failed."}

    atr = req.atr14
    uptrend = req.sma50 > req.sma200
    pullback_zone = _zone(req.sma50, atr) if uptrend else None
    deep_value_zone = _zone(req.sma200, atr)
    breakout_trigger = round(req.high_52w + 0.25 * atr, 2)
    volume_confirmation = req.current_volume >= 1.5 * req.average_volume_20d
    breakout_confirmation = req.price > (req.high_52w + 0.25 * atr) and volume_confirmation
    stretched = req.price > req.sma50 + 0.50 * atr
    pullback_entry = round(req.sma50, 2)
    deep_entry = round(req.sma200, 2)

    pullback_stop = round(max(0.01, pullback_entry - 2.0 * atr), 2)
    deep_stop = round(max(0.01, deep_entry - 2.0 * atr), 2)
    breakout_stop = round(max(0.01, breakout_trigger - 2.0 * atr), 2)

    plan = {
        "symbol": req.symbol.upper(),
        "as_of": as_of.isoformat(),
        "market_inputs": {
            "price": req.price, "sma50": req.sma50, "sma200": req.sma200,
            "high_52w": req.high_52w, "low_52w": req.low_52w,
            "atr14": req.atr14, "annualized_volatility_pct": req.annualized_volatility_pct,
            "price_vs_sma50_pct": round((req.price / req.sma50 - 1) * 100, 2),
            "price_vs_sma200_pct": round((req.price / req.sma200 - 1) * 100, 2),
            "volume_ratio": round(req.current_volume / req.average_volume_20d, 2),
        },
        "trend": "UPTREND" if uptrend else "NO_CONFIRMED_UPTREND",
        "entry_setups": {
            "pullback_50dma": {
                "enabled": uptrend, "zone": pullback_zone,
                "reference_entry": pullback_entry, "invalidation_stop": pullback_stop,
                "confirmation": "Price trades into zone, then closes back above 50DMA; reject if close loses 200DMA.",
                "position_sizing": _size(pullback_entry, pullback_stop, req.portfolio_equity_inr, req.risk_per_trade_pct, req.max_position_pct) if uptrend else None,
            },
            "deep_pullback_200dma": {
                "enabled": True, "zone": deep_value_zone,
                "reference_entry": deep_entry, "invalidation_stop": deep_stop,
                "confirmation": "Price stabilises around 200DMA and closes back above it; reassess fundamentals before entry.",
                "position_sizing": _size(deep_entry, deep_stop, req.portfolio_equity_inr, req.risk_per_trade_pct, req.max_position_pct),
            },
            "52w_breakout": {
                "enabled": True, "trigger_above": breakout_trigger,
                "volume_confirmation_required": True, "volume_gate_passed": breakout_confirmation,
                "invalidation_stop": breakout_stop,
                "confirmation": "Daily close above trigger with volume >= 1.5x 20-day average, followed by a successful retest.",
                "position_sizing": _size(breakout_trigger, breakout_stop, req.portfolio_equity_inr, req.risk_per_trade_pct, req.max_position_pct),
            },
        },
        "risk_controls": {
            "risk_per_trade_pct": req.risk_per_trade_pct,
            "max_position_pct": req.max_position_pct,
            "annualized_volatility_pct": req.annualized_volatility_pct,
            "do_not_average_down": True,
            "no_add_if_stop_is_breached": True,
            "all_stops_are_close_based_and_must_be_checked_for_gaps": True,
        },
        "status": "WAIT_FOR_PULLBACK" if stretched else "WATCH_FOR_CONFIRMATION",
        "stretched_vs_50dma": stretched,
        "provenance": {
            "gate": "PASS",
            "source_groups_count": len(source_groups),
            "primary_source_present_asserted_by_caller": req.primary_source_present,
            "warning": "URLs and source-group independence are not independently authenticated by this endpoint.",
        },
        "limitations": [
            "Technical levels are conditional calculations from supplied indicators, not verified live quotes.",
            "ATR stops can be exceeded by overnight gaps; position size is not a guaranteed maximum loss.",
            "No historical strategy performance is implied; run a point-in-time, cost-inclusive backtest before treating a setup as validated.",
            "No orders are placed.",
        ],
    }
    return plan
