#!/usr/bin/env python3
"""Independent recomputation of the historical scorecard from derived forecasts.

This audit does not import model_proof.py or the forecasting engine. It verifies
ledger chronology, uniqueness, outcome pairing, overlap controls and recomputes
headline metrics from the derived forecast file. It is a computational audit,
not an external human or regulatory review.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd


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
        unique_targets = rows.drop_duplicates(target_key)\n        for (_, _), group in unique_targets.groupby(["symbol", "horizon"]):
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
                }
                recorded = score["model_proof"].get(horizon, {}).get("model_vs_benchmark", {}).get(benchmark)
                if not recorded:
                    errors.append({"error": "SCORECARD_GROUP_MISSING", "horizon": horizon, "benchmark": benchmark})
                    continue
                for metric in ("n", "mae", "rmse", "benchmark_mae", "benchmark_rmse",
                               "direction_accuracy", "brier", "benchmark_brier"):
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
