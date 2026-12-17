from datetime import datetime, timezone, timedelta
import pytest
from ipo_filing_ingestion import _metric_candidates, _validate_url

def test_metric_candidates_keep_page_citations():
    pages=[{"page":7,"text":"Revenue from operations\n1,234.50\nProfit after tax 120"}]
    found=_metric_candidates(pages)
    assert any(x["metric"]=="revenue" and x["page"]==7 for x in found)
    assert all(x["status"]=="CANDIDATE_REQUIRES_MANUAL_RECONCILIATION" for x in found)

def test_filing_url_rejects_non_https():
    with pytest.raises(ValueError):
        _validate_url("http://www.nseindia.com/rhp.pdf")

def test_filing_url_rejects_unapproved_host():
    with pytest.raises(ValueError):
        _validate_url("https://example.com/rhp.pdf")
