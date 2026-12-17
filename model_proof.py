"""Independent, fail-closed MarketIntel model-proof evaluation.

Consumes frozen forecast records; never trains models, fetches data, or places orders.
All timestamps must be timezone-aware. A forecast is eligible only when its
point-in-time provenance and frozen-universe assertions are explicitly true.
"""
from __future__ import annotations

from collections import defaultdict
from datetime import datetime
from statistics import mean, NormalDist
from typing import Iterable
import hashlib
import json

import numpy as np

REQUIRED = {
    "forecast_id", "symbol", "sector", "horizon", "model", "benchmark",
    "forecast_origin", "target_start", "target_end", "actual_return",
    "predicted_return", "probability_up", "benchmark_predicted_return",
    "benchmark_probability_up", "point_in_time_verified", "universe_frozen",
    "source_hash", "feature_cutoff",
}


def _dt(value: str) -> datetime:
    parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("All timestamps must include a timezone.")
    return parsed


def validate_forecast_ledger(rows: Iterable[dict]) -> dict:
    """Validate immutable forecast provenance, pairing and target chronology."""
    records = list(rows)
    errors, seen_ids, seen_pairs, actual_by_target = [], set(), set(), {}
    for i, row in enumerate(records):
        missing = sorted(REQUIRED - set(row))
        if missing:
            errors.append({"row": i, "error": "MISSING_FIELDS", "fields": missing})
            continue
        fid = str(row["forecast_id"])
        if fid in seen_ids:
            errors.append({"row": i, "error": "DUPLICATE_FORECAST_ID", "forecast_id": fid})
        seen_ids.add(fid)
        try:
            origin, start, end, cutoff = map(_dt, (
                row["forecast_origin"], row["target_start"],
                row["target_end"], row["feature_cutoff"]))
            if not (cutoff <= origin < start <= end):
                errors.append({"row": i, "error": "INVALID_TIME_ORDER"})
        except (TypeError, ValueError) as exc:
            errors.append({"row": i, "error": "INVALID_TIMESTAMP", "detail": str(exc)})
        if row["point_in_time_verified"] is not True:
            errors.append({"row": i, "error": "POINT_IN_TIME_NOT_VERIFIED"})
        if row["universe_frozen"] is not True:
            errors.append({"row": i, "error": "UNIVERSE_NOT_FROZEN"})
        if not str(row["source_hash"]).strip():
            errors.append({"row": i, "error": "MISSING_SOURCE_HASH"})
        try:
            actual, predicted, probability, base_predicted, base_probability = map(float, (
                row["actual_return"], row["predicted_return"], row["probability_up"],
                row["benchmark_predicted_return"], row["benchmark_probability_up"]))
            if not all(np.isfinite(x) for x in (
                    actual, predicted, probability, base_predicted, base_probability)):
                raise ValueError("non-finite numeric value")
            if not 0 <= probability <= 1 or not 0 <= base_probability <= 1:
                raise ValueError("model or benchmark probability outside [0,1]")
        except (TypeError, ValueError) as exc:
            errors.append({"row": i, "error": "INVALID_NUMERIC", "detail": str(exc)})
            continue
        pair_key = (str(row["symbol"]), str(row["horizon"]), str(row["forecast_origin"]),
                    str(row["target_start"]), str(row["target_end"]),
                    str(row["model"]), str(row["benchmark"]))
        if pair_key in seen_pairs:
            errors.append({"row": i, "error": "DUPLICATE_PAIRED_FORECAST_KEY"})
        seen_pairs.add(pair_key)
        target_key = pair_key[:5]
        if target_key in actual_by_target and not np.isclose(actual_by_target[target_key], actual):
            errors.append({"row": i, "error": "INCONSISTENT_ACTUAL_OUTCOME"})
        else:
            actual_by_target[target_key] = actual
    return {"status": "VALID" if not errors and records else "BLOCKED",
            "rows": len(records), "errors": errors}


def purged_walk_forward_indices(n: int, min_train: int, test_size: int,
                                horizon: int, step: int | None = None) -> list[dict]:
    """Expanding-window folds; purge at least horizon rows before test."""
    if min(n, min_train, test_size, horizon) <= 0:
        raise ValueError("All fold dimensions must be positive.")
    step = test_size if step is None else step
    if step <= 0:
        raise ValueError("step must be positive")
    folds, test_start = [], min_train + horizon
    while test_start < n:
        train_end = test_start - horizon
        test_end = min(n, test_start + test_size)
        folds.append({"train": [0, train_end], "test": [test_start, test_end],
                      "purge": horizon})
        test_start += step
    return folds


