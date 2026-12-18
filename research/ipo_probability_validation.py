"""Research-only chronological validation for IPO listing-gain probabilities.

Input is a locally obtained, rights-cleared CSV with the schema published by
bebhuvan/ipo-performance-verification. This baseline deliberately uses only
pre-listing-knowable fields (board_type) and is not a production predictor.
It demonstrates whether a prior-only model survives a regime shift.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path


def load_rows(path: str):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def positive(row, target: str) -> int:
    issue = float(row["issue_price_inr"])
    if target == "open_gain_gt_5pct":
        return int(float(row["listing_open_inr"]) > issue * 1.05)
    if target == "close_gain_gt_0pct":
        return int(float(row["listing_close_inr"]) > issue)
    raise ValueError("Unsupported target")


def eligible(row, target: str) -> bool:
    try:
        issue = float(row["issue_price_inr"])
        value = float(row["listing_open_inr"] if target == "open_gain_gt_5pct" else row["listing_close_inr"])
        return issue > 0 and value > 0 and row["board_type"] in {"Main Board", "SME Board"}
    except (KeyError, TypeError, ValueError):
        return False


def fit_board_priors(rows, target: str):
    groups = defaultdict(list)
    for row in rows:
        groups[row["board_type"]].append(positive(row, target))
    # Beta(1,1) smoothing prevents 0/1 probabilities in small cohorts.
    return {board: (sum(vals) + 1) / (len(vals) + 2) for board, vals in groups.items()}


def metrics(rows, probabilities, target: str, bins: int = 10):
    n = len(rows)
    if not n:
        return {"n": 0, "accuracy": None, "brier": None, "log_loss": None, "ece": None}
    ys = [positive(r, target) for r in rows]
    ps = [min(max(probabilities.get(r["board_type"], 0.5), 1e-9), 1 - 1e-9) for r in rows]
    hard = [int(p >= 0.5) for p in ps]
    tp = sum(h == 1 and y == 1 for h, y in zip(hard, ys))
    fp = sum(h == 1 and y == 0 for h, y in zip(hard, ys))
    tn = sum(h == 0 and y == 0 for h, y in zip(hard, ys))
    fn = sum(h == 0 and y == 1 for h, y in zip(hard, ys))
    accuracy = (tp + tn) / n
    precision = tp / (tp + fp) if tp + fp else None
    recall = tp / (tp + fn) if tp + fn else None
    specificity = tn / (tn + fp) if tn + fp else None
    balanced_accuracy = ((recall or 0) + (specificity or 0)) / 2
    f1 = (2 * precision * recall / (precision + recall)) if precision is not None and recall is not None and precision + recall else None
    brier = sum((p-y) ** 2 for p, y in zip(ps, ys)) / n
    log_loss = -sum(y * math.log(p) + (1-y) * math.log(1-p) for p, y in zip(ps, ys)) / n
    ece = 0.0
    for i in range(bins):
        members = [(p, y) for p, y in zip(ps, ys) if i / bins <= p < (i + 1) / bins or (i == bins-1 and p == 1)]
        if members:
            ece += len(members) / n * abs(sum(p for p, _ in members) / len(members) - sum(y for _, y in members) / len(members))
    prevalence = sum(ys) / n
    baseline_brier = sum((prevalence-y) ** 2 for y in ys) / n
    return {
        "n": n, "positive_count": sum(ys), "positive_rate": prevalence,
        "accuracy_at_0_5": accuracy, "precision": precision, "recall": recall,
        "specificity": specificity, "balanced_accuracy": balanced_accuracy, "f1": f1,
        "confusion_matrix": {"tp": tp, "fp": fp, "tn": tn, "fn": fn},
        "predicted_positive_rate": sum(hard) / n,
        "brier": brier, "holdout_prevalence_oracle_brier_descriptive_only": baseline_brier,
        "log_loss": log_loss, "ece_10_bins": ece,
    }


def run_validation(rows, train_end="2024-12-31", test_start="2025-01-01"):
    report = {
        "model": "board-only Beta-smoothed prior baseline",
        "split": {"train_end_inclusive": train_end, "test_start_inclusive": test_start,
                  "test_end_inclusive": "2026-10-06"},
        "leakage_controls": [
            "chronological split; no random shuffle",
            "board_type is known before listing",
            "listing prices are used only to construct labels, never as predictors",
            "InvITs/REITs are excluded from the source equity IPO cohort",
        ],
        "targets": {},
    }
    for target in ("open_gain_gt_5pct", "close_gain_gt_0pct"):
        usable = [r for r in rows if eligible(r, target) and "2020-01-01" <= r["listing_date"] <= "2026-10-06"]
        train = [r for r in usable if r["listing_date"] <= train_end]
        test = [r for r in usable if r["listing_date"] >= test_start]
        priors = fit_board_priors(train, target)
        test_metrics = metrics(test, priors, target)
        train_metrics = metrics(train, fit_board_priors(train, target), target)
        train_global_rate = (sum(positive(r, target) for r in train) + 1) / (len(train) + 2)
        test_labels = [positive(r, target) for r in test]
        test_metrics["train_global_prior_brier"] = (
            sum((train_global_rate - y) ** 2 for y in test_labels) / len(test_labels)
            if test_labels else None
        )
        test_metrics["train_global_prior_probability"] = train_global_rate
        test_metrics["brier_skill_vs_train_prior"] = (
            1 - test_metrics["brier"] / test_metrics["train_global_prior_brier"]
            if test_metrics["train_global_prior_brier"] else None
        )
        # A prior-only model is accepted only if it beats the holdout prevalence baseline
        # on Brier and is reasonably calibrated. This is a deliberately conservative gate.
        passed = bool(
            test_metrics["n"] >= 200
            and test_metrics["brier"] < test_metrics["train_global_prior_brier"]
            and test_metrics["brier"] < test_metrics["holdout_prevalence_oracle_brier_descriptive_only"]
            and test_metrics["ece_10_bins"] <= 0.05
        )
        report["targets"][target] = {
            "train": train_metrics, "holdout": test_metrics,
            "fitted_board_probabilities": priors,
            "calibration_gate": "PASS" if passed else "FAIL",
            "status": "CALIBRATED_BASELINE" if passed else "NOT_CALIBRATED",
            "interpretation": "Holdout-prevalence Brier is hindsight-only and is not a deployable benchmark; use train_global_prior_brier for the baseline comparison.",
        }
    report["overall_status"] = (
        "BASELINE_VALIDATED" if all(x["calibration_gate"] == "PASS" for x in report["targets"].values())
        else "NO_GO_FOR_PROBABILITY_INFERENCE"
    )
    report["missing_predictor_data"] = [
        "subscription QIB/NII/retail snapshots with timestamps before bid close",
        "issue size, fresh issue/OFS split, price band and post-issue market capitalisation",
        "RHP-derived valuation, growth, margins, leverage, cash conversion and governance features",
        "sector/peer valuation and market-regime features observable by the prediction cutoff",
        "point-in-time snapshots and source provenance for every feature",
    ]
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", required=True, help="Path to the rights-cleared verified IPO outcomes CSV")
    parser.add_argument("--output", help="Optional JSON output path")
    args = parser.parse_args()
    report = run_validation(load_rows(args.csv))
    rendered = json.dumps(report, indent=2)
    if args.output:
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
