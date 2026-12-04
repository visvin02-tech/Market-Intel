"""Probability-weighted action/scenario engine. Explicit assumptions; no fabricated probabilities."""
from __future__ import annotations
from datetime import datetime, timezone
from typing import Literal
from fastapi import APIRouter
from pydantic import BaseModel, Field, model_validator

router = APIRouter(prefix="/api/decision", tags=["Scenario Decision Intelligence"])

class OutcomeScenario(BaseModel):
    name: Literal["BEAR", "BASE", "BULL"]
    probability_pct: float = Field(ge=0, le=100)
    apply_return_pct: float = Field(ge=-100, le=1000, description="Total return if taking the immediate action over the selected horizon.")
    wait_return_pct: float = Field(ge=-100, le=1000, description="Total return if waiting for the specified alternative entry/trigger.")
    explanation: str = ""
    evidence_refs: list[str] = Field(default_factory=list)

class ScenarioRequest(BaseModel):
    instrument: str = Field(min_length=2, max_length=180)
    instrument_type: Literal["IPO", "STOCK", "ETF", "OTHER"] = "IPO"
    horizon: Literal["SHORT", "MID", "LONG"]
    horizon_months: int = Field(default=1, ge=1, le=120)
    capital_inr: float = Field(gt=0, le=100000000)
    allotment_probability_pct: float | None = Field(default=None, ge=0, le=100, description="For IPO applications: evidence-based probability of allotment. If omitted, the engine will not assume 100%.")
    max_loss_pct: float = Field(default=10, gt=0, le=100, description="User's maximum acceptable scenario loss.")
    max_loss_probability_pct: float = Field(default=35, ge=0, le=100)
    minimum_edge_pct: float = Field(default=2, ge=0, le=50, description="Minimum expected-return advantage needed to prefer Apply/Buy over Wait.")
    scenarios: list[OutcomeScenario] = Field(min_length=3, max_length=3)
    probability_basis: str = Field(min_length=8, description="Describe the historical/comparable or evidence-based method used to set scenario probabilities.")
    evidence_verified: bool = False
    evidence_as_of: str = ""
    source_references: list[str] = Field(default_factory=list)
    critical_gaps: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_scenarios(self):
        names = [s.name for s in self.scenarios]
        if set(names) != {"BEAR", "BASE", "BULL"}:
            raise ValueError("Provide exactly one BEAR, BASE and BULL scenario.")
        total = sum(s.probability_pct for s in self.scenarios)
        if abs(total - 100) > 0.25:
            raise ValueError(f"Scenario probabilities must total 100%; received {total:.2f}%.")
        if self.instrument_type == "IPO" and self.horizon == "SHORT" and self.allotment_probability_pct is None:
            raise ValueError("IPO short-term analysis requires an evidence-based allotment_probability_pct; do not assume allotment.")
        return self

def _weighted(scenarios, key):
    return sum(s.probability_pct * getattr(s, key) for s in scenarios) / 100

def _risk(scenarios, key):
    loss_probability = sum(s.probability_pct for s in scenarios if getattr(s, key) < 0)
    worst_loss = max((abs(getattr(s, key)) for s in scenarios if getattr(s, key) < 0), default=0.0)
    conditional_loss = (sum(s.probability_pct * abs(getattr(s, key)) for s in scenarios if getattr(s, key) < 0) / loss_probability) if loss_probability else 0.0
    return {"probability_of_loss_pct": round(loss_probability, 2), "worst_case_loss_pct": round(worst_loss, 2), "average_loss_if_loss_pct": round(conditional_loss, 2)}