def _metrics(actual: np.ndarray, predicted: np.ndarray, probability: np.ndarray,
             training_naive_mae: np.ndarray | None = None) -> dict:
    up = (actual > 0).astype(float)
    predicted_up = (predicted > 0).astype(float)
    tp = float(np.sum((up == 1) & (predicted_up == 1)))
    tn = float(np.sum((up == 0) & (predicted_up == 0)))
    fp = float(np.sum((up == 0) & (predicted_up == 1)))
    fn = float(np.sum((up == 1) & (predicted_up == 0)))
    sensitivity = tp / (tp + fn) if tp + fn else None
    specificity = tn / (tn + fp) if tn + fp else None
    balanced_accuracy = ((sensitivity + specificity) / 2
                         if sensitivity is not None and specificity is not None else None)
    mcc_den = np.sqrt((tp+fp)*(tp+fn)*(tn+fp)*(tn+fn))
    mcc = ((tp*tn-fp*fn)/mcc_den) if mcc_den else None
    mase = None
    if training_naive_mae is not None:
        scale = np.asarray(training_naive_mae, dtype=float)
        if len(scale) != len(actual) or not np.isfinite(scale).all() or np.any(scale <= 0):
            raise ValueError("training-only naive MAE scales must be finite, positive and row-aligned")
        mase = float(np.mean(np.abs(actual-predicted) / scale))
    brier = float(np.mean((probability - up) ** 2))
    eps = 1e-12
    logloss = float(-np.mean(up*np.log(np.clip(probability, eps, 1)) +
                             (1-up)*np.log(np.clip(1-probability, eps, 1))))
    bins = []
    for j in range(10):
        lo, hi = j / 10, (j + 1) / 10
        mask = ((probability >= lo) & (probability < hi)) if j < 9 else (
            (probability >= lo) & (probability <= hi))
        if mask.sum() >= 10:
            bins.append({"lower": round(float(lo), 1), "count": int(mask.sum()),
                         "mean_probability": float(probability[mask].mean()),
                         "observed_frequency": float(up[mask].mean())})
    ece = (sum(x["count"] * abs(x["mean_probability"]-x["observed_frequency"]) for x in bins)
           / sum(x["count"] for x in bins)) if bins else None
    return {
        "mae": float(np.mean(np.abs(actual-predicted))),
        "rmse": float(np.sqrt(np.mean((actual-predicted)**2))),
        "direction_accuracy_pct": float(np.mean(predicted_up == up)*100),
        "balanced_accuracy_pct": (float(balanced_accuracy*100) if balanced_accuracy is not None else None),
        "mcc": (float(mcc) if mcc is not None else None),
        "mase": mase,
        "mase_status": ("SCORED_TRAINING_ONLY_SCALE" if mase is not None else "NOT_TESTED_MISSING_TRAINING_SCALE"),
        "brier": brier, "log_loss": logloss,
        "brier_skill_vs_50pct": float(1-brier/.25),
        "calibration_bins": bins, "ece": ece,
    }


def paired_block_bootstrap(loss_model: Iterable[float], loss_base: Iterable[float],
                           block_size: int = 5, draws: int = 2000,
                           seed: int = 20261216) -> dict:
    """Paired circular block bootstrap of baseline loss minus model loss."""
    a, b = np.asarray(list(loss_model), float), np.asarray(list(loss_base), float)
    if len(a) != len(b) or len(a) < 30:
        return {"status": "INSUFFICIENT_SAMPLE", "n": min(len(a), len(b))}
    if block_size < 1 or draws < 100:
        raise ValueError("block_size >= 1 and draws >= 100 required")
    d = b-a
    rng = np.random.default_rng(seed)
    samples, n = [], len(d)
    blocks = int(np.ceil(n/block_size))
    for _ in range(draws):
        starts = rng.integers(0, n, size=blocks)
        idx = np.concatenate([(s+np.arange(block_size)) % n for s in starts])[:n]
        samples.append(float(d[idx].mean()))
    lo, hi = np.quantile(samples, [.025, .975])
    return {"status": "SCORED", "n": n, "mean_loss_improvement": float(d.mean()),
            "ci95": [float(lo), float(hi)],
            "probability_improvement_positive": float(np.mean(np.asarray(samples) > 0))}


