import json
from unittest.mock import patch
from ipo_feed import _extract_rows, _normalise, fetch_exchange_feed

def test_extract_nse_array_and_wrapped_response():
    assert len(_extract_rows([{"companyName":"Fixture IPO"}])) == 1
    assert len(_extract_rows({"data":[{"companyName":"Fixture IPO"}]})) == 1

def test_normalise_keeps_unknown_dates_unknown_and_gmp_absent():
    row=_normalise({"companyName":"Fixture Ltd","issueStartDate":"unknown","issuePriceRange":"₹100-₹120","lotSize":"15"},"NSE")
    assert row["name"] == "Fixture Ltd"
    assert row["open_date"] is None
    assert row["price_band_low"] == 100
    assert row["price_band_high"] == 120
    assert row["lot_size"] == 15
    assert "GMP" in row["fields_not_confirmed_by_feed"]

def test_no_exchange_records_means_degraded_not_fake_live():
    with patch("ipo_feed._nse_cookie", return_value=""), patch("ipo_feed._fetch", side_effect=RuntimeError("blocked")):
        result=fetch_exchange_feed(force=True)
    assert result["status"] == "DEGRADED_NO_SOURCE"
    assert result["record_count"] == 0
