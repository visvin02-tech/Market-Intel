"""Unofficial IPO grey-market sentiment; never treated as fundamental value.

Observations are supplied with source/time lineage. This module computes a
transparent consensus only; it does not scrape, authenticate, or certify GMP.
"""
from __future__ import annotations
from datetime import datetime, timezone
from statistics import median
from urllib.parse import urlparse
from pydantic import BaseModel, Field, model_validator

class GMPObservation(BaseModel):
    source_url: str = Field(min_length=12, max_length=2048)
    observed_at: str = Field(min_length=10, max_length=64)
    premium_inr: float
    issue_price: float = Field(gt=0)

    @model_validator(mode="after")
    def validate_observation(self):
        parsed = urlparse(self.source_url)
        if parsed.scheme != "https" or not parsed.hostname:
            raise ValueError("GMP source must be HTTPS with a hostname.")
        stamp = datetime.fromisoformat(self.observed_at.replace("Z", "+00:00"))
        if stamp.tzinfo is None or stamp > datetime.now(timezone.utc):
            raise ValueError("GMP observation must have a timezone-aware, non-future timestamp.")
        return self

def assess_gmp(observations: list[GMPObservation], now: datetime | None = None) -> dict:
    now = now or datetime.now(timezone.utc)
    if not observations:
        return {"status":"NOT_PROVIDED","usable":False,"source_count":0,
                "note":"GMP is unofficial sentiment; absence does not block pre-subscription fundamental underwriting."}
    # Keep the newest observation from each distinct host; mirrors do not count as independent sources.
    by_host = {}
    for item in observations:
        host = (urlparse(item.source_url).hostname or "").lower()
        stamp = datetime.fromisoformat(item.observed_at.replace("Z","+00:00"))
        if host not in by_host or stamp > by_host[host][0]:
            by_host[host] = (stamp, item)
    selected = sorted(by_host.values(), key=lambda x:x[0])
    ages = [(now - stamp).total_seconds()/3600 for stamp,_ in selected]
    prices = [item.issue_price for _,item in selected]
    premiums = [item.premium_inr for _,item in selected]
    # Different issue prices make raw premium comparison unsafe.
    price_cohort = max(prices) - min(prices) <= max(0.01, median(prices)*0.001)
    fresh = all(age <= 24 for age in ages)
    mid = median(premiums)
    dispersion_pct = (max(premiums)-min(premiums))/median(prices)*100 if len(premiums)>1 else None
    disagreement = dispersion_pct is not None and dispersion_pct > 10
    usable = len(selected)>=2 and fresh and price_cohort and not disagreement
    pct = mid/median(prices)*100
    if not fresh: status="STALE"
    elif not price_cohort: status="INCOMPARABLE_ISSUE_PRICE"
    elif disagreement: status="SOURCE_DISAGREEMENT"
    elif len(selected)<2: status="SINGLE_SOURCE_LOW_CONFIDENCE"
    elif mid < 0: status="NEGATIVE_CONSENSUS"
    else: status="POSITIVE_CONSENSUS"
    return {"status":status,"usable":usable,"source_count":len(selected),
            "median_premium_inr":round(mid,2),"median_premium_pct_of_issue_price":round(pct,2),
            "dispersion_pct_of_issue_price":round(dispersion_pct,2) if dispersion_pct is not None else None,
            "fresh_within_24h":fresh,"same_issue_price_cohort":price_cohort,
            "observed_age_hours_max":round(max(ages),2),
            "source_hosts":sorted(by_host),
            "policy":"Unofficial sentiment only. Positive GMP never upgrades the fundamental decision; negative or conflicting consensus may cap an APPLY verdict at speculative. No listing price or probability is inferred."}
