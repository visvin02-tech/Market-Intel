#!/usr/bin/env python3
"""Score prospective probability challengers on matured shadow settlements only.

No model is selected or promoted here. Results are a research screen until a
predeclared development-only power plan and a fresh confirmatory sample exist.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

HORIZONS = (1, 5, 21, 60, 126, 252)
CANDIDATES = (
    "unweighted_logistic", "balanced_logistic",
    "balanced_prior_corrected", "hist_gradient_boosting",
)
BENCHMARKS = ("ZERO_RETURN_50PCT", "EXPANDING_TRAINING_BASE_RATE")
DRAWS = 4000


def holm_adjust(p_values):
    order = sorted(range(len(p_values)), key=lambda i: p_values[i])
    adjusted = [1.0] * len(p_values)
    running = 0.0
    for rank, index in enumerate(order):
        running = max(running, min(1.0, (len(order) - rank) * float(p_values[index])))
        adjusted[index] = running
    return adjusted


def date_block_bootstrap(date_differences, block_size, draws=DRAWS, seed=20261220):
    values = np.asarray(date_differences, dtype=float)
    n = len(values)
    if n < 30:
        return {"status": "LOW_POWER_NOT_PROVEN", "date_clusters": n}
    observed = float(values.mean())
    centered = values - observed
    rng = np.random.default_rng(seed)
    blocks = int(np.ceil(n / block_size))
    samples = np.empty(draws, dtype=float)
    for i in range(draws):
        starts = rng.integers(0, n, size=blocks)
        indices = np.concatenate([
            (start + np.arange(block_size)) % n for start in starts
        ])[:n]
        samples[i] = float(centered[indices].mean())
    distribution = samples + observed
    ci = np.quantile(distribution, [0.025, 0.975])
    p_two = float((1 + np.sum(np.abs(samples) >= abs(observed))) / (draws + 1))
    return {
        "status": "SCORED_SCREEN_ONLY",
        "date_clusters": n,
        "mean_loss_improvement": observed,
        "ci95": [float(ci[0]), float(ci[1])],
        "p_value_two_sided": p_two,
        "block_size_dates": int(block_size),
        "draws": draws,
        "method": "NULL_CENTRED_CIRCULAR_DATE_BLOCK_BOOTSTRAP_PLUS_ONE",
    }



def probability_diagnostics(actual_up, probability):
    y = np.asarray(actual_up, dtype=float)
    p = np.asarray(probability, dtype=float)
    eps = 1e-9
    clipped = np.clip(p, eps, 1-eps)
    log_loss = float(-np.mean(y*np.log(clipped) + (1-y)*np.log(1-clipped)))
    auc = float(roc_auc_score(y, p)) if len(np.unique(y)) == 2 else None
    bins = []
    for lower in np.arange(0.0, 1.0, 0.1):
        mask = (p >= lower) & (p < lower + 0.1)
        if mask.any():
            bins.append({
                "lower": float(lower), "count": int(mask.sum()),
                "mean_probability": float(p[mask].mean()),
                "observed_frequency": float(y[mask].mean()),
            })
    ece = (float(sum(b["count"] * abs(b["mean_probability"] - b["observed_frequency"])
                     for b in bins) / len(y)) if len(y) else None)
    logits = np.log(clipped / (1-clipped))
    if len(np.unique(y)) == 2:
        calibration = LogisticRegression(C=1e6, max_iter=1000).fit(logits.reshape(-1, 1), y)
        intercept = float(calibration.intercept_[0])
        slope = float(calibration.coef_[0, 0])
    else:
        intercept, slope = None, None
    return {
        "log_loss": log_loss, "roc_auc": auc, "ece_10_bins": ece,
        "calibration_intercept": intercept, "calibration_slope": slope,
        "calibration_bins": bins,
    }


def build_scorecard(events):
    forecasts = {
        e.get("forecast_id"): e for e in events
        if e.get("event_type") == "FORECAST"
        and isinstance(e.get("candidate_probabilities"), dict)
    }
    settlements = {
        e.get("forecast_id"): e for e in events
        if e.get("event_type") == "SETTLEMENT"
        and e.get("settlement_status") == "MATURED_PRICE_RETURN"
        and isinstance(e.get("actual_return"), (int, float))
    }
    pairs = []
    for fid, forecast in forecasts.items():
        settlement = settlements.get(fid)
        if settlement is None:
            continue
        actual = float(settlement["actual_return"])
        if not np.isfinite(actual):
            continue
        probabilities = forecast["candidate_probabilities"]
        if any(name not in probabilities for name in CANDIDATES):
            continue
        if any(not np.isfinite(float(probabilities[name])) or not 0 <= float(probabilities[name]) <= 1
               for name in CANDIDATES):
            continue
        prior = float(forecast.get("candidate_training_positive_rate", np.nan))
        if not np.isfinite(prior) or not 0 < prior < 1:
            continue
        pairs.append({
            "horizon": int(forecast["horizon_sessions"]),
            "date": str(forecast["forecast_origin_date"])[:10],
            "actual_up": float(actual > 0),
            "probabilities": {name: float(probabilities[name]) for name in CANDIDATES},
            "training_prior": prior,
        })

    keys = [(h, candidate, benchmark) for h in HORIZONS
            for candidate in CANDIDATES for benchmark in BENCHMARKS]
    results, p_values = {}, []
    for horizon, candidate, benchmark in keys:
        group = [r for r in pairs if r["horizon"] == horizon]
        if group:
            y = np.asarray([r["actual_up"] for r in group], dtype=float)
            p = np.asarray([r["probabilities"][candidate] for r in group], dtype=float)
            base = (np.full(len(group), 0.5) if benchmark == "ZERO_RETURN_50PCT"
                    else np.asarray([r["training_prior"] for r in group], dtype=float))
            model_loss = (p - y) ** 2
            base_loss = (base - y) ** 2
            dates = sorted(set(r["date"] for r in group))
            differences = [
                float(np.mean((base_loss - model_loss)[
                    np.asarray([r["date"] for r in group]) == day
                ])) for day in dates
            ]
            block_size = min(max(1, horizon), max(1, len(dates) // 3), 20)
            bootstrap = date_block_bootstrap(differences, block_size)
            candidate_brier = float(model_loss.mean())
            benchmark_brier = float(base_loss.mean())
            result = {
                "status": bootstrap["status"],
                "n_forecasts": len(group),
                "date_clusters": len(dates),
                "candidate_brier": candidate_brier,
                "benchmark_brier": benchmark_brier,
                "brier_skill": (1 - candidate_brier / benchmark_brier)
                    if benchmark_brier > 0 else None,
                "mean_loss_improvement": float(np.mean(base_loss - model_loss)),
                "candidate_diagnostics": probability_diagnostics(y, p),
                "benchmark_diagnostics": probability_diagnostics(y, base),
                "bootstrap": bootstrap,
                "acceptance": "NOT_PROVEN_NO_PREDECLARED_POWER_PLAN",
            }
            p_values.append(float(bootstrap.get("p_value_two_sided", 1.0)))
        else:
            result = {
                "status": "NOT_TESTED_NO_MATURED_CANDIDATE_FORECASTS",
                "n_forecasts": 0, "date_clusters": 0,
                "acceptance": "NOT_PROVEN_NO_PREDECLARED_POWER_PLAN",
            }
            p_values.append(1.0)
        results[f"{horizon}:{candidate}:{benchmark}"] = result

    adjusted = holm_adjust(p_values)
    for key, p_adj in zip(results, adjusted):
        results[key]["holm_adjusted_p"] = p_adj
        boot = results[key].get("bootstrap", {})
        results[key]["screening_signal"] = bool(
            boot.get("status") == "SCORED_SCREEN_ONLY"
            and boot.get("ci95", [0, 0])[0] > 0
            and p_adj <= 0.05
        )
    return {
        "status": "RESEARCH_SCREEN_ONLY" if pairs else "NOT_PROVEN_NO_MATURED_CANDIDATE_FORECASTS",
        "candidate_forecasts_with_matured_settlements": len(pairs),
        "unique_forecast_origins": len(set(r["date"] for r in pairs)),
        "predeclared_family_size": len(keys),
        "primary_metrics": "Brier loss; positive benchmark-minus-candidate improvement is better",
        "results": results,
        "acceptance_limit": "No candidate can be promoted without a predeclared development-only power plan and a fresh confirmatory holdout.",
        "trading_authorized": False,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ledger", default="data/shadow/shadow_predictions.jsonl")
    parser.add_argument("--out", default="data/shadow/challenger_scorecard.json")
    args = parser.parse_args()
    path = Path(args.ledger)
    events = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()
              if line.strip()] if path.exists() else []
    score = build_scorecard(events)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(score, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": score["status"],
        "matured_candidate_forecasts": score["candidate_forecasts_with_matured_settlements"],
        "family_size": score["predeclared_family_size"],
        "trading_authorized": False,
    }, sort_keys=True))


if __name__ == "__main__":
    main()
