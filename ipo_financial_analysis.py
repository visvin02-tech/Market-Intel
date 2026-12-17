"""Deterministic IPO financial analysis from explicitly supplied audited statements.

This module calculates ratios and flags; it does not scrape filings, certify audits,
rank issuers, or issue APPLY decisions. Inputs must be reconciled by upstream review.
"""
from __future__ import annotations
from datetime import datetime, timezone
from typing import Literal
from fastapi import APIRouter
from pydantic import BaseModel, Field, model_validator

router = APIRouter(prefix="/api/ipo/financials", tags=["IPO financial analysis"])

class FinancialYear(BaseModel):
    fiscal_year: int = Field(ge=2000, le=2100)
    revenue: float = Field(ge=0)
    ebitda: float
    pat: float
    operating_cash_flow: float
    total_debt: float = Field(ge=0)
    net_worth: float
    audited: bool
    source_url: str
    source_class: Literal["RHP", "ANNUAL_REPORT", "EXCHANGE_FILING", "OTHER_OFFICIAL"]

    @model_validator(mode="after")
    def valid_source(self):
        if not self.source_url.startswith("https://"):
            raise ValueError("Financial source must be HTTPS.")
        if not self.audited:
            raise ValueError("Only audited financial periods can enter this analysis.")
        return self

class IPOFinancialRequest(BaseModel):
    issuer: str = Field(min_length=2, max_length=180)
    periods: list[FinancialYear] = Field(min_length=3, max_length=3)
    issue_price: float = Field(gt=0)
    post_issue_shares: float = Field(gt=0, description="Fully diluted post-issue shares in crore.")
    cash_and_equivalents: float = Field(ge=0, default=0)
    peer_multiples: list[float] = Field(default_factory=list, description="Verified peer P/E multiples only.")
    peer_source_urls: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_periods(self):
        years = sorted(p.fiscal_year for p in self.periods)
        if len(set(years)) != 3 or years[-1] - years[0] != 2:
            raise ValueError("Exactly three consecutive audited fiscal years are required.")
        if self.peer_multiples and (len(self.peer_multiples) < 2 or len(self.peer_source_urls) < 2):
            raise ValueError("Peer comparison requires at least two multiples and two source URLs.")
        if any(not u.startswith("https://") for u in self.peer_source_urls):
            raise ValueError("Peer source URLs must be HTTPS.")
        return self

def _cagr(first: float, last: float) -> float | None:
    if first <= 0 or last < 0:
        return None
    return round(((last / first) ** 0.5 - 1) * 100, 2)

def analyse_financials(req: IPOFinancialRequest) -> dict:
    p = sorted(req.periods, key=lambda x: x.fiscal_year)
    latest = p[-1]
    revenue_cagr = _cagr(p[0].revenue, latest.revenue)
    pat_cagr = _cagr(p[0].pat, latest.pat)
    ebitda_margins = [round(x.ebitda / x.revenue * 100, 2) if x.revenue else None for x in p]
    pat_margins = [round(x.pat / x.revenue * 100, 2) if x.revenue else None for x in p]
    cash_conversion = round(latest.operating_cash_flow / latest.pat, 2) if latest.pat > 0 else None
    debt_equity = round(latest.total_debt / latest.net_worth, 2) if latest.net_worth > 0 else None
    market_cap_cr = req.issue_price * req.post_issue_shares
    net_debt_cr = latest.total_debt - req.cash_and_equivalents
    ev_cr = market_cap_cr + net_debt_cr
    pe = round(market_cap_cr / latest.pat, 2) if latest.pat > 0 else None
    ev_ebitda = round(ev_cr / latest.ebitda, 2) if latest.ebitda > 0 else None
    peer_median = None
    premium_to_peers_pct = None
    if req.peer_multiples:
        peer_median = sorted(req.peer_multiples)[len(req.peer_multiples)//2] if len(req.peer_multiples)%2 else sum(sorted(req.peer_multiples)[len(req.peer_multiples)//2-1:len(req.peer_multiples)//2+1])/2
        if pe is not None and peer_median > 0:
            premium_to_peers_pct = round((pe / peer_median - 1) * 100, 2)
    flags=[]
    if revenue_cagr is None: flags.append("Revenue CAGR unavailable: starting revenue is zero.")
    elif revenue_cagr < 0: flags.append("Revenue declined over the three-year period.")
    if latest.pat <= 0: flags.append("Latest audited PAT is non-positive; P/E is not meaningful.")
    if latest.ebitda <= 0: flags.append("Latest audited EBITDA is non-positive; EV/EBITDA is not meaningful.")
    if cash_conversion is not None and cash_conversion < 0.7: flags.append("Operating cash flow is below 70% of PAT; investigate earnings quality and working capital.")
    if debt_equity is None: flags.append("Debt/equity unavailable because net worth is non-positive.")
    elif debt_equity > 1.5: flags.append("Debt/equity exceeds 1.5x; assess leverage and refinancing risk.")
    if len(set(x.source_url for x in p)) < 2: flags.append("Audited statements cite fewer than two distinct source URLs; independence review required.")
    return {
        "engine":"MarketIntel IPO Audited Financial Calculator V1",
        "issuer":req.issuer,
        "as_of":datetime.now(timezone.utc).isoformat(),
        "periods":[x.fiscal_year for x in p],
        "source_lineage":[{"year":x.fiscal_year,"source_url":x.source_url,"source_class":x.source_class,"audited":x.audited} for x in p],
        "metrics":{
            "revenue_cagr_pct":revenue_cagr,"pat_cagr_pct":pat_cagr,
            "ebitda_margin_pct_by_year":dict(zip([x.fiscal_year for x in p],ebitda_margins)),
            "pat_margin_pct_by_year":dict(zip([x.fiscal_year for x in p],pat_margins)),
            "latest_cfo_to_pat":cash_conversion,"latest_debt_to_equity":debt_equity,
            "post_issue_market_cap_cr":round(market_cap_cr,2),"enterprise_value_cr":round(ev_cr,2),
            "post_issue_pe":pe,"ev_to_ebitda":ev_ebitda,
            "peer_median_pe":round(peer_median,2) if peer_median is not None else None,
            "premium_to_peer_median_pct":premium_to_peers_pct,
        },
        "risk_flags":flags,
        "verification":{
            "audited_periods":len(p),"consecutive_periods":True,
            "peer_comparison":"AVAILABLE" if peer_median is not None else "NOT_PROVIDED",
            "claim_verification":"NOT_PERFORMED_BY_CALCULATOR",
            "independent_audit_review":"REQUIRED",
        },
        "score":None,
        "recommendation":"NOT_ISSUED",
        "decision_boundary":"Calculated ratios are inputs to underwriting; thresholds and scores require historical calibration and source review."
    }

@router.post("/analyse")
def analyse_ipo_financials(req: IPOFinancialRequest):
    return analyse_financials(req)

@router.get("/health")
def financial_analysis_health():
    return {"status":"ready","calculation":"deterministic ratios from supplied audited inputs","filing_extraction":"NOT_IMPLEMENTED","recommendation":"NOT_ISSUED"}
