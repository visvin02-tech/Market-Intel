from ipo_financial_analysis import IPOFinancialRequest, analyse_financials
from pydantic import ValidationError
import pytest

def sample():
    return IPOFinancialRequest(
        issuer="Example Ltd",
        periods=[
            {"fiscal_year":2023,"revenue":100,"ebitda":12,"pat":5,"operating_cash_flow":4,"total_debt":20,"net_worth":40,"audited":True,"source_url":"https://www.nseindia.com/a.pdf","source_class":"RHP"},
            {"fiscal_year":2024,"revenue":120,"ebitda":16,"pat":7,"operating_cash_flow":6,"total_debt":18,"net_worth":45,"audited":True,"source_url":"https://www.bseindia.com/b.pdf","source_class":"ANNUAL_REPORT"},
            {"fiscal_year":2025,"revenue":144,"ebitda":22,"pat":9,"operating_cash_flow":5,"total_debt":15,"net_worth":50,"audited":True,"source_url":"https://www.nseindia.com/c.pdf","source_class":"RHP"},
        ],
        issue_price=100,post_issue_shares=10,cash_and_equivalents=3,
        peer_multiples=[18,20,22],peer_source_urls=["https://www.nseindia.com/peer1","https://www.bseindia.com/peer2"]
    )

def test_financial_metrics_are_deterministic_and_no_recommendation():
    result=analyse_financials(sample())
    assert result["metrics"]["post_issue_market_cap_cr"]==1000
    assert result["metrics"]["post_issue_pe"]==pytest.approx(111.11,rel=1e-3)
    assert result["metrics"]["peer_median_pe"]==20
    assert result["score"] is None
    assert result["recommendation"]=="NOT_ISSUED"
    assert any("cash flow" in x.lower() for x in result["risk_flags"])

def test_non_audited_period_rejected():
    data=sample().model_dump()
    data["periods"][0]["audited"]=False
    with pytest.raises(ValidationError):
        IPOFinancialRequest(**data)

def test_non_consecutive_years_rejected():
    data=sample().model_dump()
    data["periods"][2]["fiscal_year"]=2026
    with pytest.raises(ValidationError):
        IPOFinancialRequest(**data)

def test_missing_peer_source_rejected():
    data=sample().model_dump()
    data["peer_source_urls"]=[]
    with pytest.raises(ValidationError):
        IPOFinancialRequest(**data)
