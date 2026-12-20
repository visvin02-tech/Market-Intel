from scripts.score_shadow_challengers import build_scorecard, date_block_bootstrap, holm_adjust, probability_diagnostics


def test_holm_adjustment_is_monotonic_in_sorted_order():
    adjusted = holm_adjust([0.01, 0.04, 0.03, 0.20])
    assert adjusted == [0.04, 0.09, 0.09, 0.20]


def test_low_date_count_never_passes():
    result = date_block_bootstrap([0.1] * 12, block_size=3)
    assert result["status"] == "LOW_POWER_NOT_PROVEN"


def test_no_matured_candidate_forecasts_remains_not_proven():
    score = build_scorecard([])
    assert score["status"] == "NOT_PROVEN_NO_MATURED_CANDIDATE_FORECASTS"
    assert score["predeclared_family_size"] == 48
    assert score["trading_authorized"] is False
    cell = score["results"]["1:unweighted_logistic:ZERO_RETURN_50PCT"]
    assert cell["directional_accuracy_percent"] is None
    assert cell["correct_direction_calls"] == 0
    assert cell["eligible_forecasts"] == 0
    assert cell["candidate_probability_forecasts"] == 0
    assert cell["maturity_coverage_percent"] is None
    assert cell["directional_accuracy_ci_status"] == "NOT_TESTED_NO_MATURED_FORECASTS"


def test_candidate_scorecard_pairs_forecasts_with_matured_settlements():
    events = []
    for i in range(35):
        fid = f"f{i}"
        y = 1.0 if i % 2 == 0 else 0.0
        p = 0.9 if y else 0.1
        events.append({
            "event_type": "FORECAST", "forecast_id": fid, "horizon_sessions": 1,
            "forecast_origin_date": f"2026-01-{i+1:02d}",
            "candidate_training_positive_rate": 0.5,
            "candidate_probabilities": {
                "unweighted_logistic": p, "balanced_logistic": p,
                "balanced_prior_corrected": p, "hist_gradient_boosting": p,
            },
        })
        events.append({
            "event_type": "SETTLEMENT", "forecast_id": fid,
            "settlement_status": "MATURED_PRICE_RETURN",
            "actual_return": 0.01 if y else -0.01,
        })
    score = build_scorecard(events)
    group = score["results"]["1:unweighted_logistic:ZERO_RETURN_50PCT"]
    assert group["n_forecasts"] == 35
    assert group["date_clusters"] == 35
    assert group["brier_skill"] > 0
    assert group["directional_accuracy_percent"] == 100.0
    assert group["correct_direction_calls"] == 35
    assert group["eligible_forecasts"] == 35
    assert group["balanced_accuracy_percent"] == 100.0
    assert group["maturity_coverage_percent"] == 100.0
    assert group["acceptance"] == "NOT_PROVEN_NO_PREDECLARED_POWER_PLAN"


def test_probability_diagnostics_report_discrimination_and_calibration():
    result = probability_diagnostics([0, 1, 0, 1], [0.1, 0.9, 0.2, 0.8])
    assert result["roc_auc"] == 1.0
    assert result["log_loss"] > 0
    assert result["ece_10_bins"] is not None
    assert result["calibration_slope"] is not None