def analyze(req: ScenarioRequest):
    scenarios = req.scenarios
    apply_ev = _weighted(scenarios, "apply_return_pct")
    wait_ev = _weighted(scenarios, "wait_return_pct")
    apply_risk = _risk(scenarios, "apply_return_pct")
    wait_risk = _risk(scenarios, "wait_return_pct")
    verified = bool(req.evidence_verified and req.evidence_as_of and len(req.source_references) >= 2 and not req.critical_gaps and all(s.evidence_refs for s in scenarios))
    allocation = (req.allotment_probability_pct / 100) if req.instrument_type == "IPO" and req.horizon == "SHORT" else 1.0
    expected_apply_profit = req.capital_inr * allocation * apply_ev / 100
    expected_wait_profit = req.capital_inr * wait_ev / 100
    expected_apply_profit_no_allotment_adjustment = req.capital_inr * apply_ev / 100
    if not verified:
        recommendation = "PROVISIONAL ANALYSIS — NO ACTION"
        reason = "Scenario arithmetic is available, but source/evidence verification gates are incomplete. MarketIntel must close the listed gaps before a recommendation."
    elif apply_ev <= 0 and wait_ev <= 0:
        recommendation = "AVOID / PRESERVE CAPITAL"
        reason = "Both immediate and wait scenarios have non-positive probability-weighted expected returns."
    elif wait_ev >= apply_ev + req.minimum_edge_pct:
        recommendation = "WAIT FOR TRIGGER / BETTER ENTRY"
        reason = f"Waiting has a {wait_ev-apply_ev:.2f} percentage-point expected-return advantage, exceeding the configured {req.minimum_edge_pct:.2f} point decision margin."
    elif apply_risk["probability_of_loss_pct"] > req.max_loss_probability_pct or apply_risk["worst_case_loss_pct"] > req.max_loss_pct:
        recommendation = "WAIT / REDUCE EXPOSURE"
        reason = "Immediate action breaches the user's probability-of-loss or worst-case-loss tolerance; wait for a trigger, price improvement or smaller exposure."
    elif apply_ev > 0:
        recommendation = ("APPLY — CONDITIONAL LISTING TRADE" if req.instrument_type == "IPO" and req.horizon == "SHORT" else "BUY / ENTER — CONDITIONAL")
        reason = "Evidence gate passes, expected return is positive, immediate action beats waiting by less than the configured edge, and scenario downside remains within stated risk limits."
    else:
        recommendation = "WAIT / NO TRADE"
        reason = "Immediate expected return is not attractive enough relative to the alternative."
    annualized_apply = None
    if req.horizon in {"MID", "LONG"} and req.horizon_months >= 12 and apply_ev > -100:
        annualized_apply = round(((1 + apply_ev / 100) ** (12 / req.horizon_months) - 1) * 100, 2)
    return {
        "engine": "MarketIntel Probability & Action Scenario Engine v1",
        "evaluated_at": datetime.now(timezone.utc).isoformat(),
        "instrument": req.instrument, "instrument_type": req.instrument_type, "horizon": req.horizon,
        "horizon_months": req.horizon_months, "capital_inr": req.capital_inr,
        "recommendation": recommendation, "decision_reason": reason,
        "expected_return_pct": {"apply_or_buy": round(apply_ev, 2), "wait_or_reenter": round(wait_ev, 2), "edge_apply_vs_wait": round(apply_ev-wait_ev, 2)},
        "expected_profit_inr": {"apply_or_buy": round(expected_apply_profit, 2), "wait_or_reenter": round(expected_wait_profit, 2),
                                "apply_profit_if_allotted": round(expected_apply_profit_no_allotment_adjustment, 2),
                                "allotment_probability_pct": req.allotment_probability_pct if allocation < 1 else None},
        "risk": {"apply_or_buy": apply_risk, "wait_or_reenter": wait_risk, "user_max_loss_pct": req.max_loss_pct,
                 "user_max_loss_probability_pct": req.max_loss_probability_pct},
        "annualized_expected_return_pct": annualized_apply,
        "scenario_outcomes": [s.model_dump() for s in sorted(scenarios, key=lambda x: {"BEAR":0,"BASE":1,"BULL":2}[x.name])],
        "evidence": {"verified_assertion": req.evidence_verified, "decision_gate_passed": verified,
                     "as_of": req.evidence_as_of or None, "source_references": req.source_references,
                     "probability_basis": req.probability_basis, "critical_gaps": req.critical_gaps,
                     "warning": "The engine calculates from supplied, evidence-attributed assumptions. It does not independently verify source URLs or predict guaranteed returns."},
        "policy": {"probabilities": "Must be evidence-derived and total 100%; never defaulted or invented.",
                   "gmp": "May inform a short-term scenario only as a non-official sentiment input; not treated as a guaranteed listing price.",
                   "orders_placed": False}
    }

@router.get("/health")
def scenario_health():
    return {"status":"ready", "engine":"probability-weighted apply/buy vs wait vs avoid", "probabilities":"explicit analyst inputs; no auto-fabricated priors", "orders_placed":False}

@router.post("/scenarios")
def scenario_decision(req: ScenarioRequest):
    return analyze(req)
