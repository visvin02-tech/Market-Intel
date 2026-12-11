"""Leakage-aware evaluation primitives for point-in-time financial forecasts.

This module evaluates already-generated forecasts; it does not train a model or
authenticate upstream data. Forecast origins, targets and source provenance
must be independently established by the ingestion/training pipeline.
"""
from __future__ import annotations

from datetime import datetime
from math import log, sqrt
from statistics import mean
from typing import Iterable


def _timestamp(value: str) -> datetime:
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        raise ValueError("Timestamps must include a timezone.")
    return dt


def walk_forward_folds(
    n: int, *, min_train: int = 500, test_size: int = 63,
    step: int | None = None, horizon: int = 1, embargo: int | None = None,
) -> list[dict]:
    """Return expanding-window folds with a purge/embargo before each test block.

    Indices are half-open. The last train index is separated from the first
    test index by at least horizon observations (or explicit embargo).
    """
    if n < 1 or min_train < 1 or test_size < 1 or horizon < 1:
        raise ValueError("n, min_train, test_size and horizon must be positive.")
    step = test_size if step is None else step
    embargo = horizon if embargo is None else embargo
    if step < 1 or embargo < 0:
        raise ValueError("step must be positive and embargo non-negative.")
    folds, test_start = [], min_train + embargo
    while test_start < n:
        test_end = min(n, test_start + test_size)
        train_end = test_start - embargo
        if train_end < min_train:
            break
        folds.append({
            "train_start": 0, "train_end_exclusive": train_end,
            "test_start": test_start, "test_end_exclusive": test_end,
            "purge_embargo_observations": embargo,
        })
        test_start += step
    return folds