def required_date_clusters(sigma_loss_difference: float, minimum_effect: float,
                           alpha: float = 0.05, power: float = 0.80,
                           family_size: int = 1, design_effect: float = 1.0) -> dict:
    """Conservative two-sided paired-mean sample-size plan in independent date clusters.

    sigma_loss_difference and minimum_effect must be frozen from development data
    before the evaluation holdout is opened. Bonferroni alpha is used for conservative
    planning across the declared family; Holm remains the final step-down test.
    """
    values = (sigma_loss_difference, minimum_effect, alpha, power, design_effect)
    if not all(np.isfinite(float(x)) for x in values):
        raise ValueError("power-planning inputs must be finite")
    if sigma_loss_difference <= 0 or minimum_effect <= 0:
        raise ValueError("sigma_loss_difference and minimum_effect must be positive")
    if not 0 < alpha < 1 or not 0.5 < power < 1 or family_size < 1 or design_effect < 1:
        raise ValueError("invalid alpha, power, family_size or design_effect")
    per_test_alpha = alpha / family_size
    z_alpha = NormalDist().inv_cdf(1 - per_test_alpha / 2)
    z_power = NormalDist().inv_cdf(power)
    raw_n = int(np.ceil(((z_alpha + z_power) * sigma_loss_difference / minimum_effect) ** 2
                        * design_effect))
    required = max(30, raw_n)
    return {
        "status": "PLANNING_ONLY",
        "required_date_clusters": required,
        "sigma_loss_difference": float(sigma_loss_difference),
        "minimum_effect": float(minimum_effect),
        "alpha": float(alpha),
        "per_test_alpha_for_planning": float(per_test_alpha),
        "power": float(power),
        "family_size": int(family_size),
        "design_effect": float(design_effect),
        "method": "two_sided_normal_approximation_bonferroni_planning_floor_30",
        "inputs_must_come_from_pre_holdout_development_data": True,
    }


