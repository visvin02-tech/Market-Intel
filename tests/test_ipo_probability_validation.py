import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "research"))
from ipo_probability_validation import fit_board_priors, metrics, run_validation


def test_beta_smoothed_prior_is_bounded_and_board_specific():
    rows = [
        {"board_type": "Main Board", "listing_open_inr": "110", "issue_price_inr": "100"},
        {"board_type": "Main Board", "listing_open_inr": "90", "issue_price_inr": "100"},
        {"board_type": "SME Board", "listing_open_inr": "120", "issue_price_inr": "100"},
    ]
    priors = fit_board_priors(rows, "open_gain_gt_5pct")
    assert 0 < priors["Main Board"] < 1
    assert 0 < priors["SME Board"] < 1
    assert priors["SME Board"] > priors["Main Board"]


def test_metrics_compare_against_holdout_prevalence_baseline():
    rows = [
        {"board_type": "Main Board", "listing_open_inr": "110", "issue_price_inr": "100"},
        {"board_type": "Main Board", "listing_open_inr": "90", "issue_price_inr": "100"},
    ]
    m = metrics(rows, {"Main Board": 0.5}, "open_gain_gt_5pct")
    assert m["n"] == 2
    assert m["brier"] == m["holdout_prevalence_oracle_brier_descriptive_only"]
    assert m["confusion_matrix"] == {"tp": 1, "fp": 1, "tn": 0, "fn": 0}
    assert m["recall"] == 1.0
    assert m["specificity"] == 0.0
    assert m["balanced_accuracy"] == 0.5


def test_real_cohort_validation_fails_closed_when_predictors_are_insufficient():
    rows = []
    for year in range(2020, 2026):
        for board in ("Main Board", "SME Board"):
            for i in range(20):
                rows.append({
                    "listing_date": f"{year}-06-{(i % 27) + 1:02d}",
                    "board_type": board, "issue_price_inr": "100",
                    "listing_open_inr": "104" if year < 2025 else "99",
                    "listing_close_inr": "105" if year < 2025 else "99",
                })
    result = run_validation(rows)
    assert result["overall_status"] == "NO_GO_FOR_PROBABILITY_INFERENCE"
    assert result["targets"]["open_gain_gt_5pct"]["status"] == "NOT_CALIBRATED"
