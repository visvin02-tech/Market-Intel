#!/usr/bin/env python3
"""Independent recomputation of the historical scorecard from derived forecasts.

This audit does not import model_proof.py or the forecasting engine. It verifies
ledger chronology, uniqueness, outcome pairing, overlap controls and recomputes
headline metrics from the derived forecast file. It is a computational audit,
not an external human or regulatory review.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
from statistics import NormalDist

import numpy as np
import pandas as pd




def independent_bootstrap(frame, loss_kind="brier", draws=4000, block_size=5, seed=20261217):
    """Independent null-centred date-cluster circular bootstrap; no model code imported."""
    dates = frame.forecast_origin.map(lambda x: str(x)[:10]).to_numpy()
    if loss_kind == "brier":
        truth = (frame.actual_return.to_numpy(dtype=float) > 0).astype(float)
        model_loss = (frame.probability_up.to_numpy(dtype=float) - truth) ** 2
        base_loss = (frame.benchmark_probability_up.to_numpy(dtype=float) - truth) ** 2
    elif loss_kind == "return_mse":
        model_loss = (frame.actual_return.to_numpy(dtype=float)
                      - frame.predicted_return.to_numpy(dtype=float)) ** 2
        base_loss = (frame.actual_return.to_numpy(dtype=float)
                     - frame.benchmark_predicted_return.to_numpy(dtype=float)) ** 2
    else:
        raise ValueError("loss_kind must be brier or return_mse")
    unique = sorted(set(dates))
    if len(unique) < 30:
        return {"status": "LOW_POWER_NOT_PROVEN", "date_clusters": len(unique),
                "loss_kind": loss_kind.upper()}
    date_diff = np.asarray([
        float(np.mean((base_loss - model_loss)[dates == day])) for day in unique
    ], dtype=float)
    observed = float(date_diff.mean())
    centered = date_diff - observed
    rng = np.random.default_rng(seed)
    n = len(date_diff)
    n_blocks = int(np.ceil(n / block_size))
    samples = np.empty(draws, dtype=float)
    for j in range(draws):
        starts = rng.integers(0, n, size=n_blocks)
        indices = np.concatenate([
            (start + np.arange(block_size)) % n for start in starts
        ])[:n]
        samples[j] = float(centered[indices].mean())
    ci = np.quantile(samples + observed, [.025, .975])
    p_one = float((1 + np.sum(samples >= observed)) / (draws + 1))
    p_two = float((1 + np.sum(np.abs(samples) >= abs(observed))) / (draws + 1))
    return {
        "status": "SCORED", "loss_kind": loss_kind.upper(), "date_clusters": n,
        "mean_loss_improvement": observed,
        "ci95": [float(ci[0]), float(ci[1])],
        "bootstrap_probability_positive": float(np.mean(samples + observed > 0)),
        "p_value_one_sided": p_one, "approx_two_sided_p": p_two,
        "block_size_dates": block_size, "draws": draws,
        "p_value_method": "NULL_CENTRED_DATE_CLUSTER_CIRCULAR_BOOTSTRAP_PLUS_ONE",
    }


def independent_power_plan(frame, horizon, benchmark, family_size, alpha, power, mde_relative):
    """Recompute planning inputs from ephemeral pre-holdout derived forecasts."""
    group = frame[(frame.horizon.astype(str) == str(horizon))
                  & (frame.benchmark == benchmark)].copy()
    if group.empty:
        return {"status": "NOT_TESTED_NO_DEVELOPMENT_FORECASTS"}
    group["forecast_date"] = group.forecast_origin.map(lambda x: str(x)[:10])
    truth = (group.actual_return.to_numpy(dtype=float) > 0).astype(float)
    group["model_loss"] = (group.probability_up.to_numpy(dtype=float) - truth) ** 2
    group["benchmark_loss"] = (group.benchmark_probability_up.to_numpy(dtype=float) - truth) ** 2
    group["loss_improvement"] = group.benchmark_loss - group.model_loss
    date = group.groupby("forecast_date", sort=True).agg(
        loss_improvement=("loss_improvement", "mean"),
        benchmark_loss=("benchmark_loss", "mean"),
    )
    values = date.loss_improvement.to_numpy(dtype=float)
    n_dates = len(values)
    if n_dates < 30:
        return {"status": "NOT_TESTED_INSUFFICIENT_DEVELOPMENT_DATE_CLUSTERS",
                "development_date_clusters": n_dates}
    sigma = float(np.std(values, ddof=1))
    baseline_brier = float(date.benchmark_loss.mean())
    minimum_effect = float(mde_relative * baseline_brier)
    centered = values - values.mean()
    gamma0 = float(np.dot(centered, centered) / n_dates)
    long_run = gamma0
    lag_max = min(20, max(0, int(horizon)-1), n_dates-1)
    for lag in range(1, lag_max+1):
        gamma = float(np.dot(centered[lag:], centered[:-lag]) / n_dates)
        weight = 1.0 - lag / (lag_max + 1.0)
        long_run += 2.0 * weight * gamma
    design_effect = max(1.0, long_run/gamma0) if gamma0 > 0 else 1.0
    if sigma <= 0 or minimum_effect <= 0:
        return {"status": "NOT_TESTED_DEGENERATE_DEVELOPMENT_VARIANCE",
                "development_date_clusters": n_dates}
    per_test_alpha = alpha / family_size
    z_alpha = NormalDist().inv_cdf(1 - per_test_alpha/2)
    z_power = NormalDist().inv_cdf(power)
    required = max(30, int(math.ceil(
        ((z_alpha + z_power) * sigma / minimum_effect) ** 2 * design_effect
    )))
    return {
        "status": "PLANNING_ONLY", "required_date_clusters": required,
        "sigma_loss_difference": sigma, "minimum_effect": minimum_effect,
        "alpha": alpha, "per_test_alpha_for_planning": per_test_alpha,
        "power": power, "family_size": family_size, "design_effect": design_effect,
        "development_date_clusters": n_dates, "benchmark_development_brier": baseline_brier,
        "mde_relative_loss": mde_relative,
    }


def independent_holm(p_values):
    ordered = sorted(enumerate([float(p) for p in p_values]), key=lambda x: x[1])
    adjusted = [1.0] * len(p_values)
    running = 0.0
    m = len(ordered)
    for rank, (idx, p_value) in enumerate(ordered):
        running = max(running, min(1.0, (m-rank) * p_value))
        adjusted[idx] = running
    return adjusted



def main():
    root = Path("artifacts/model-proof")
    rows_path = root / "derived_forecasts.csv"
    score_path = root / "scorecard.json"
    rows = pd.read_csv(rows_path)
    score = json.loads(score_path.read_text(encoding="utf-8"))
    errors = []
    required = {
        "forecast_id", "symbol", "horizon", "model", "benchmark",
        "forecast_origin", "feature_cutoff", "target_start", "target_end",
        "actual_return", "predicted_return", "probability_up",
        "benchmark_predicted_return", "benchmark_probability_up",
        "point_in_time_verified", "universe_frozen", "source_hash",
    }
    missing = sorted(required - set(rows.columns))
    if missing:
        errors.append({"error": "MISSING_COLUMNS", "columns": missing})
    forbidden = {"open", "high", "low", "close", "adj_close", "volume", "raw_ohlcv"}
    leaked = sorted(forbidden.intersection(rows.columns))
    if leaked:
        errors.append({"error": "RAW_MARKET_DATA_IN_DERIVED_ARTIFACT", "columns": leaked})
    if rows.forecast_id.duplicated().any():
        errors.append({"error": "DUPLICATE_FORECAST_IDS"})
    if not rows.point_in_time_verified.map(lambda x: str(x).lower() in ("true", "1")).all():
        errors.append({"error": "POINT_IN_TIME_ASSERTION_MISSING"})
    if not rows.universe_frozen.map(lambda x: str(x).lower() in ("true", "1")).all():
        errors.append({"error": "UNIVERSE_NOT_FROZEN"})
    for col in ("actual_return", "predicted_return", "probability_up",
                "benchmark_predicted_return", "benchmark_probability_up"):
        values = pd.to_numeric(rows[col], errors="coerce").to_numpy(dtype=float)
        if not np.isfinite(values).all():
            errors.append({"error": "NONFINITE_NUMERIC", "column": col})
    for col in ("probability_up", "benchmark_probability_up"):
        if not rows[col].between(0, 1).all():
            errors.append({"error": "INVALID_PROBABILITY", "column": col})

    for col in ("forecast_origin", "feature_cutoff", "target_start", "target_end"):
        rows[col + "_utc"] = pd.to_datetime(rows[col], utc=True, errors="coerce")
        if rows[col + "_utc"].isna().any():
            errors.append({"error": "INVALID_TIMESTAMP", "column": col})
    if not errors:
        if not (rows.feature_cutoff_utc <= rows.forecast_origin_utc).all():
            errors.append({"error": "FEATURE_CUTOFF_AFTER_ORIGIN"})
        if not (rows.forecast_origin_utc < rows.target_start_utc).all():
            errors.append({"error": "ORIGIN_NOT_BEFORE_TARGET"})
        if not (rows.target_start_utc <= rows.target_end_utc).all():
            errors.append({"error": "INVALID_TARGET_ORDER"})

    duplicate_key = ["symbol", "horizon", "forecast_origin", "target_start",
                     "target_end", "model", "benchmark"]
    if rows.duplicated(duplicate_key).any():
        errors.append({"error": "DUPLICATE_PAIRED_FORECAST_KEY"})
    target_key = ["symbol", "horizon", "forecast_origin", "target_start", "target_end"]
    actual_counts = rows.groupby(target_key).actual_return.nunique(dropna=False)
    if (actual_counts > 1).any():
        errors.append({"error": "INCONSISTENT_ACTUAL_OUTCOME"})

    overlap_errors = 0
    if not errors:
        unique_targets = rows.drop_duplicates(target_key)
        for (_, _), group in unique_targets.groupby(["symbol", "horizon"]):
            g = group.sort_values("target_start_utc")
            if len(g) > 1 and (g.target_start_utc.iloc[1:].to_numpy() < g.target_end_utc.iloc[:-1].to_numpy()).any():
                overlap_errors += 1
        if overlap_errors:
            errors.append({"error": "OVERLAPPING_TARGET_WINDOWS", "groups": overlap_errors})

    recomputed = {}
    if not errors:
        for horizon in sorted(rows.horizon.astype(str).unique(), key=int):
            recomputed[horizon] = {}
            for benchmark, group in rows[rows.horizon.astype(str).eq(horizon)].groupby("benchmark"):
                actual = group.actual_return.to_numpy(dtype=float)
                pred = group.predicted_return.to_numpy(dtype=float)
                prob = group.probability_up.to_numpy(dtype=float)
                base_pred = group.benchmark_predicted_return.to_numpy(dtype=float)
                base_prob = group.benchmark_probability_up.to_numpy(dtype=float)
                truth = (actual > 0).astype(float)
                recomputed[horizon][benchmark] = {
                    "n": int(len(group)),
                    "mae": float(np.mean(np.abs(actual - pred))),
                    "rmse": float(np.sqrt(np.mean((actual - pred) ** 2))),
                    "benchmark_mae": float(np.mean(np.abs(actual - base_pred))),
                    "benchmark_rmse": float(np.sqrt(np.mean((actual - base_pred) ** 2))),
                    "direction_accuracy": float(np.mean(((prob >= .5).astype(float)) == truth)),
                    "brier": float(np.mean((prob - truth) ** 2)),
                    "benchmark_brier": float(np.mean((base_prob - truth) ** 2)),
                    "brier_skill_vs_benchmark": float(1.0 - np.mean((prob-truth)**2) / np.mean((base_prob-truth)**2))
                        if np.mean((base_prob-truth)**2) > 0 else None,
                    "log_loss": float(-np.mean(truth*np.log(np.clip(prob,1e-12,1)) + (1-truth)*np.log(np.clip(1-prob,1e-12,1)))),
                    "benchmark_log_loss": float(-np.mean(truth*np.log(np.clip(base_prob,1e-12,1)) + (1-truth)*np.log(np.clip(1-base_prob,1e-12,1)))),
                    "log_loss_skill_vs_benchmark": float(1.0 - (
                        -np.mean(truth*np.log(np.clip(prob,1e-12,1)) + (1-truth)*np.log(np.clip(1-prob,1e-12,1)))
                    ) / (
                        -np.mean(truth*np.log(np.clip(base_prob,1e-12,1)) + (1-truth)*np.log(np.clip(1-base_prob,1e-12,1)))
                    )) if (
                        -np.mean(truth*np.log(np.clip(base_prob,1e-12,1)) + (1-truth)*np.log(np.clip(1-base_prob,1e-12,1)))
                    ) > 0 else None,
                }
                recorded = score["model_proof"].get(horizon, {}).get("model_vs_benchmark", {}).get(benchmark)
                if not recorded:
                    errors.append({"error": "SCORECARD_GROUP_MISSING", "horizon": horizon, "benchmark": benchmark})
                    continue
                for metric in ("n", "mae", "rmse", "benchmark_mae", "benchmark_rmse",
                               "direction_accuracy", "brier", "benchmark_brier",
                               "brier_skill_vs_benchmark", "log_loss", "benchmark_log_loss",
                               "log_loss_skill_vs_benchmark"):
                    if metric == "n":
                        equal = int(recorded.get(metric, -1)) == recomputed[horizon][benchmark][metric]
                    else:
                        equal = np.isclose(float(recorded.get(metric, np.nan)),
                                           recomputed[horizon][benchmark][metric],
                                           rtol=1e-8, atol=1e-10)
                    if not equal:
                        errors.append({"error": "METRIC_RECOMPUTE_MISMATCH",
                                       "horizon": horizon, "benchmark": benchmark,
                                       "metric": metric})

    # Independently recompute the date-cluster bootstrap, full Holm family and
    # development-only power plan. No import from model_proof.py or forecast engine.
    bootstrap_recomputed = {}
    family_keys = [(str(h), b) for h in score.get("horizons_sessions", [])
                   for b in ("ZERO_RETURN", "EXPANDING_HISTORICAL_MEAN", "MOMENTUM_20")]
    family_p = []
    for horizon, benchmark in family_keys:
        group = rows[(rows.horizon.astype(str) == horizon) & (rows.benchmark == benchmark)]
        boot = independent_bootstrap(group, loss_kind="brier") if not group.empty else {"status": "NOT_TESTED"}
        return_boot = independent_bootstrap(group, loss_kind="return_mse") if not group.empty else {"status": "NOT_TESTED"}
        bootstrap_recomputed[f"{horizon}:{benchmark}"] = boot
        if "return_bootstrap_recomputed" not in locals():
            return_bootstrap_recomputed = {}
        return_bootstrap_recomputed[f"{horizon}:{benchmark}"] = return_boot
        recorded = score.get("model_proof", {}).get(horizon, {}).get(
            "model_vs_benchmark", {}).get(benchmark)
        if recorded is not None:
            recorded_boot = recorded.get("date_cluster_bootstrap", {})
            if boot.get("status") != recorded_boot.get("status"):
                errors.append({"error": "DATE_BOOTSTRAP_STATUS_MISMATCH",
                               "horizon": horizon, "benchmark": benchmark})
            if boot.get("status") == "SCORED":
                for metric in ("date_clusters", "mean_loss_improvement",
                               "bootstrap_probability_positive", "p_value_one_sided",
                               "approx_two_sided_p", "block_size_dates", "draws"):
                    left, right = boot.get(metric), recorded_boot.get(metric)
                    equal = (int(left) == int(right)) if metric in ("date_clusters", "block_size_dates", "draws") else np.isclose(
                        float(left), float(right), rtol=1e-8, atol=1e-10
                    )
                    if not equal:
                        errors.append({"error": "DATE_BOOTSTRAP_RECOMPUTE_MISMATCH",
                                       "horizon": horizon, "benchmark": benchmark,
                                       "metric": metric})
                if not np.allclose(boot["ci95"], recorded_boot.get("ci95", []),
                                   rtol=1e-8, atol=1e-10):
                    errors.append({"error": "DATE_BOOTSTRAP_CI_MISMATCH",
                                   "horizon": horizon, "benchmark": benchmark})
        family_p.append(float(boot.get("approx_two_sided_p", 1.0))
                        if boot.get("status") == "SCORED" else 1.0)
    adjusted_family = independent_holm(family_p)
    holm_recomputed = {}
    for (horizon, benchmark), adjusted in zip(family_keys, adjusted_family):
        key = f"{horizon}:{benchmark}"
        holm_recomputed[key] = adjusted
        recorded = score.get("model_proof", {}).get(horizon, {}).get(
            "model_vs_benchmark", {}).get(benchmark)
        if recorded is not None and not np.isclose(
                float(recorded.get("holm_adjusted_p", np.nan)), adjusted,
                rtol=1e-8, atol=1e-10):
            errors.append({"error": "HOLM_RECOMPUTE_MISMATCH",
                           "horizon": horizon, "benchmark": benchmark})

    dev_path = Path("artifacts/model-proof-cache/development_forecasts.csv")
    power_recomputed = {}
    if not dev_path.exists():
        errors.append({"error": "DEVELOPMENT_FORECAST_CACHE_MISSING_FOR_POWER_AUDIT"})
    else:
        dev = pd.read_csv(dev_path)
        forbidden_dev = sorted({"open", "high", "low", "close", "adj_close", "volume"}.intersection(dev.columns))
        if forbidden_dev:
            errors.append({"error": "RAW_MARKET_DATA_IN_DEVELOPMENT_CACHE", "columns": forbidden_dev})
        if not dev.empty:
            dev["feature_cutoff_utc"] = pd.to_datetime(dev.feature_cutoff, utc=True, errors="coerce")
            dev["forecast_origin_utc"] = pd.to_datetime(dev.forecast_origin, utc=True, errors="coerce")
            dev["target_end_utc"] = pd.to_datetime(dev.target_end, utc=True, errors="coerce")
            holdout_ts = pd.Timestamp(score["holdout_period_start"], tz="UTC")
            if (dev.target_end_utc >= holdout_ts).any():
                errors.append({"error": "DEVELOPMENT_TARGET_REACHES_HOLDOUT"})
            if not (dev.feature_cutoff_utc <= dev.forecast_origin_utc).all():
                errors.append({"error": "DEVELOPMENT_FEATURE_CUTOFF_AFTER_ORIGIN"})
        acceptance = score.get("acceptance", {})
        family_size = int(acceptance.get("primary_power_family_size", len(family_keys)))
        alpha = float(acceptance.get("family_alpha", 0.05))
        power = float(acceptance.get("power_target", 0.80))
        mde_relative = float(acceptance.get("mde_relative_loss", 0.01))
        for horizon, benchmark in family_keys:
            key = f"{horizon}:{benchmark}"
            recomputed_plan = independent_power_plan(
                dev, horizon, benchmark, family_size, alpha, power, mde_relative
            ) if not dev.empty else {"status": "NOT_TESTED_NO_DEVELOPMENT_FORECASTS"}
            power_recomputed[key] = recomputed_plan
            recorded_plan = score.get("power_plans_by_horizon_benchmark", {}).get(key, {})
            if recomputed_plan.get("status") != recorded_plan.get("status"):
                errors.append({"error": "POWER_PLAN_STATUS_MISMATCH", "key": key})
            if recomputed_plan.get("required_date_clusters") is not None:
                for metric in ("required_date_clusters", "development_date_clusters",
                               "family_size", "power"):
                    if metric in ("required_date_clusters", "development_date_clusters", "family_size"):
                        equal = int(recomputed_plan[metric]) == int(recorded_plan.get(metric, -1))
                    else:
                        equal = np.isclose(float(recomputed_plan[metric]),
                                           float(recorded_plan.get(metric, np.nan)),
                                           rtol=1e-8, atol=1e-10)
                    if not equal:
                        errors.append({"error": "POWER_PLAN_RECOMPUTE_MISMATCH",
                                       "key": key, "metric": metric})
                for metric in ("sigma_loss_difference", "minimum_effect", "design_effect",
                               "benchmark_development_brier", "mde_relative_loss"):
                    if not np.isclose(float(recomputed_plan[metric]),
                                      float(recorded_plan.get(metric, np.nan)),
                                      rtol=1e-8, atol=1e-10):
                        errors.append({"error": "POWER_PLAN_RECOMPUTE_MISMATCH",
                                       "key": key, "metric": metric})
            recorded_group = score.get("model_proof", {}).get(horizon, {}).get(
                "model_vs_benchmark", {}).get(benchmark)
            if recorded_group is not None:
                sample_plan = recorded_group.get("sample_power_plan", {})
                n_obs = int(bootstrap_recomputed[key].get("date_clusters", 0))
                required_n = recomputed_plan.get("required_date_clusters")
                expected_power_status = ("PASS" if required_n is not None and n_obs >= required_n
                                          else ("LOW_POWER_NOT_PROVEN" if required_n is not None
                                                else recomputed_plan.get("status")))
                if sample_plan.get("status") != expected_power_status:
                    errors.append({"error": "OBSERVED_POWER_GATE_MISMATCH", "key": key})
                expected_supported = bool(
                    bootstrap_recomputed[key].get("status") == "SCORED"
                    and bootstrap_recomputed[key].get("ci95", [0])[0] > 0
                    and expected_power_status == "PASS"
                    and holm_recomputed[key] <= 0.05
                )
                if bool(recorded_group.get("statistically_supported")) != expected_supported:
                    errors.append({"error": "SUPERIORITY_FLAG_MISMATCH", "key": key})

    source_hashes = sorted(set(rows.source_hash.astype(str)))
    if len(source_hashes) != 1:
        errors.append({"error": "SOURCE_HASH_NOT_UNIFORM", "unique_hashes": len(source_hashes)})
    manifest = score.get("manifest", {})
    manifest_digest = __import__("hashlib").sha256(
        json.dumps(manifest, sort_keys=True, separators=(",", ":"), default=str).encode("utf-8")
    ).hexdigest()
    if manifest_digest != score.get("manifest_hash"):
        errors.append({"error": "SOURCE_MANIFEST_HASH_MISMATCH"})
    if len(source_hashes) == 1 and source_hashes[0] != manifest_digest:
        errors.append({"error": "FORECAST_SOURCE_HASH_DOES_NOT_MATCH_MANIFEST"})
    if score.get("status") != "EXPLORATORY_NOT_CERTIFIED":
        errors.append({"error": "SCORECARD_STATUS_MUST_REMAIN_EXPLORATORY"})
    if score.get("source_rights_status") != "PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED":
        errors.append({"error": "SOURCE_RIGHTS_STATUS_MISSING"})
    if "EXTERNAL_REVIEW_NOT_PERFORMED" not in score.get("acceptance", {}).get("independent_acceptance", ""):
        errors.append({"error": "EXTERNAL_REVIEW_LIMITATION_NOT_DECLARED"})

    result = {
        "status": "PASS_MECHANICAL_REPRODUCIBILITY" if not errors else "FAIL",
        "audit_type": "INDEPENDENT_COMPUTATIONAL_RECOMPUTATION",
        "external_human_review": "NOT_PERFORMED",
        "rows_checked": int(len(rows)),
        "groups_recomputed": sum(len(v) for v in recomputed.values()),
        "source_hash": source_hashes[0] if len(source_hashes) == 1 else None,
        "recomputed_metrics": recomputed,
        "bootstrap_groups_recomputed": len(bootstrap_recomputed),
        "holm_tests_recomputed": len(holm_recomputed),
        "power_plans_recomputed": len(power_recomputed),
        "recomputed_date_cluster_bootstrap": bootstrap_recomputed,
        "recomputed_return_mse_bootstrap": return_bootstrap_recomputed,
        "recomputed_holm_adjusted_p": holm_recomputed,
        "recomputed_power_plans": power_recomputed,
        "errors": errors,
        "not_a_model_accuracy_certificate": True,
    }
    (root / "independent_audit.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps({
        "status": result["status"], "rows_checked": result["rows_checked"],
        "groups_recomputed": result["groups_recomputed"], "error_count": len(errors),
    }, sort_keys=True))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