def evaluate_tournament(rows: Iterable[dict], min_rows: int = 100,
                        round_trip_cost_bps: float = 40.0,
                        power_plan: dict | None = None) -> dict:
    """Compare model predictions with supplied benchmark predictions by horizon/sector.

    Each row represents one paired model-vs-benchmark forecast on the same
    instrument, origin and target window. Both model and benchmark fields are mandatory.
    """
    rows = list(rows)
    ledger = validate_forecast_ledger(rows)
    if ledger["status"] != "VALID":
        return {"status": "BLOCKED_DATA_PROVENANCE", "ledger": ledger,
                "decision": "NOT_PROVEN"}
    groups = defaultdict(list)
    for r in rows:
        key = (str(r["horizon"]), str(r["sector"]), str(r["model"]), str(r["benchmark"]))
        groups[key].append(r)
    results = []
    for (horizon, sector, model, benchmark), group in sorted(groups.items()):
        group.sort(key=lambda r: _dt(r["forecast_origin"]))
        if len(group) < min_rows:
            results.append({"horizon": horizon, "sector": sector, "model": model,
                            "benchmark": benchmark, "status": "INSUFFICIENT_SAMPLE",
                            "n": len(group)})
            continue
        actual = np.asarray([float(r["actual_return"]) for r in group])
        pred = np.asarray([float(r["predicted_return"]) for r in group])
        prob = np.asarray([float(r["probability_up"]) for r in group])
        base_pred = np.asarray([float(r["benchmark_predicted_return"]) for r in group])
        base_prob = np.asarray([float(r["benchmark_probability_up"]) for r in group])
        model_loss, base_loss = (actual-pred)**2, (actual-base_pred)**2
        scale_values = [r.get("training_naive_mae") for r in group]
        mase_scale = None
        if all(v is not None for v in scale_values):
            mase_scale = np.asarray(scale_values, dtype=float)
        boot = paired_block_bootstrap(model_loss, base_loss)
        forecast_dates = [str(r["forecast_origin"])[:10] for r in group]
        unique_dates = len(set(forecast_dates))
        date_boot = date_cluster_block_bootstrap(
            forecast_dates, model_loss, base_loss,
            block_size=max(1, min(5, unique_dates // 6)),
            draws=4000,
        )
        ordered_dates = sorted(set(forecast_dates))
        date_model_loss = [float(np.mean(model_loss[np.asarray(forecast_dates) == day]))
                           for day in ordered_dates]
        date_base_loss = [float(np.mean(base_loss[np.asarray(forecast_dates) == day]))
                          for day in ordered_dates]
        dm_hac = diebold_mariano_hac(
            date_model_loss, date_base_loss,
            horizon=max(1, int("".join(c for c in horizon if c.isdigit()) or "1")))
        power = (required_date_clusters(**power_plan) if power_plan is not None else
                 {"status": "NOT_TESTED_MISSING_PREDECLARED_POWER_PLAN"})
        power_ok = (power.get("required_date_clusters") is not None
                    and unique_dates >= power["required_date_clusters"])
        power_record = {
            **power,
            "observed_date_clusters": unique_dates,
            "status": ("PASS" if power_ok else
                       ("LOW_POWER_NOT_PROVEN" if power.get("required_date_clusters") is not None
                        else power.get("status"))),
        }
        cost = round_trip_cost_bps/10000
        position = np.where(prob >= .55, 1, np.where(prob <= .45, -1, 0))
        net = position*actual - (np.abs(position)*cost)
        results.append({
            "horizon": horizon, "sector": sector, "model": model,
            "benchmark": benchmark, "status": "SCORED", "n": len(group),
            "n_date_clusters": unique_dates,
            "model_metrics": _metrics(actual, pred, prob, mase_scale),
            "benchmark_metrics": _metrics(actual, base_pred, base_prob, mase_scale),
            "paired_loss_bootstrap": boot,
            "date_cluster_block_bootstrap": date_boot,
            "diebold_mariano_hac": dm_hac,
            "sample_power_plan": power_record,
            "economic_proxy": {"cost_bps_round_trip": round_trip_cost_bps,
                "mean_net_return": float(net.mean()),
                "positive_net_observation_pct": float(np.mean(net > 0)*100),
                "active_fraction_pct": float(np.mean(position != 0)*100)},
            "beats_benchmark_on_rmse": bool(np.sqrt(model_loss.mean()) < np.sqrt(base_loss.mean())),
            "statistically_supported_loss_improvement": False,
        })
    scored = [r for r in results if r["status"] == "SCORED"]
    # The confirmatory family is the complete set of scored comparisons in this call.
    # Holm uses the two-sided date-cluster bootstrap p-values, not row-level or
    # directional one-sided diagnostics.
    inferential = [(i, r["date_cluster_block_bootstrap"].get("approx_two_sided_p"))
                   for i, r in enumerate(results)
                   if r["status"] == "SCORED"
                   and r["date_cluster_block_bootstrap"].get("status") == "SCORED"]
    if inferential:
        correction = holm_step_down([p for _, p in inferential])
        for (idx, _), corrected in zip(inferential, correction):
            group_result = results[idx]
            group_result["holm_correction"] = corrected
            group_result["statistically_supported_loss_improvement"] = bool(
                group_result["sample_power_plan"]["status"] == "PASS"
                and group_result["date_cluster_block_bootstrap"].get(
                    "confidence_interval_above_zero") is True
                and corrected["significant_5pct"] is True
            )
    return {"status": "SCORED" if scored else "INSUFFICIENT_SAMPLE",
            "decision": "RESEARCH_ONLY" if scored else "NOT_PROVEN",
            "groups": results, "scored_groups": len(scored),
            "limitations": [
                "This is not a full portfolio backtest or a live trading authorization.",
                "Caller must supply authentic, point-in-time forecasts and benchmark outputs.",
                "Superiority requires a pre-holdout power plan, date-cluster interval and Holm-adjusted two-sided p-value.",
                "Corporate actions, delistings, taxes, spread, market impact and capacity require separate validation."
            ]}


def holm_step_down(p_values: Iterable[float]) -> list[dict]:
    """Holm-Bonferroni family-wise correction; preserves input order."""
    values = [float(x) for x in p_values]
    if any(not np.isfinite(x) or x < 0 or x > 1 for x in values):
        raise ValueError("p-values must be finite and in [0,1]")
    order = sorted(range(len(values)), key=lambda i: values[i])
    adjusted = [None] * len(values)
    running = 0.0
    m = len(values)
    for rank, idx in enumerate(order):
        running = max(running, min(1.0, (m-rank) * values[idx]))
        adjusted[idx] = running
    return [{"p_value": values[i], "holm_adjusted_p_value": adjusted[i],
             "significant_5pct": bool(adjusted[i] <= .05)}
            for i in range(m)]


def date_cluster_block_bootstrap(forecast_dates: Iterable[str],
                                 loss_model: Iterable[float],
                                 loss_base: Iterable[float],
                                 block_size: int = 5, draws: int = 4000,
                                 seed: int = 20261217) -> dict:
    """Paired circular block bootstrap after clustering cross-section by date.

    Positive improvement means baseline loss minus model loss is positive.
    All instruments sharing a forecast date stay in the same resampled cluster.
    """
    dates = list(map(str, forecast_dates))
    lm, lb = np.asarray(list(loss_model), float), np.asarray(list(loss_base), float)
    if len(dates) != len(lm) or len(lm) != len(lb):
        raise ValueError("dates and paired losses must have equal lengths")
    if not np.isfinite(lm).all() or not np.isfinite(lb).all():
        raise ValueError("losses must be finite")
    clusters = sorted(set(dates))
    if len(clusters) < 30:
        return {"status": "LOW_POWER_NOT_PROVEN", "n_rows": len(dates),
                "n_date_clusters": len(clusters)}
    if block_size < 1 or draws < 1000:
        raise ValueError("block_size >= 1 and draws >= 1000 required")
    per_date = []
    for day in clusters:
        mask = np.asarray([d == day for d in dates])
        per_date.append(float(np.mean(lb[mask] - lm[mask])))
    d = np.asarray(per_date, float)
    observed = float(d.mean())
    rng = np.random.default_rng(seed)
    n = len(d)
    blocks = int(np.ceil(n / block_size))
    samples = np.empty(draws, dtype=float)
    centered = d - observed
    for j in range(draws):
        starts = rng.integers(0, n, size=blocks)
        idx = np.concatenate([(start + np.arange(block_size)) % n
                              for start in starts])[:n]
        samples[j] = float(centered[idx].mean())
    lo, hi = np.quantile(samples + observed, [.025, .975])
    p_one_sided = float((1 + np.sum(samples >= observed)) / (draws + 1))
    p_two_sided = float((1 + np.sum(np.abs(samples) >= abs(observed))) / (draws + 1))
    bootstrap_probability_positive = float(np.mean((samples + observed) > 0))
    return {"status": "SCORED", "n_rows": len(dates),
            "n_date_clusters": n, "block_size_dates": block_size,
            "draws": draws, "mean_loss_improvement": observed,
            "ci95": [float(lo), float(hi)],
            "p_value_one_sided": p_one_sided,
            "approx_two_sided_p": p_two_sided,
            "bootstrap_probability_positive": bootstrap_probability_positive,
            "confidence_interval_above_zero": bool(lo > 0)}


def diebold_mariano_hac(loss_model: Iterable[float],
                        loss_base: Iterable[float],
                        horizon: int = 1) -> dict:
    """One-sided Diebold-Mariano test with Newey-West HAC variance.

    Positive differential is benchmark loss minus model loss. The normal
    approximation is reported as a diagnostic; clustered bootstrap remains
    the primary interval for dependent cross-sectional observations.
    """
    a, b = np.asarray(list(loss_model), float), np.asarray(list(loss_base), float)
    if len(a) != len(b):
        raise ValueError("paired loss arrays must have equal lengths")
    if len(a) < 30:
        return {"status": "LOW_POWER_NOT_PROVEN", "n": min(len(a), len(b))}
    if horizon < 1 or not np.isfinite(a).all() or not np.isfinite(b).all():
        raise ValueError("invalid horizon or non-finite loss")
    d = b - a
    n = len(d)
    mean_d = float(d.mean())
    centered = d - mean_d
    lag_max = min(horizon - 1, n - 1)
    long_run_var = float(np.dot(centered, centered) / n)
    for lag in range(1, lag_max + 1):
        gamma = float(np.dot(centered[lag:], centered[:-lag]) / n)
        weight = 1.0 - lag / (lag_max + 1.0)
        long_run_var += 2.0 * weight * gamma
    if not np.isfinite(long_run_var) or long_run_var <= 0:
        return {"status": "DEGENERATE_VARIANCE", "n": n,
                "mean_loss_improvement": mean_d}
    statistic = mean_d / np.sqrt(long_run_var / n)
    p_one_sided = 0.5 * __import__("math").erfc(statistic / np.sqrt(2.0))
    return {"status": "SCORED", "n": n, "hac_lags": lag_max,
            "mean_loss_improvement": mean_d, "dm_statistic": float(statistic),
            "p_value_one_sided": float(p_one_sided)}

def ablation_summary(rows: Iterable[dict]) -> dict:
    """Summarize already-scored feature-set comparisons without ranking missing groups."""
    output = defaultdict(list)
    for row in rows:
        if row.get("status") == "SCORED":
            output[str(row["feature_set"])].append(row)
    return {name: {"groups": len(items),
                   "mean_rmse": float(mean(x["model_metrics"]["rmse"] for x in items)),
                   "mean_brier": float(mean(x["model_metrics"]["brier"] for x in items)),
                   "mean_net_return": float(mean(x["economic_proxy"]["mean_net_return"] for x in items))}
            for name, items in sorted(output.items())}


def artifact_manifest(payload: dict) -> dict:
    """Stable content hash for a frozen result payload."""
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), default=str)
    return {"sha256": hashlib.sha256(canonical.encode("utf-8")).hexdigest(),
            "bytes": len(canonical.encode("utf-8"))}
