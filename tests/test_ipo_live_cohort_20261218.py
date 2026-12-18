"""Research-only current IPO cohort gate test for 18 Dec 2026.

This is an intake/gate test, NOT an underwriting score or return prediction.
No analyst scores are invented. Every candidate must remain insufficient
until all seven factors have reviewed, rights-permitted, source-linked evidence.
"""
from datetime import datetime, timezone
import pytest
from ipo_prelisting import PreListingRequest, assess_prelisting

CAPITAL = 15000
NOW = datetime.now(timezone.utc).isoformat()
EVIDENCE = [
    {
        "claim": "Issuer red herring prospectus is available for review",
        "source_url": "https://www.sebi.gov.in/sebiweb/home/HomeAction.do?doListing=yes&sid=3&ssid=15",
        "source_class": "ISSUER_RHP",
        "published_at": "2026-12-18T08:00:00+05:30",
        "observed_at": NOW,
        "supports": ["business_quality"],
    },
    {
        "claim": "Independent public IPO calendar cross-check",
        "source_url": "https://www.business-standard.com/amp/markets/ipo",
        "source_class": "INDEPENDENT_RESEARCH",
        "published_at": "2026-12-17T15:59:00+05:30",
        "observed_at": NOW,
        "supports": ["issue_structure"],
    },
]

# name, stage, price_high, lot_size; None lot means capital eligibility is not testable.
COHORT = [
    ("Svatantra Microfin", "OPEN_FINAL", 110, 136),
    ("Sillverton Industries", "OPEN_FINAL", 72, 208),
    ("Carlsberg India", "OPEN_DAY2", 425, 35),
    ("APPL Containers", "OPEN_DAY2", 819, 18),
    ("Hotel Polo Towers", "OPEN_DAY2", 268, 55),
    ("Harit Industries", "OPEN_DAY2", 120, 1200),
    ("Ujin Pharma", "OPEN_DAY2", 153, 90),
    ("NDR InvIT Trust", "OPEN_PRE_SUBSCRIPTION", 145, 103),
    ("Apar Advertisers", "OPEN_PRE_SUBSCRIPTION", 75, 1600),
    ("Anjali LabTech", "OPEN_PRE_SUBSCRIPTION", 539, 27),
    ("Eco Fuel Systems (India)", "UPCOMING", 108, 1200),
    ("Neptune Holidays", "UPCOMING", 72, 1600),
    ("Supreet Chemicals", "UPCOMING", 142, 105),
    ("Krishna Buildspace", "UPCOMING", 136, 110),
    ("Maharaja Polyfab", "UPCOMING", 84, None),
    ("Sagar Defence Engineering", "UPCOMING", 98, 153),
]

@pytest.mark.parametrize("name,stage,price,lot", COHORT)
def test_live_ipo_cohort_fails_closed_without_complete_underwriting(name, stage, price, lot):
    request = PreListingRequest(
        company=name,
        stage=stage,
        issue_price_low=price,
        issue_price_high=price,
        lot_size=lot or 1,
        capital_inr=CAPITAL,
        scores={},  # Deliberately no invented analyst scores.
        evidence=EVIDENCE,
        as_of=NOW,
        critical_gaps=["Seven-factor issuer and independent underwriting not completed."],
    )
    result = assess_prelisting(request)
    assert result["recommendation"] == "INSUFFICIENT EVIDENCE"
    assert result["evidence_complete"] is False
    assert result["score_coverage_pct"] == 0.0
    if lot is not None:
        assert result["capital"]["capital_eligible"] == (price * lot <= CAPITAL)
    else:
        # The engine schema requires a positive lot size; placeholder 1 is not a real lot.
        # Therefore do not interpret the model output as capital eligibility for this candidate.
        assert result["capital"]["one_lot_cost_inr"] == price
    assert result["policy"]["probability"].startswith("No listing-gain probability")

def test_cohort_has_ten_open_and_six_upcoming_candidates():
    assert len(COHORT) == 16
    assert sum(1 for _, stage, _, _ in COHORT if stage.startswith("OPEN")) == 10
    assert sum(1 for _, stage, _, _ in COHORT if stage == "UPCOMING") == 6