def evaluate_forecasts(
    rows: Iterable[dict], *, cost_bps_round_trip: float = 20.0,
    min_observations: int = 250, min_calibration_bin: int = 20,
) -> dict:
    """Score forecasts against zero-return and expanding historical-mean baselines.

    Required row fields: forecast_origin, target_timestamp, actual_return,
    predicted_return, probability_up. Returns are decimal (0.01 = 1%).
    """
    rows = list(rows)
    if cost_bps_round_trip < 0 or min_observations < 1 or min_calibration_bin < 1:
        raise ValueError("Invalid evaluation controls.")
    if len(rows) < min_observations:
        return {"status": "INSUFFICIENT_SAMPLE", "observations": len(rows),
                "required_observations": min_observations, "action": "NO_TRADE"}
    normalized = []
    for row in rows:
        origin, target = _timestamp(row["forecast_origin"]), _timestamp(row["target_timestamp"])
        actual, predicted, prob = float(row["actual_return"]), float(row["predicted_return"]), float(row["probability_up"])
        if target <= origin:
            raise ValueError("Every target_timestamp must be later than forecast_origin.")
        if not (-1.0 <= prob <= 1.0):
            raise ValueError("probability_up must be between 0 and 1.")
        if not all(map(lambda x: x == x and abs(x) != float("inf"), (actual, predicted, prob))):
            raise ValueError("Forecast values must be finite.")
        normalized.append((origin, target, actual, predicted, prob))
    normalized.sort(key=lambda x: x[0])
    origins = [x[0] for x in normalized]
    if len(set(origins)) != len(origins):
        raise ValueError("Duplicate forecast origins are not allowed.")
    if any(normalized[i][1] > normalized[i + 1][0] for i in range(len(normalized)-1)):
        # Overlapping target windows can inflate apparent sample size and
        # invalidate iid confidence assumptions. Keep this evaluation strict.
        raise ValueError("Overlapping forecast target windows require a purged evaluator.")

    actuals = [x[2] for x in normalized]
    preds = [x[3] for x in normalized]
    probs = [x[4] for x in normalized]
    zero_preds = [0.0] * len(actuals)
    expanding_mean = []
    history = []
    for value in actuals:
        expanding_mean.append(mean(history) if history else 0.0)
        history.append(value)

    mse = lambda a, p: mean((x-y)**2 for x, y in zip(a, p))
    mae = lambda a, p: mean(abs(x-y) for x, y in zip(a, p))
    brier = mean((p - (1.0 if a > 0 else 0.0))**2 for a, p in zip(actuals, probs))
    eps = 1e-12
    logloss = -mean((1.0 if a > 0 else 0.0)*log(max(eps,p)) +
                    (1.0 if a <= 0 else 0.0)*log(max(eps,1-p))
                    for a,p in zip(actuals, probs))
    correct = [((p >= 0.5) == (a > 0)) for a,p in zip(actuals, probs)]
    bins = []
    for lo in (0.0, 0.2, 0.4, 0.6, 0.8):
        idx = [i for i,p in enumerate(probs) if lo <= p < lo+0.2 or (lo == 0.8 and p == 1.0)]
        if len(idx) >= min_calibration_bin:
            bins.append({"lower": lo, "upper": lo+0.2, "count": len(idx),
                         "mean_probability": mean(probs[i] for i in idx),
                         "observed_frequency": mean(1.0 if actuals[i] > 0 else 0.0 for i in idx)})
    ece = (sum(b["count"] * abs(b["mean_probability"]-b["observed_frequency"]) for b in bins)
           / sum(b["count"] for b in bins)) if bins else None

    cost = cost_bps_round_trip / 10000.0
    strategy = [((1 if p >= 0.55 else -1 if p <= 0.45 else 0) * a - (cost if p >= 0.55 or p <= 0.45 else 0))
                for a,p in zip(actuals, probs)]
    wins = sum(x > 0 for x in strategy)
    avg = mean(strategy)
    sd = sqrt(mean((x-avg)**2 for x in strategy))
    sharpe = (avg/sd*sqrt(252)) if sd > 1e-12 else None
    mse_model, mse_zero, mse_mean = mse(actuals,preds), mse(actuals,zero_preds), mse(actuals,expanding_mean)
    brier_zero = mean((0.5-(1.0 if a > 0 else 0.0))**2 for a in actuals)
    return {
        "status": "SCORED", "observations": len(actuals),
        "regression": {"mae": mae(actuals,preds), "rmse": sqrt(mse_model),
                       "zero_return_rmse": sqrt(mse_zero), "expanding_mean_rmse": sqrt(mse_mean),
                       "mse_skill_vs_zero": 1-mse_model/mse_zero if mse_zero else None,
                       "mse_skill_vs_expanding_mean": 1-mse_model/mse_mean if mse_mean else None},
        "probability": {"brier_score": brier, "zero_information_brier": brier_zero,
                        "brier_skill_vs_50pct": 1-brier/brier_zero if brier_zero else None,
                        "log_loss": logloss, "direction_accuracy_pct": mean(correct)*100,
                        "calibration_bins": bins, "expected_calibration_error": ece},
        "economic_proxy": {"round_trip_cost_bps": cost_bps_round_trip,
                           "mean_net_return_per_observation": avg,
                           "annualized_sharpe_proxy": sharpe,
                           "positive_net_observation_pct": wins/len(strategy)*100,
                           "active_fraction_pct": sum(x != 0 for x in strategy)/len(strategy)*100},
        "action": "RESEARCH_ONLY",
        "limitations": [
            "Forecast rows and point-in-time provenance are caller-supplied and not authenticated here.",
            "Expanding-mean benchmark is computed from earlier realized outcomes in this evaluation sequence; deployable use requires strictly lagged training data.",
            "Sharpe is an observation-level proxy, not a portfolio backtest; overlapping positions, sizing, liquidity, gaps, taxes and market impact are not modelled.",
            "No statistical significance, confidence interval or trading eligibility is asserted by this scorecard."
        ]
    }


def decision_gate(scorecard: dict, *, min_observations: int = 250,
                  min_mse_skill: float = 0.02, min_brier_skill: float = 0.01,
                  max_ece: float = 0.08) -> dict:
    """Conservative research gate; it never authorizes live trading."""
    if scorecard.get("status") != "SCORED" or scorecard.get("observations", 0) < min_observations:
        return {"status": "BLOCKED", "action": "NO_TRADE", "reasons": ["INSUFFICIENT_VALIDATION_SAMPLE"]}
    reg, prob = scorecard.get("regression", {}), scorecard.get("probability", {})
    reasons = []
    if (reg.get("mse_skill_vs_zero") is None or reg["mse_skill_vs_zero"] <= min_mse_skill):
        reasons.append("NO_MEANINGFUL_MSE_SKILL_VS_ZERO_BASELINE")
    if (prob.get("brier_skill_vs_50pct") is None or prob["brier_skill_vs_50pct"] <= min_brier_skill):
        reasons.append("NO_BRIER_SKILL_VS_50_PERCENT_BASELINE")
    if prob.get("expected_calibration_error") is None or prob["expected_calibration_error"] > max_ece:
        reasons.append("CALIBRATION_NOT_ESTABLISHED")
    return {"status": "RESEARCH_PASS" if not reasons else "BLOCKED",
            "action": "RESEARCH_ONLY" if not reasons else "NO_TRADE",
            "reasons": reasons,
            "note": "Passing this gate is not proof of economic value or authorization for live trading."}
