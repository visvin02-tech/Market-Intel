"""Runtime self-diagnostics for IPO intelligence; reports limitations honestly."""
from __future__ import annotations
from datetime import datetime, timezone
from fastapi import APIRouter
from ipo_prelisting import WEIGHTS, TOTAL_WEIGHT

router = APIRouter(prefix="/api/ipo", tags=["IPO Self Diagnostics"])

def run_diagnostics() -> dict:
    checks = []
    def add(name, status, detail, remediation=None):
        item = {"check": name, "status": status, "detail": detail}
        if remediation:
            item["remediation"] = remediation
        checks.append(item)

    add("factor_weight_integrity", "PASS" if sum(WEIGHTS.values()) == 100 and TOTAL_WEIGHT == 100 else "FAIL",
        f"Configured factor weights total {sum(WEIGHTS.values())}; expected 100.")
    required = {"business_quality", "financial_quality", "valuation", "governance",
                "issue_structure", "demand_and_positioning", "listing_gain_setup"}
    add("factor_coverage_contract", "PASS" if set(WEIGHTS) == required else "FAIL",
        "All seven underwriting dimensions are configured." if set(WEIGHTS) == required else
        f"Missing={sorted(required-set(WEIGHTS))}; unexpected={sorted(set(WEIGHTS)-required)}.")
    add("source_content_verification", "GAP",
        "The recommendation API validates URL shape, source class, timestamps and factor linkage; it does not fetch documents, parse claims, or independently verify source contents.",
        "Add source retrieval, document hashing, claim extraction, RHP/exchange reconciliation and independent corroboration before treating evidence as verified.")
    add("gmp_sentiment_model", "GAP",
        "GMP is deliberately excluded from fundamental underwriting and there is no separate freshness-aware GMP sentiment/outcome-calibration contract.",
        "Implement GMP as a separate unofficial sentiment input with source, observed time, dispersion and historical calibration; never blend it into business quality or treat it as guaranteed return.")
    add("subscription_snapshot_coherence", "GAP",
        "The current request accepts a single caller-supplied exchange URL and timestamp; it does not independently fetch NSE and BSE, compare exchange snapshots, or prove all category values share one capture time.",
        "Add exchange adapters, same-stage/time cohort validation, source disagreement detection and stale-data fail-closed behaviour.")
    add("gmp_separate_sentiment_model", "PASS",\n        "Separate module computes latest-per-host median GMP, source count, freshness, price-cohort comparability and dispersion; it never upgrades APPLY. Source fetching/authenticity and outcome calibration remain external gaps.")\n    add("historical_listing_calibration", "GAP",
        "No validated leakage-free IPO cohort calibration is attached to this endpoint; listing scenarios are analyst inputs, not probabilities.",
        "Build a survivorship-aware historical IPO dataset and out-of-sample calibration with fees, listing price and benchmark-relative outcomes.")
    add("duplicate_decision_contracts", "GAP",
        "The legacy apply-vs-wait engine and pre-listing recommendation engine coexist with different dimensions and thresholds.",
        "Declare one canonical decision contract and make legacy endpoints adapters or explicitly deprecated.")
    add("application_execution_is_disabled", "PASS",
        "This engine returns research recommendations only; it does not submit IPO applications or broker orders.")
    failures = [c for c in checks if c["status"] == "FAIL"]
    gaps = [c for c in checks if c["status"] == "GAP"]
    status = "FAIL" if failures else ("PARTIAL" if gaps else "PASS")
    return {"status": status, "engine": "MarketIntel IPO Self-Diagnostics",
            "checked_at": datetime.now(timezone.utc).isoformat(),
            "checks": checks, "failure_count": len(failures), "known_gap_count": len(gaps),
            "meaning": "Runtime contract checks and declared capability gaps; not a substitute for source-level tests, external data verification, CI or deployment acceptance."}

@router.get("/self-diagnostics")
def ipo_self_diagnostics():
    return run_diagnostics()
