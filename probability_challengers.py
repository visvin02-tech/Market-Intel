"""Leakage-aware probability challenger primitives for MarketIntel research.

These helpers do not replace the deployed forecast engine. Candidate fitting must
use chronological development folds; calibration accepts only OOF predictions
whose target windows have matured before the evaluation origin.
"""
from __future__ import annotations

from datetime import datetime
from typing import Any

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def _aware(value: str | datetime) -> datetime:
    parsed = value if isinstance(value, datetime) else datetime.fromisoformat(
        str(value).replace("Z", "+00:00")
    )
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError("All calibration timestamps must be timezone-aware")
    return parsed


def prior_correct_probability(
    probability: np.ndarray | list[float],
    training_positive_rate: float,
    balanced_training_prior: float = 0.5,
) -> np.ndarray:
    """Undo a class-weight-induced prior shift under the prior-shift assumption.

    This is an explicit challenger, not a guaranteed calibration fix. The
    correction assumes class-conditional score distributions are unchanged by
    weighting; it must be evaluated against unweighted and calibrated variants.
    """
    if not 0 < training_positive_rate < 1:
        raise ValueError("training_positive_rate must be strictly between 0 and 1")
    if not 0 < balanced_training_prior < 1:
        raise ValueError("balanced_training_prior must be strictly between 0 and 1")
    p = np.asarray(probability, dtype=float)
    if not np.isfinite(p).all() or np.any((p < 0) | (p > 1)):
        raise ValueError("probabilities must be finite and in [0, 1]")
    eps = 1e-9
    p = np.clip(p, eps, 1 - eps)
    odds = p / (1 - p)
    prior_odds_ratio = (
        training_positive_rate / (1 - training_positive_rate)
    ) / (balanced_training_prior / (1 - balanced_training_prior))
    corrected_odds = odds * prior_odds_ratio
    return corrected_odds / (1 + corrected_odds)


def fit_probability_candidates(
    X_train: Any,
    y_train: np.ndarray | list[int],
    random_state: int = 17,
) -> dict[str, Any]:
    """Fit a small, predeclared probability challenger family on training data."""
    y = np.asarray(y_train, dtype=int)
    if y.ndim != 1 or len(y) < 200 or set(np.unique(y)) != {0, 1}:
        raise ValueError("At least 200 binary training labels with both classes are required")
    unweighted = make_pipeline(
        SimpleImputer(strategy="median"),
        StandardScaler(),
        LogisticRegression(max_iter=2000, class_weight=None, random_state=random_state),
    )
    balanced = make_pipeline(
        SimpleImputer(strategy="median"),
        StandardScaler(),
        LogisticRegression(max_iter=2000, class_weight="balanced", random_state=random_state),
    )
    nonlinear = make_pipeline(
        SimpleImputer(strategy="median"),
        HistGradientBoostingClassifier(
            max_iter=120, learning_rate=0.04, max_leaf_nodes=15,
            l2_regularization=2.0, min_samples_leaf=30,
            random_state=random_state,
        ),
    )
    for model in (unweighted, balanced, nonlinear):
        model.fit(X_train, y)
    return {
        "unweighted_logistic": unweighted,
        "balanced_logistic": balanced,
        "hist_gradient_boosting": nonlinear,
        "training_positive_rate": float(np.mean(y)),
        "candidate_set": [
            "unweighted_logistic",
            "balanced_logistic",
            "balanced_prior_corrected",
            "hist_gradient_boosting",
        ],
    }


def predict_probability_candidates(models: dict[str, Any], X_eval: Any) -> dict[str, np.ndarray]:
    """Return comparable probability candidates on identical evaluation rows."""
    prior = float(models["training_positive_rate"])
    balanced = models["balanced_logistic"].predict_proba(X_eval)[:, 1]
    return {
        "unweighted_logistic": models["unweighted_logistic"].predict_proba(X_eval)[:, 1],
        "balanced_logistic": balanced,
        "balanced_prior_corrected": prior_correct_probability(balanced, prior),
        "hist_gradient_boosting": models["hist_gradient_boosting"].predict_proba(X_eval)[:, 1],
    }


def fit_platt_calibrator_from_oof(
    oof_probability: np.ndarray | list[float],
    oof_labels: np.ndarray | list[int],
    oof_forecast_origins: list[str | datetime],
    oof_target_ends: list[str | datetime],
    evaluation_origin: str | datetime,
) -> dict[str, Any]:
    """Fit Platt calibration only from OOF forecasts matured before evaluation.

    The caller must supply truly chronological out-of-fold predictions. This
    function additionally enforces that every calibration target matured before
    the evaluation origin, preventing accidental future-label use.
    """
    p = np.asarray(oof_probability, dtype=float)
    y = np.asarray(oof_labels, dtype=int)
    if p.ndim != 1 or y.ndim != 1 or len(p) != len(y):
        raise ValueError("OOF probabilities and labels must be aligned vectors")
    if len(p) < 200 or set(np.unique(y)) != {0, 1}:
        raise ValueError("At least 200 matured OOF rows with both classes are required")
    if len(oof_forecast_origins) != len(p) or len(oof_target_ends) != len(p):
        raise ValueError("OOF timestamps must align with OOF predictions")
    cutoff = _aware(evaluation_origin)
    origins = [_aware(v) for v in oof_forecast_origins]
    ends = [_aware(v) for v in oof_target_ends]
    if any(origin >= end for origin, end in zip(origins, ends)):
        raise ValueError("Each OOF forecast origin must precede its target end")
    if any(end >= cutoff for end in ends):
        raise ValueError("Calibration labels must mature strictly before evaluation origin")
    if not np.isfinite(p).all() or np.any((p < 0) | (p > 1)):
        raise ValueError("OOF probabilities must be finite and in [0, 1]")
    eps = 1e-9
    logits = np.log(np.clip(p, eps, 1-eps) / (1-np.clip(p, eps, 1-eps)))
    calibrator = LogisticRegression(C=1.0, max_iter=1000, random_state=17)
    calibrator.fit(logits.reshape(-1, 1), y)
    return {
        "model": calibrator,
        "training_rows": int(len(y)),
        "calibration_method": "PLATT_LOGISTIC_ON_MATURED_CHRONOLOGICAL_OOF",
        "latest_target_end": max(ends).isoformat(),
        "evaluation_origin": cutoff.isoformat(),
    }


def apply_platt_calibrator(calibrator: dict[str, Any], probability: np.ndarray | list[float]) -> np.ndarray:
    """Apply a previously fitted, leakage-checked Platt calibrator."""
    p = np.asarray(probability, dtype=float)
    if not np.isfinite(p).all() or np.any((p < 0) | (p > 1)):
        raise ValueError("probabilities must be finite and in [0, 1]")
    eps = 1e-9
    clipped = np.clip(p, eps, 1-eps)
    logits = np.log(clipped / (1-clipped))
    return calibrator["model"].predict_proba(logits.reshape(-1, 1))[:, 1]
