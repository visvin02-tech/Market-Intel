"""Regression tests for MarketIntel IPO evidence gates (synthetic fixtures; no trade advice)."""
import unittest

from ipo_decision import IpoCandidate, score, make_report, ApplyWaitRequest

DIMENSIONS = (
    "business_quality", "financial_quality", "valuation", "governance",
    "issue_quality", "liquidity", "risk_adjusted_upside",
)
SCORES = {name: 4.0 for name in DIMENSIONS}


def candidate(**overrides):
    data = dict(
        name="Synthetic IPO Test Co",
        bucket="CURRENT_OPEN",
        exchange_segment="MAINBOARD",
        min_lot_inr=15000,
        price_band_low=100,
        price_band_high=110,
        filing_verified=True,
        evidence_verified=True,
        evidence_as_of="2026-12-04",
        source_references=["https://www.nseindia.com/"],
        critical_gaps=[],
        scores=SCORES.copy(),
        thesis="Synthetic test fixture only",
        contrary_evidence=["Synthetic downside case"],
        expected_gain_pct=12,
    )
    data.update(overrides)
    return IpoCandidate(**data)


class IpoEvidenceGateTests(unittest.TestCase):
    def test_complete_https_evidence_passes_structural_gate(self):
        self.assertTrue(score(candidate())["evidence_complete"])
        self.assertEqual(score(candidate())["coverage_pct"], 100)

    def test_missing_dimension_fails_closed(self):
        partial = dict(SCORES)
        partial.pop("valuation")
        assessment = score(candidate(scores=partial))
        self.assertFalse(assessment["evidence_complete"])
        self.assertNotIn("quality_rank_score", assessment)  # score() exposes evidence status, not ranking output

    def test_non_url_source_reference_fails_closed(self):
        self.assertFalse(score(candidate(source_references=["NSE filing"]))["evidence_complete"])

    def test_non_https_reference_fails_closed(self):
        self.assertFalse(score(candidate(source_references=["http://nse.example/"]))["evidence_complete"])

    def test_invalid_as_of_date_fails_closed(self):
        self.assertFalse(score(candidate(evidence_as_of="not-a-date"))["evidence_complete"])

    def test_critical_gap_fails_closed(self):
        self.assertFalse(score(candidate(critical_gaps=["RHP financials not reconciled"]))["evidence_complete"])

    def test_unverified_filing_fails_closed(self):
        self.assertFalse(score(candidate(filing_verified=False))["evidence_complete"])

    def test_capital_ineligible_candidate_never_becomes_eligible(self):
        ranked = make_report(ApplyWaitRequest(candidates=[candidate()], capital_inr=10000))
        self.assertFalse(ranked["ranked_pipeline"][0]["capital_eligible"])
        self.assertIn("PRESERVE CAPITAL", ranked["portfolio_decision"])

    def test_gmp_is_not_an_input_or_score_dimension(self):
        assessment = score(candidate())
        self.assertNotIn("gmp", assessment)
        self.assertEqual(set(assessment["score_dimensions"]), set(DIMENSIONS))


if __name__ == "__main__":
    unittest.main()
