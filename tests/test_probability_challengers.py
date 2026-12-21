from datetime import datetime, timedelta, timezone

import numpy as np
import pytest

from probability_challengers import (
    apply_platt_calibrator,
    fit_platt_calibrator_from_oof,
    fit_probability_candidates,
    predict_probability_candidates,
    prior_correct_probability,
)


def test_prior_correction_is_identity_at_balanced_prior():
    p = np.array([0.1, 0.3, 0.7, 0.9])
    assert np.allclose(prior_correct_probability(p, 0.5), p)


def test_prior_correction_moves_probabilities_toward_training_prior():
    p = np.array([0.5])
    assert prior_correct_probability(p, 0.2)[0] < 0.5
    assert prior_correct_probability(p, 0.8)[0] > 0.5


def test_prior_correction_rejects_invalid_probability_or_prior():
    with pytest.raises(ValueError):
        prior_correct_probability([1.2], 0.5)
    with pytest.raises(ValueError):
        prior_correct_probability([0.5], 1.0)


def test_candidate_family_produces_finite_probabilities_on_identical_rows():
    rng = np.random.default_rng(19)
    X = rng.normal(size=(500, 6))
    y = (X[:, 0] - 0.4 * X[:, 1] + rng.normal(size=500) > 0).astype(int)
    models = fit_probability_candidates(X[:400], y[:400])
    predictions = predict_probability_candidates(models, X[400:])
    assert set(predictions) == {
        "unweighted_logistic", "balanced_logistic",
        "balanced_prior_corrected", "hist_gradient_boosting",
    }
    for values in predictions.values():
        assert values.shape == (100,)
        assert np.isfinite(values).all()
        assert np.all((values >= 0) & (values <= 1))


def test_candidate_fit_rejects_small_or_single_class_training_data():
    with pytest.raises(ValueError):
        fit_probability_candidates(np.ones((50, 2)), np.zeros(50))


def test_platt_calibration_rejects_unmatured_future_labels():
    start = datetime(2026, 1, 1, tzinfo=timezone.utc)
    p = np.linspace(0.1, 0.9, 200)
    y = np.array([0, 1] * 100)
    origins = [(start + timedelta(days=i)).isoformat() for i in range(200)]
    ends = [(start + timedelta(days=i+5)).isoformat() for i in range(200)]
    with pytest.raises(ValueError, match="mature strictly before"):
        fit_platt_calibrator_from_oof(
            p, y, origins, ends, (start + timedelta(days=203)).isoformat()
        )


def test_platt_calibration_fits_only_matured_oof_rows():
    start = datetime(2025, 1, 1, tzinfo=timezone.utc)
    p = np.tile(np.array([0.2, 0.8]), 100)
    y = np.tile(np.array([0, 1]), 100)
    origins = [(start + timedelta(days=i)).isoformat() for i in range(200)]
    ends = [(start + timedelta(days=i+1)).isoformat() for i in range(200)]
    cutoff = (start + timedelta(days=202)).isoformat()
    fitted = fit_platt_calibrator_from_oof(p, y, origins, ends, cutoff)
    calibrated = apply_platt_calibrator(fitted, [0.2, 0.8])
    assert fitted["training_rows"] == 200
    assert fitted["calibration_method"] == "PLATT_LOGISTIC_ON_MATURED_CHRONOLOGICAL_OOF"
    assert calibrated[0] < calibrated[1]


def test_platt_calibration_rejects_naive_timestamps():
    start = datetime(2025, 1, 1)
    p = np.tile(np.array([0.2, 0.8]), 100)
    y = np.tile(np.array([0, 1]), 100)
    origins = [(start + timedelta(days=i)).isoformat() for i in range(200)]
    ends = [(start + timedelta(days=i+1)).isoformat() for i in range(200)]
    with pytest.raises(ValueError, match="timezone-aware"):
        fit_platt_calibrator_from_oof(p, y, origins, ends, "2026-01-01T00:00:00")
