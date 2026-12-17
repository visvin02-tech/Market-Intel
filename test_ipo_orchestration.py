"""Regression tests for IPO orchestration and market sensing."""
from datetime import datetime, timezone, timedelta

from ipo_orchestration import MarketSnapshot, _candidate, _market_regime


def _snapshot(**overrides):
    payload = {
        "observed_at": datetime.now(timezone.utc).isoformat(),
        "source_url": "https://www.nseindia.com/",
        "source_class": "EXCHANGE",
        "nifty_20d_pct": -4.2,
        "india_vix": 22.0,
        "advance_decline_ratio": 0.6,
        "recent_ipo_positive_listing_share_pct": 40,
        "recent_ipo_listing_median_pct": -1.5,
        "gmp_pct": 75.0,
    }
    payload.update(overrides)
    return MarketSnapshot(**payload)


def test_market_sensing_detects_risk_off_and_excludes_gmp():
    result = _market_regime(_snapshot())
    assert result["regime"] == "RISK_OFF"
    assert result["usable_independent_dimensions"] == 5
    assert result["gmp_treatment"] == "EXCLUDED_FROM_REGIME_AND_DEMAND_SCORING"


def test_market_sensing_fails_closed_with_insufficient_inputs():
    result = _market_regime(_snapshot(nifty_20d_pct=None, india_vix=None,
                                      advance_decline_ratio=None,
                                      recent_ipo_positive_listing_share_pct=None,
                                      recent_ipo_listing_median_pct=None))
    assert result["regime"] == "UNRATED_INSUFFICIENT_MARKET_INPUTS"


def test_candidate_discovery_never_fabricates_underwriting_score():
    dossier = _candidate({
        "name": "Example Issuer",
        "open_date": "2026-12-17",
        "close_date": "2026-12-21",
        "price_band_low": 100,
        "price_band_high": 110,
        "lot_size": 100,
        "official_source_url": "https://www.nseindia.com/api/ipo-current-issues",
        "retrieved_at": datetime.now(timezone.utc).isoformat(),
    })
    assert dossier["recommendation"] == "RESEARCH_REQUIRED"
    assert dossier["underwriting_score"] is None
    assert len(dossier["factor_status"]) == 7
    assert dossier["evidence_tasks"][0]["status"] == "BLOCKED_NO_DOCUMENT_URL"


def test_market_snapshot_rejects_future_timestamp():
    future = (datetime.now(timezone.utc) + timedelta(days=1)).isoformat()
    try:
        _snapshot(observed_at=future)
    except ValueError:
        return
    raise AssertionError("future market observations must be rejected")
