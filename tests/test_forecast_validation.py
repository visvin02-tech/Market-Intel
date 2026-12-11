from datetime import datetime, timedelta, timezone

import pytest

from forecast_validation import decision_gate, evaluate_forecasts, walk_forward_folds


def rows(n=300, skill=True):
    start = datetime(2025, 1, 1, tzinfo=timezone.utc)
    out = []
    for i in range(n):
        origin = start + timedelta(days=2*i)
        actual = 0.01 if i % 2 == 0 else -0.008
        probability = (0.98 if actual > 0 else 0.02) if skill else 0.5
        prediction = actual * 0.7 if skill else 0.0
        out.append({
            "forecast_origin": origin.isoformat(),
            "target_timestamp": (origin + timedelta(days=1)).isoformat(),
            "actual_return": actual,
            "predicted_return": prediction,
            "probability_up": probability,
        })
    return out


def test_walk_forward_folds_have_embargo_and_chronology():
    folds = walk_forward_folds(1000, min_train=500, test_size=100, horizon=5)
    assert folds
    for fold in folds:
        assert fold["train_end_exclusive"] <= fold["test_start"] - 5
        assert fold["test_end_exclusive"] > fold["test_start"]


def test_insufficient_sample_fails_closed():
    result = evaluate_forecasts(rows(30), min_observations=250)
    assert result["status"] == "INSUFFICIENT_SAMPLE"
    assert result["action"] == "NO_TRADE"


def test_forecast_skill_scores_and_gate():
    score = evaluate_forecasts(rows(), min_observations=250)
    assert score["status"] == "SCORED"
    assert score["regression"]["mse_skill_vs_zero"] > 0
    assert score["probability"]["brier_skill_vs_50pct"] > 0
    gate = decision_gate(score)
    assert gate["status"] == "RESEARCH_PASS"
    assert gate["action"] == "RESEARCH_ONLY"


def test_no_skill_fails_gate():
    score = evaluate_forecasts(rows(skill=False), min_observations=250)
    gate = decision_gate(score)
    assert gate["status"] == "BLOCKED"
    assert gate["action"] == "NO_TRADE"


def test_future_or_overlapping_target_is_rejected():
    data = rows(250)
    data[0]["target_timestamp"] = (datetime.fromisoformat(data[1]["forecast_origin"]) + timedelta(hours=1)).isoformat()
    with pytest.raises(ValueError, match="Overlapping"):
        evaluate_forecasts(data, min_observations=250)


def test_timezone_required_and_target_after_origin():
    data = rows(250)
    data[0]["forecast_origin"] = "2025-01-01T00:00:00"
    with pytest.raises(ValueError, match="timezone"):
        evaluate_forecasts(data, min_observations=250)


def test_negative_probability_is_rejected():
    data = rows(250)
    data[0]["probability_up"] = -0.01
    with pytest.raises(ValueError, match="between 0 and 1"):
        evaluate_forecasts(data, min_observations=250)
