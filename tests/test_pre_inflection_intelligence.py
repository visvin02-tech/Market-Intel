import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pre_inflection_intelligence import CompanyRequest, Evidence, score_company

def ev(category, group, status, primary=True, classification="FACT"):
    now = datetime.now(timezone.utc).isoformat()
    return Evidence(
        category=category,
        description=f"Verified {category.replace('_', ' ')} milestone with supporting disclosure.",
        source_name=f"Source {group}",
        source_url="https://www.nseindia.com/",
        source_group=group,
        published_at=now,
        observed_at=now,
        status=status,
        primary_source=primary,
        confidence=0.95,
        fact_or_inference=classification,
    )

def base_company(evidence):
    return CompanyRequest(
        symbol="TESTCO",
        company_name="Test Company",
        exchange="NSE",
        evidence=evidence,
        market={
            "stock_return_6m_pct": 5,
            "sector_return_6m_pct": 3,
            "stock_return_12m_pct": 10,
            "sector_return_12m_pct": 8,
            "drawdown_from_52w_high_pct": -12,
            "pe_ttm": 20,
            "sector_pe": 22,
        },
    )

def test_unverified_claim_fails_closed():
    result = score_company(base_company([
        ev("capex_execution", "exchange", "under_execution", classification="UNVERIFIED"),
        ev("financial_inflection", "issuer", "financially_confirmed"),
    ]))
    assert result["decision"] == "NO_RECOMMENDATION"
    assert result["rejected_evidence"]

def test_missing_financial_confirmation_stays_early_watch():
    result = score_company(base_company([
        ev("capex_execution", "exchange", "under_execution"),
        ev("product_pipeline", "regulator", "approved", primary=False),
    ]))
    assert result["decision"] == "EARLY_WATCH_ONLY"
    assert result["business_action_execution"] is True
    assert result["financial_confirmation"] is False

def test_missing_independent_sources_fails_closed():
    result = score_company(base_company([
        ev("capex_execution", "exchange", "under_execution"),
        ev("financial_inflection", "exchange", "financially_confirmed"),
    ]))
    assert result["decision"] == "NO_RECOMMENDATION"
    assert result["independent_source_groups"] == 1

def test_financial_and_business_gates_are_separately_reported():
    result = score_company(base_company([
        ev("capex_execution", "exchange", "under_execution"),
        ev("financial_inflection", "issuer", "financially_confirmed", primary=False),
    ]))
    assert result["financial_confirmation"] is True
    assert result["business_action_execution"] is True
    assert result["primary_source_present"] is True
    assert "next_actions" in result
