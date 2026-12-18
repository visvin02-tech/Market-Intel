#!/usr/bin/env python3
"""Point-in-time historical MarketIntel tournament on TejHQ's adjusted NSE data.

Private personal research only. Raw parquet is downloaded to the ephemeral runner
and never included in artifacts. Only derived forecast rows, metrics and hashes
are retained. Exchange-level reuse rights remain unconfirmed.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
from datetime import datetime, time, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd
from huggingface_hub import HfApi, hf_hub_download
from scipy.stats import norm
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.metrics import balanced_accuracy_score, matthews_corrcoef
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
ENGINE_SOURCE = Path(os.getenv("FORECAST_ENGINE_SOURCE", "/tmp/forecast_engine_src"))
sys.path.insert(0, str(ENGINE_SOURCE))
import forecast_api
from model_proof import (date_cluster_block_bootstrap as date_cluster_block_bootstrap_core,
                        evaluate_tournament, validate_forecast_ledger, required_date_clusters)

REPO_ID = "tejhq/indian-markets"
TERMS_URL = "https://tejhq.dev/data-terms"
CARD_URL = "https://huggingface.co/datasets/tejhq/indian-markets"
EXCHANGE_TERMS_STATUS = "PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED"
TZ = ZoneInfo("Asia/Kolkata")
HORIZONS = (1, 5, 21, 63, 126, 252)
HOLDOUT_START = "2022-01-01"
DEVELOPMENT_START = "2014-01-01"
MDE_RELATIVE_LOSS = 0.01
POWER_TARGET = 0.80
FAMILY_ALPHA = 0.05
PRIMARY_FAMILY_SIZE = len(HORIZONS) * 3
COHORT_RANK = 50
REFIT_BLOCK = 63
COST_SENSITIVITY_BPS = (20, 40, 60)
UNADJUSTED_ACTION_TYPES = {"rights", "buyback", "demerger", "merger", "other"}


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def digest_json(value) -> str:
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def ist_stamp(day, hour, minute):
    return datetime.combine(pd.Timestamp(day).date(), time(hour, minute), tzinfo=TZ).isoformat()


def download_dataset(revision: str, root: Path):
    hashes, frames = {}, []
    for year in range(2010, 2027):
        name = f"prices_adjusted/nse_{year}.parquet"
        path = hf_hub_download(
            repo_id=REPO_ID, repo_type="dataset", filename=name,
            revision=revision, cache_dir=str(root / "hf_cache"),
        )
        hashes[name] = sha256_file(path)
        frame = pd.read_parquet(path)
        required = {"date", "symbol", "series", "open", "high", "low",
                    "close", "volume", "adj_factor_cumulative", "adj_close"}
        if not required.issubset(frame.columns):
            raise ValueError(f"{name}: adjusted price schema incomplete")
        frames.append(frame)
    universe_name = "universe/nse_liquid.parquet"
    universe_path = hf_hub_download(
        repo_id=REPO_ID, repo_type="dataset", filename=universe_name,
        revision=revision, cache_dir=str(root / "hf_cache"),
    )
    hashes[universe_name] = sha256_file(universe_path)
    universe = pd.read_parquet(universe_path)
    required_u = {"rebalance_date", "valid_to", "rank", "symbol"}
    if not required_u.issubset(universe.columns):
        raise ValueError("Point-in-time universe schema incomplete")
    action_frames = []
    for year in range(2010, 2027):
        name = f"actions/nse_{year}.parquet"
        path = hf_hub_download(
            repo_id=REPO_ID, repo_type="dataset", filename=name,
            revision=revision, cache_dir=str(root / "hf_cache"),
        )
        hashes[name] = sha256_file(path)
        action_frames.append(pd.read_parquet(path))
    prices = pd.concat(frames, ignore_index=True)
    actions = pd.concat(action_frames, ignore_index=True)
    return prices, universe, actions, hashes


def select_frozen_cohort(universe: pd.DataFrame):
    u = universe.copy()
    u["rebalance_date"] = pd.to_datetime(u.rebalance_date, errors="coerce")
    u["valid_to"] = pd.to_datetime(u.valid_to, errors="coerce")
    u["rank"] = pd.to_numeric(u["rank"], errors="coerce")
    first = u[u.rebalance_date >= pd.Timestamp(HOLDOUT_START)].rebalance_date.min()
    if pd.isna(first):
        raise ValueError("No point-in-time universe rebalance found after holdout start")
    cohort = u[(u.rebalance_date == first) & (u["rank"] <= COHORT_RANK)].copy()
    symbols = sorted(set(cohort.symbol.astype(str)))
    if len(symbols) < 20:
        raise ValueError(f"Frozen cohort too small: {len(symbols)} symbols")
    return symbols, first.date().isoformat(), cohort


def prepare_prices(prices, symbols):
    p = prices[prices.symbol.astype(str).isin(symbols)].copy()
    if "series" in p:
        p = p[p.series.astype(str).eq("EQ")]
    p["date"] = pd.to_datetime(p.date, errors="coerce")
    for col in ("open", "high", "low", "close", "volume",
                "adj_factor_cumulative", "adj_close"):
        p[col] = pd.to_numeric(p[col], errors="coerce")
    p = p.dropna(subset=["date", "symbol", "high", "low", "volume",
                         "adj_factor_cumulative", "adj_close"])
    p["model_close"] = p.adj_close
    p["model_high"] = p.high * p.adj_factor_cumulative
    p["model_low"] = p.low * p.adj_factor_cumulative
    return p.sort_values(["symbol", "date"]).drop_duplicates(["symbol", "date"], keep="last")


def unadjusted_action_map(actions):
    if actions.empty:
        return {}
    a = actions.copy()
    a["ex_date"] = pd.to_datetime(a.ex_date, errors="coerce")
    a["type"] = a.type.astype(str).str.lower()
    a = a[a.type.isin(UNADJUSTED_ACTION_TYPES)].dropna(subset=["ex_date"])
    result = {}
    for symbol, group in a.groupby("symbol"):
        result[str(symbol)] = sorted(group.ex_date.dt.date.tolist())
    return result


def action_in_window(action_map, symbol, start_day, end_day):
    return any(start_day < day <= end_day for day in action_map.get(symbol, []))


def fit_model(train, features):
    clf = make_pipeline(
        SimpleImputer(strategy="median"), StandardScaler(),
        LogisticRegression(max_iter=1500, class_weight="balanced", random_state=17),
    )
    reg = make_pipeline(
        SimpleImputer(strategy="median"), StandardScaler(), Ridge(alpha=10.0),
    )
    clf.fit(train[features], train.target_up)
    reg.fit(train[features], train.forward_return)
    return clf, reg


def forecast_symbol(symbol, raw, action_map, source_hash,
                    evaluation_start=HOLDOUT_START, evaluation_end=None):
    frame = raw.sort_values("date").reset_index(drop=True).copy()
    model_input = pd.DataFrame({
        "close": frame.model_close.astype(float),
        "high": frame.model_high.astype(float),
        "low": frame.model_low.astype(float),
        "volume": frame.volume.astype(float),
    })
    features_frame = forecast_api.features(model_input)
    features = forecast_api.FEATURES
    output_rows, excluded = [], {"unadjusted_action": 0, "insufficient_train": 0, "invalid_fold": 0}
    evaluation_start_index = int(np.searchsorted(frame.date.values, np.datetime64(evaluation_start)))
    evaluation_end_index = (len(frame) if evaluation_end is None else
                            int(np.searchsorted(frame.date.values, np.datetime64(evaluation_end))))
    target_boundary_index = (len(frame) if evaluation_end is None else evaluation_end_index)
    for horizon in HORIZONS:
        features_frame["forward_return"] = (
            features_frame.close.shift(-horizon) / features_frame.close - 1.0
        )
        features_frame["target_up"] = (features_frame.forward_return > 0).astype(int)
        next_origin = evaluation_start_index
        last_valid_end = min(evaluation_end_index, len(frame) - horizon)
        for fold_start in range(evaluation_start_index, max(evaluation_start_index, last_valid_end), REFIT_BLOCK):
            fold_end = min(fold_start + REFIT_BLOCK, last_valid_end)
            train_end = fold_start - horizon
            if train_end <= 0:
                continue
            train = features_frame.iloc[:train_end].dropna(
                subset=features + ["forward_return", "target_up"]
            )
            if len(train) < 625 or train.target_up.nunique() < 2:
                excluded["insufficient_train"] += 1
                continue
            candidates = list(range(max(fold_start, next_origin), fold_end, horizon))
            candidates = [i for i in candidates if i + horizon < target_boundary_index]
            if not candidates:
                continue
            try:
                clf, reg = fit_model(train, features)
            except Exception:
                excluded["invalid_fold"] += 1
                continue
            base_prob = float(train.target_up.mean())
            base_return = float(train.forward_return.mean())
            for i in candidates:
                origin_day = frame.date.iloc[i].date()
                target_start_day = frame.date.iloc[i + 1].date()
                target_end_day = frame.date.iloc[i + horizon].date()
                if action_in_window(action_map, symbol, origin_day, target_end_day):
                    excluded["unadjusted_action"] += 1
                    next_origin = i + horizon
                    continue
                test = features_frame.iloc[[i]]
                if test[features].isna().any(axis=None):
                    next_origin = i + horizon
                    continue
                p = float(clf.predict_proba(test[features])[0, list(clf.classes_).index(1)])
                predicted = float(reg.predict(test[features])[0])
                actual = float(
                    frame.model_close.iloc[i + horizon] / frame.model_close.iloc[i] - 1.0
                )
                if not all(np.isfinite(x) for x in (p, predicted, actual)) or not 0 <= p <= 1:
                    next_origin = i + horizon
                    continue
                momentum = float(features_frame.ret_20.iloc[i])
                momentum_up = momentum > 0
                cond = train[train.ret_20 > 0] if momentum_up else train[train.ret_20 <= 0]
                momentum_pred = float(cond.forward_return.mean()) if len(cond) >= 20 else base_return
                momentum_prob = float(cond.target_up.mean()) if len(cond) >= 20 else base_prob
                origin_ts = ist_stamp(target_start_day, 8, 30)
                feature_cutoff = ist_stamp(origin_day, 15, 30)
                target_start = ist_stamp(target_start_day, 9, 15)
                target_end = ist_stamp(target_end_day, 15, 30)
                for benchmark, bpred, bprob in (
                    ("ZERO_RETURN", 0.0, 0.5),
                    ("EXPANDING_HISTORICAL_MEAN", base_return, base_prob),
                    ("MOMENTUM_20", momentum_pred, momentum_prob),
                ):
                    fid = digest_json({
                        "symbol": symbol, "horizon": horizon, "origin": origin_ts,
                        "model": "MarketIntel_v0.4.0_LogisticProbability_RidgeReturn_AdjustedOHLC", "benchmark": benchmark,
                    })
                    output_rows.append({
                        "forecast_id": fid, "symbol": symbol, "sector": "UNCLASSIFIED",
                        "horizon": str(horizon), "model": "MarketIntel_v0.4.0_LogisticProbability_RidgeReturn_AdjustedOHLC",
                        "benchmark": benchmark, "forecast_origin": origin_ts,
                        "target_start": target_start, "target_end": target_end,
                        "feature_cutoff": feature_cutoff, "actual_return": actual,
                        "predicted_return": predicted, "probability_up": p,
                        "benchmark_predicted_return": bpred,
                        "benchmark_probability_up": bprob,
                        "point_in_time_verified": True, "universe_frozen": True,
                        "source_hash": source_hash,
                        # MASE denominator: in-sample MAE of the zero-return
                        # naive forecast for this horizon (not differences between
                        # overlapping forward-return labels).
                        "mase_scale": float(np.mean(np.abs(train.forward_return.to_numpy())))
                            if len(train) > 1 else None,
                        "train_rows": int(len(train)),
                        "origin_date": origin_day.isoformat(),
                        "target_date": target_end_day.isoformat(),
                    })
                next_origin = i + horizon
    return output_rows, excluded


def date_cluster_bootstrap(rows, loss_kind="brier", draws=4000, block_size=5, seed=20261217):
    """Score paired Brier or return-MSE loss improvement by forecast-date cluster."""
    frame = pd.DataFrame(rows)
    if frame.empty:
        return {"status": "INSUFFICIENT_SAMPLE"}
    dates = frame.forecast_origin.map(lambda x: str(x)[:10]).tolist()
    if loss_kind == "brier":
        truth = (frame.actual_return.to_numpy(dtype=float) > 0).astype(float)
        model_loss = (frame.probability_up.to_numpy(dtype=float) - truth) ** 2
        base_loss = (frame.benchmark_probability_up.to_numpy(dtype=float) - truth) ** 2
    elif loss_kind == "return_mse":
        model_loss = ((frame.actual_return - frame.predicted_return) ** 2).to_numpy(dtype=float)
        base_loss = ((frame.actual_return - frame.benchmark_predicted_return) ** 2).to_numpy(dtype=float)
    else:
        raise ValueError("loss_kind must be brier or return_mse")
    result = date_cluster_block_bootstrap_core(
        dates, model_loss, base_loss, block_size=block_size, draws=draws, seed=seed
    )
    if result.get("status") != "SCORED":
        return {"status": result.get("status", "NOT_SCORED"),
                "date_clusters": result.get("n_date_clusters", 0),
                "loss_kind": loss_kind.upper()}
    return {
        "status": "SCORED",
        "loss_kind": loss_kind.upper(),
        "date_clusters": result["n_date_clusters"],
        "mean_loss_improvement": result["mean_loss_improvement"],
        "ci95": result["ci95"],
        "bootstrap_probability_positive": result["bootstrap_probability_positive"],
        "p_value_one_sided": result["p_value_one_sided"],
        "approx_two_sided_p": result["approx_two_sided_p"],
        "block_size_dates": result["block_size_dates"],
        "draws": result["draws"],
        "p_value_method": "NULL_CENTRED_DATE_CLUSTER_CIRCULAR_BOOTSTRAP_PLUS_ONE",
    }


def development_power_plans(development_rows):
    """Estimate paired-loss variance and serial dependence using pre-holdout forecasts only."""
    frame = pd.DataFrame(development_rows)
    plans = {}
    for horizon in HORIZONS:
        for benchmark in ("ZERO_RETURN", "EXPANDING_HISTORICAL_MEAN", "MOMENTUM_20"):
            key = f"{horizon}:{benchmark}"
            if frame.empty:
                group = frame
            else:
                group = frame[(frame.horizon.astype(str) == str(horizon))
                              & (frame.benchmark == benchmark)].copy()
            if group.empty:
                plans[key] = {"status": "NOT_TESTED_NO_DEVELOPMENT_FORECASTS"}
                continue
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
                plans[key] = {
                    "status": "NOT_TESTED_INSUFFICIENT_DEVELOPMENT_DATE_CLUSTERS",
                    "development_date_clusters": n_dates,
                    "development_period": [DEVELOPMENT_START, HOLDOUT_START],
                    "mde_relative_loss": MDE_RELATIVE_LOSS,
                    "family_size": PRIMARY_FAMILY_SIZE,
                }
                continue
            sigma = float(np.std(values, ddof=1))
            baseline_brier = float(date.benchmark_loss.mean())
            minimum_effect = float(MDE_RELATIVE_LOSS * baseline_brier)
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
                plans[key] = {
                    "status": "NOT_TESTED_DEGENERATE_DEVELOPMENT_VARIANCE",
                    "development_date_clusters": n_dates,
                }
                continue
            plan = required_date_clusters(
                sigma_loss_difference=sigma,
                minimum_effect=minimum_effect,
                alpha=FAMILY_ALPHA,
                power=POWER_TARGET,
                family_size=PRIMARY_FAMILY_SIZE,
                design_effect=design_effect,
            )
            plans[key] = {
                **plan,
                "development_date_clusters": n_dates,
                "development_period": [DEVELOPMENT_START, HOLDOUT_START],
                "benchmark_development_brier": baseline_brier,
                "mde_relative_loss": MDE_RELATIVE_LOSS,
                "design_effect_estimation": "Newey-West/Bartlett long-run variance ratio, floored at 1",
            }
    return plans


def holm_adjust(items):
    """Holm correction across the complete predeclared family; untestable p-values are 1."""
    valid = [(key, float(value.get("approx_two_sided_p", 1.0))
              if value.get("status") == "SCORED" else 1.0)
             for key, value in items.items()]
    ordered = sorted(valid, key=lambda x: x[1])
    m = len(ordered)
    adjusted, running = {}, 0.0
    for rank, (key, p) in enumerate(ordered):
        value = min(1.0, (m-rank) * p)
        running = max(running, value)
        adjusted[key] = running
    return adjusted


def build_scorecard(rows, ledger_validation, tournament_evaluation, manifest, cohort_date, symbols, excluded, power_plans):
    score = {}
    tests = {f"{h}:{b}": {"status": "NOT_TESTED"}
             for h in HORIZONS
             for b in ("ZERO_RETURN", "EXPANDING_HISTORICAL_MEAN", "MOMENTUM_20")}
    for horizon in HORIZONS:
        horizon_rows = [r for r in rows if r["horizon"] == str(horizon)]
        score[str(horizon)] = {
            "n_forecasts": len({r["forecast_id"] for r in horizon_rows}),
            "symbols": len({r["symbol"] for r in horizon_rows}),
            "model_vs_benchmark": {},
        }
        for benchmark in ("ZERO_RETURN", "EXPANDING_HISTORICAL_MEAN", "MOMENTUM_20"):
            group = [r for r in horizon_rows if r["benchmark"] == benchmark]
            if not group:
                continue
            actual = np.asarray([r["actual_return"] for r in group], dtype=float)
            pred = np.asarray([r["predicted_return"] for r in group], dtype=float)
            prob = np.asarray([r["probability_up"] for r in group], dtype=float)
            base_pred = np.asarray([r["benchmark_predicted_return"] for r in group], dtype=float)
            base_prob = np.asarray([r["benchmark_probability_up"] for r in group], dtype=float)
            direction = (prob >= 0.5).astype(int)
            truth = (actual > 0).astype(int)
            mase_scale = np.asarray([r["mase_scale"] for r in group if r["mase_scale"] is not None], dtype=float)
            mase = float(np.mean(np.abs(actual - pred)) / np.mean(mase_scale)) if len(mase_scale) else None
            result = {
                "n": len(group),
                "mae": float(np.mean(np.abs(actual - pred))),
                "rmse": float(np.sqrt(np.mean((actual - pred) ** 2))),
                "benchmark_mae": float(np.mean(np.abs(actual - base_pred))),
                "benchmark_rmse": float(np.sqrt(np.mean((actual - base_pred) ** 2))),
                "direction_accuracy": float(np.mean(direction == truth)),
                "balanced_accuracy": float(balanced_accuracy_score(truth, direction)) if len(np.unique(truth)) > 1 else None,
                "mcc": float(matthews_corrcoef(truth, direction)) if len(np.unique(truth)) > 1 else None,
                "brier": float(np.mean((prob - truth) ** 2)),
                "benchmark_brier": float(np.mean((base_prob - truth) ** 2)),
                "brier_skill_vs_benchmark": float(1.0 - np.mean((prob-truth)**2) / np.mean((base_prob-truth)**2))
                    if np.mean((base_prob-truth)**2) > 0 else None,
                "log_loss": float(-np.mean(truth*np.log(np.clip(prob,1e-12,1)) + (1-truth)*np.log(np.clip(1-prob,1e-12,1)))),
                "benchmark_log_loss": float(-np.mean(truth*np.log(np.clip(base_prob,1e-12,1)) + (1-truth)*np.log(np.clip(1-base_prob,1e-12,1)))),
                "calibration_bins": [
                    {"lower": float(lo), "count": int(((prob >= lo) & (prob < lo + .1)).sum()),
                     "mean_probability": float(prob[(prob >= lo) & (prob < lo + .1)].mean()),
                     "observed_frequency": float(truth[(prob >= lo) & (prob < lo + .1)].mean())}
                    for lo in np.arange(0, 1, .1) if ((prob >= lo) & (prob < lo + .1)).sum() >= 10
                ],
                "log_loss_skill_vs_benchmark": float(1.0 - (
                    -np.mean(truth*np.log(np.clip(prob,1e-12,1)) + (1-truth)*np.log(np.clip(1-prob,1e-12,1)))
                ) / (
                    -np.mean(truth*np.log(np.clip(base_prob,1e-12,1)) + (1-truth)*np.log(np.clip(1-base_prob,1e-12,1)))
                )) if (
                    -np.mean(truth*np.log(np.clip(base_prob,1e-12,1)) + (1-truth)*np.log(np.clip(1-base_prob,1e-12,1)))
                ) > 0 else None,
                "ece_10_bins": float(sum(
                    ((prob >= lo) & (prob < lo + .1)).sum() * abs(
                        float(prob[(prob >= lo) & (prob < lo + .1)].mean()) -
                        float(truth[(prob >= lo) & (prob < lo + .1)].mean())
                    ) for lo in np.arange(0, 1, .1) if ((prob >= lo) & (prob < lo + .1)).sum() >= 10
                ) / max(1, sum(((prob >= lo) & (prob < lo + .1)).sum() for lo in np.arange(0, 1, .1) if ((prob >= lo) & (prob < lo + .1)).sum() >= 10))),
                "mase": mase,
                "cost_sensitivity": {},
            }
            for bps in COST_SENSITIVITY_BPS:
                cost = bps / 10000.0
                position = (prob >= 0.55).astype(float)
                net = position * actual - position * cost
                result["cost_sensitivity"][str(bps)] = {
                    "mean_net_return_per_forecast": float(net.mean()),
                    "active_fraction": float(position.mean()),
                    "not_a_full_portfolio_backtest": True,
                }
            brier_boot = date_cluster_bootstrap(group, loss_kind="brier")
            return_boot = date_cluster_bootstrap(group, loss_kind="return_mse")
            result["brier_date_cluster_bootstrap"] = brier_boot
            result["date_cluster_bootstrap"] = brier_boot
            result["return_mse_date_cluster_bootstrap"] = return_boot
            test_key = f"{horizon}:{benchmark}"
            tests[test_key] = brier_boot
            plan = power_plans.get(test_key, {"status": "NOT_TESTED_MISSING_POWER_PLAN"})
            # `group` is a list of forecast dictionaries, not a DataFrame.
            # Keep the fallback date-cluster count on the same row representation
            # so low-power groups can be reported instead of aborting scorecard build.
            observed_dates = int(brier_boot.get(
                "date_clusters",
                len({str(row["forecast_origin"])[:10] for row in group}),
            ))
            power_ok = (plan.get("required_date_clusters") is not None
                        and observed_dates >= int(plan["required_date_clusters"]))
            result["sample_power_plan"] = {
                **plan,
                "observed_date_clusters": observed_dates,
                "status": ("PASS" if power_ok else
                           ("LOW_POWER_NOT_PROVEN" if plan.get("required_date_clusters") is not None
                            else plan.get("status", "NOT_TESTED"))),
            }
            score[str(horizon)]["model_vs_benchmark"][benchmark] = result
    adjusted = holm_adjust(tests)
    for horizon in score:
        for benchmark, result in score[horizon]["model_vs_benchmark"].items():
            key = f"{horizon}:{benchmark}"
            result["holm_adjusted_p"] = adjusted.get(key)
            result["statistically_supported"] = bool(
                result["brier_date_cluster_bootstrap"].get("status") == "SCORED"
                and result["brier_date_cluster_bootstrap"]["ci95"][0] > 0
                and result.get("sample_power_plan", {}).get("status") == "PASS"
                and adjusted.get(key, 1.0) <= 0.05
            )
    return {
        "status": "EXPLORATORY_NOT_CERTIFIED",
        "source": REPO_ID,
        "source_card": CARD_URL,
        "source_terms": TERMS_URL,
        "source_terms_updated": "2026-11-26",
        "source_rights_status": EXCHANGE_TERMS_STATUS,
        "dataset_revision": manifest["dataset_revision"],
        "manifest_hash": digest_json(manifest),
        "holdout_period_start": HOLDOUT_START,
        "data_availability_assumption": "EOD bar treated as available at 08:30 IST on the next session; source does not provide per-row publication timestamps.",
        "frozen_cohort_date": cohort_date,
        "frozen_cohort_size": len(symbols),
        "frozen_cohort_symbols": symbols,
        "horizons_sessions": list(HORIZONS),
        "refit_block_sessions": REFIT_BLOCK,
        "development_period_for_power_planning": [DEVELOPMENT_START, HOLDOUT_START],
        "power_plans_by_horizon_benchmark": power_plans,
        "cost_sensitivity_bps": list(COST_SENSITIVITY_BPS),
        "mase_definition": "MAE divided by the training-only mean absolute forward return, equivalent to the zero-return naive forecast MAE for the same horizon.",
        "excluded_observations": excluded,
        "sector_validation": "NOT_TESTED: source cohort does not include a verified sector classification.",
        "index_benchmark": "NOT_TESTED: this source does not publish official index levels; a stock buy-and-hold portfolio baseline is also NOT_TESTED.",
        "portfolio_simulation": "NOT_TESTED: no buy-and-hold portfolio or model portfolio simulation; per-forecast cost sensitivities do not measure position sizing, liquidity, turnover, drawdown, taxes or execution.",
        "model_proof": score,
        "ledger_validation": ledger_validation,
        "tournament_evaluation": tournament_evaluation,
        "acceptance": {
            "historical_forecast_skill": "REVIEW_REQUIRED",
            "historical_holdout": "EXPLORATORY_ONLY_PREVIOUSLY_INSPECTED_NOT_UNTOUCHED_CONFIRMATORY",
            "primary_power_family_size": PRIMARY_FAMILY_SIZE,
            "power_target": POWER_TARGET,
            "family_alpha": FAMILY_ALPHA,
            "mde_relative_loss": MDE_RELATIVE_LOSS,
            "statistical_edge": "PROBABILITY_HEAD_PASS_ONLY_IF_BRIER_DATE_CLUSTER_CI_HOLM_AND_PREHOLDOUT_POWER_PLAN_ALL_PASS",
            "exchange_data_rights": "BLOCKED_FOR_PRODUCT_USE",
            "prospective_shadow": "SEPARATE_LEDGER_STARTED",
            "independent_acceptance": "COMPUTATIONAL_REPRODUCTION_ONLY; EXTERNAL_REVIEW_NOT_PERFORMED",
        },
        "limitations": [
            "TejHQ terms permit personal use; TejHQ states it has no exchange licence and cannot grant rights on NSE/BSE's behalf.",
            "Only adjusted close is supplied; high and low are adjusted with the published cumulative factor; volume remains raw.",
            "Rights, buybacks, demergers, mergers and unclassified action windows are excluded from scoring.",
            "The frozen cohort is the top 50 by trailing turnover at the first rebalance on/after 2022-01-01; it is not a full historical market universe.",
            "The equal-weight cohort is not an official market index.",
            "The 2022+ historical evaluation has already been inspected in earlier programme runs; it is exploratory and not an untouched confirmatory holdout.",
            "The 1% relative Brier-loss minimum-effect threshold is a provisional planning parameter; report 0.5%, 1% and 2% sensitivity and freeze the final value before a genuinely untouched holdout.",
            "Ridge return-regression RMSE is a research-only auxiliary head; the deployed forecast API's direct output is LogisticRegression probability_up. Probability superiority is therefore the primary endpoint; return-MSE diagnostics are secondary.",
            "The declared 18-test family covers six horizons by three benchmarks in this run; it does not reconstruct every model/feature experiment previously attempted by the researcher.",
            "A positive historical result is not proof of future profitability or permission to trade.",
        ],
    }


def main():
    out = Path("artifacts/model-proof")
    out.mkdir(parents=True, exist_ok=True)
    cache = Path("artifacts/model-proof-cache")
    cache.mkdir(parents=True, exist_ok=True)
    requested_revision = os.getenv("TEJHQ_DATASET_REVISION", "").strip()
    if requested_revision:
        if len(requested_revision) != 40 or any(c not in "0123456789abcdefABCDEF" for c in requested_revision):
            raise ValueError("TEJHQ_DATASET_REVISION must be an exact 40-character dataset commit SHA")
        info = HfApi().dataset_info(REPO_ID, revision=requested_revision)
        revision = info.sha
        if revision.lower() != requested_revision.lower():
            raise RuntimeError("Resolved TejHQ dataset revision does not match the requested immutable commit SHA")
    else:
        info = HfApi().dataset_info(REPO_ID, revision="main")
        revision = info.sha
    prices, universe, actions, hashes = download_dataset(revision, cache)
    symbols, cohort_date, cohort = select_frozen_cohort(universe)
    prepared = prepare_prices(prices, symbols)
    action_map = unadjusted_action_map(actions)
    manifest = {
        "dataset_id": REPO_ID, "dataset_revision": revision,
        "source_card": CARD_URL, "terms_url": TERMS_URL,
        "terms_revision_date": "2026-11-26",
        "data_use_scope": "PERSONAL_RESEARCH_ONLY",
        "product_cleared": False,
        "exchange_level_reuse_rights": "UNCONFIRMED",
        "raw_data_policy": "EPHEMERAL_RUNNER_ONLY_DELETE_BEFORE_ARTIFACT_UPLOAD",
        "file_hashes": hashes,
        "downloaded_at_utc": datetime.now(timezone.utc).isoformat(),
        "raw_market_data_persisted_in_artifact": False,
        "price_adjustment": "adj_close and adj_factor_cumulative; high/low multiplied by cumulative factor; raw volume retained",
    }
    source_hash = digest_json(manifest)
    all_rows, development_rows, excluded = [], [], {}
    for symbol in symbols:
        raw = prepared[prepared.symbol.astype(str).eq(symbol)].copy()
        if len(raw) < 1000:
            excluded[symbol] = {"status": "INSUFFICIENT_HISTORY", "bars": len(raw)}
            continue
        dev_rows, dev_counts = forecast_symbol(
            symbol, raw, action_map, source_hash,
            evaluation_start=DEVELOPMENT_START, evaluation_end=HOLDOUT_START,
        )
        development_rows.extend(dev_rows)
        rows, counts = forecast_symbol(
            symbol, raw, action_map, source_hash,
            evaluation_start=HOLDOUT_START, evaluation_end=None,
        )
        all_rows.extend(rows)
        excluded[symbol] = {"holdout": counts, "development_power": dev_counts}
    if not all_rows:
        raise RuntimeError("No eligible out-of-sample forecasts were produced")
    ledger_validation = validate_forecast_ledger(all_rows)
    if ledger_validation["status"] != "VALID":
        raise RuntimeError(f"Forecast ledger failed validation: {ledger_validation['errors'][:10]}")
    evaluator = evaluate_tournament(all_rows, min_rows=100, round_trip_cost_bps=40.0)
    power_plans = development_power_plans(development_rows)
    pd.DataFrame(development_rows).to_csv(cache / "development_forecasts.csv", index=False)
    scorecard = build_scorecard(
        all_rows, ledger_validation, evaluator, manifest, cohort_date, symbols, excluded, power_plans
    )
    del development_rows
    scorecard["manifest"] = manifest
    (out / "scorecard.json").write_text(json.dumps(scorecard, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    pd.DataFrame(all_rows).to_csv(out / "derived_forecasts.csv", index=False)
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": scorecard["status"], "symbols_in_cohort": len(symbols),
        "symbols_scored": len({r["symbol"] for r in all_rows}),
        "forecast_rows": len(all_rows), "horizons": list(HORIZONS),
        "dataset_revision": revision, "manifest_hash": scorecard["manifest_hash"],
        "output": str(out),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
