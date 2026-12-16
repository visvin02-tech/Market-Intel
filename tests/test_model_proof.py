from datetime import datetime, timedelta, timezone

from model_proof import (
    artifact_manifest, evaluate_tournament, paired_block_bootstrap,
    purged_walk_forward_indices, validate_forecast_ledger,
)


def make_rows(n=120, skill=True):
    start = datetime(2025, 1, 1, tzinfo=timezone.utc)
    rows = []
    for i in range(n):
        origin = start + timedelta(days=3*i)
        actual = .01 if i % 2 == 0 else -.008
        prob = (.95 if actual > 0 else .05) if skill else .5
        rows.append({
            "forecast_id": f"f{i}", "symbol": f"S{i%5}", "sector": "IT",
            "horizon": "5D", "model": "MI_TEST", "benchmark": "ZERO",
            "forecast_origin": origin.isoformat(),
            "target_start": (origin+timedelta(days=1)).isoformat(),
            "target_end": (origin+timedelta(days=2)).isoformat(),
            "feature_cutoff": origin.isoformat(), "actual_return": actual,
            "predicted_return": actual*.8 if skill else 0.0,
            "probability_up": prob, "benchmark_predicted_return": 0.0,
            "benchmark_probability_up": .5,
            "point_in_time_verified": True, "universe_frozen": True,
            "source_hash": "sha256:fixture",
        })
    return rows


def test_ledger_blocks_missing_pit_and_unfrozen_universe():
    rows = make_rows(2)
    rows[0]["point_in_time_verified"] = False
    rows[1]["universe_frozen"] = False
    assert validate_forecast_ledger(rows)["status"] == "BLOCKED"


def test_ledger_rejects_feature_data_after_forecast_origin():
    rows = make_rows(1)
    rows[0]["feature_cutoff"] = (datetime.fromisoformat(rows[0]["forecast_origin"])+timedelta(days=1)).isoformat()
    assert validate_forecast_ledger(rows)["status"] == "BLOCKED"


def test_ledger_requires_and_validates_benchmark_fields():
    rows = make_rows(1)
    del rows[0]["benchmark_probability_up"]
    assert validate_forecast_ledger(rows)["errors"][0]["error"] == "MISSING_FIELDS"
    rows = make_rows(1)
    rows[0]["benchmark_probability_up"] = 1.2
    assert validate_forecast_ledger(rows)["status"] == "BLOCKED"


def test_ledger_rejects_duplicate_pairs_and_conflicting_actuals():
    rows = make_rows(2)
    rows[1].update(rows[0])
    rows[1]["forecast_id"] = "different-id"
    assert any(e["error"] == "DUPLICATE_PAIRED_FORECAST_KEY"
               for e in validate_forecast_ledger(rows)["errors"])
    rows = make_rows(2)
    rows[1]["symbol"] = rows[0]["symbol"]
    rows[1]["forecast_origin"] = rows[0]["forecast_origin"]
    rows[1]["target_start"] = rows[0]["target_start"]
    rows[1]["target_end"] = rows[0]["target_end"]
    rows[1]["actual_return"] = .77
    assert any(e["error"] == "INCONSISTENT_ACTUAL_OUTCOME"
               for e in validate_forecast_ledger(rows)["errors"])


def test_walk_forward_purges_target_horizon():
    folds = purged_walk_forward_indices(1000, 300, 100, 21)
    assert folds
    for fold in folds:
        assert fold["train"][1] <= fold["test"][0]-21


def test_tournament_reports_skill_against_benchmark():
    result = evaluate_tournament(make_rows(), min_rows=100)
    assert result["status"] == "SCORED"
    group = result["groups"][0]
    assert group["beats_benchmark_on_rmse"]
    assert group["model_metrics"]["brier"] < group["benchmark_metrics"]["brier"]


def test_tournament_blocks_unverified_provenance():
    rows = make_rows()
    rows[0]["point_in_time_verified"] = False
    result = evaluate_tournament(rows)
    assert result["status"] == "BLOCKED_DATA_PROVENANCE"
    assert result["decision"] == "NOT_PROVEN"


def test_insufficient_sample_not_promoted():
    result = evaluate_tournament(make_rows(30), min_rows=100)
    assert result["status"] == "INSUFFICIENT_SAMPLE"
    assert result["decision"] == "NOT_PROVEN"


def test_bootstrap_insufficient_sample_is_not_scored():
    assert paired_block_bootstrap([1, 2], [2, 3])["status"] == "INSUFFICIENT_SAMPLE"


def test_artifact_hash_is_deterministic():
    assert artifact_manifest({"b": 2, "a": 1}) == artifact_manifest({"a": 1, "b": 2})
