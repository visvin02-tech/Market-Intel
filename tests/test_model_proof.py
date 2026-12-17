from datetime import datetime, timedelta, timezone

from model_proof import (
    artifact_manifest, evaluate_tournament, paired_block_bootstrap,
    purged_walk_forward_indices, validate_forecast_ledger,
    holm_step_down, date_cluster_block_bootstrap, diebold_mariano_hac,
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



def test_holm_step_down_controls_familywise_error():
    result = holm_step_down([.01, .04, .03, .20])
    assert [round(x["holm_adjusted_p_value"], 3) for x in result] == [.04, .09, .09, .20]
    assert result[0]["significant_5pct"]
    assert not result[1]["significant_5pct"]


def test_date_cluster_bootstrap_keeps_same_date_observations_together():
    dates = [f"2026-01-{i:02d}" for i in range(1, 41) for _ in range(3)]
    model = [0.1] * len(dates)
    base = [0.2] * len(dates)
    result = date_cluster_block_bootstrap(dates, model, base, block_size=5, draws=1000)
    assert result["status"] == "SCORED"
    assert result["n_rows"] == 120
    assert result["n_date_clusters"] == 40
    assert result["confidence_interval_above_zero"]
    assert 0 < result["p_value_one_sided"] < 1
    assert 0 < result["approx_two_sided_p"] <= 1
    assert 0 <= result["bootstrap_probability_positive"] <= 1


def test_date_cluster_bootstrap_blocks_low_cluster_count():
    dates = [f"2026-01-{i:02d}" for i in range(1, 11) for _ in range(5)]
    result = date_cluster_block_bootstrap(dates, [0.1]*50, [0.2]*50, draws=1000)
    assert result["status"] == "LOW_POWER_NOT_PROVEN"

def test_date_cluster_bootstrap_two_sided_pvalue_handles_negative_skill():
    dates = [f"2026-02-{i:02d}" for i in range(1, 41) for _ in range(3)]
    # Model loss exceeds benchmark loss on every observation.
    result = date_cluster_block_bootstrap(dates, [0.2]*120, [0.1]*120,
                                          block_size=5, draws=1000)
    assert result["status"] == "SCORED"
    assert result["p_value_one_sided"] > 0.5
    assert 0 < result["approx_two_sided_p"] <= 1


def test_diebold_mariano_hac_reports_diagnostic():
    result = diebold_mariano_hac([0.1]*80, [0.2]*80, horizon=5)
    assert result["status"] == "SCORED"
    assert result["mean_loss_improvement"] > 0
    assert 0 <= result["p_value_one_sided"] <= 1


def test_tournament_includes_date_cluster_and_holm_fields():
    rows = make_rows(120)
    # Use a unique date for each forecast origin, preserving repeated cross-section
    # in a separate fixture is covered by the direct cluster test above.
    result = evaluate_tournament(rows, min_rows=100)
    group = result["groups"][0]
    assert "date_cluster_block_bootstrap" in group
    assert "diebold_mariano_hac" in group
    assert group["diebold_mariano_hac"]["n"] == 120  # one observation per date, not per symbol
    assert "holm_correction" in group


def test_mase_requires_training_only_scale_and_classification_metrics():
    rows = make_rows(120, skill=True)
    for row in rows:
        row["training_naive_mae"] = .01
    result = evaluate_tournament(rows, min_rows=100)
    metrics = result["groups"][0]["model_metrics"]
    assert metrics["mase"] is not None
    assert metrics["mase_status"] == "SCORED_TRAINING_ONLY_SCALE"
    assert metrics["balanced_accuracy_pct"] == 100.0
    assert metrics["mcc"] == 1.0


def test_mase_is_not_fabricated_when_training_scale_is_absent():
    result = evaluate_tournament(make_rows(120), min_rows=100)
    metrics = result["groups"][0]["model_metrics"]
    assert metrics["mase"] is None
    assert metrics["mase_status"] == "NOT_TESTED_MISSING_TRAINING_SCALE"



def test_required_date_clusters_uses_predeclared_power_and_family_size():
    from model_proof import required_date_clusters
    plan = required_date_clusters(
        sigma_loss_difference=0.005, minimum_effect=0.01,
        alpha=0.05, power=0.80, family_size=18, design_effect=1.0,
    )
    assert plan["status"] == "PLANNING_ONLY"
    assert plan["required_date_clusters"] >= 30
    assert plan["per_test_alpha_for_planning"] < 0.05
    assert plan["inputs_must_come_from_pre_holdout_development_data"]


def test_tournament_holm_uses_two_sided_cluster_p_and_requires_power_plan():
    rows = make_rows(120, skill=True)
    plan = {
        "sigma_loss_difference": 0.005,
        "minimum_effect": 0.01,
        "alpha": 0.05,
        "power": 0.80,
        "family_size": 1,
        "design_effect": 1.0,
    }
    result = evaluate_tournament(rows, min_rows=100, power_plan=plan)
    group = result["groups"][0]
    assert group["sample_power_plan"]["status"] == "PASS"
    assert group["holm_correction"]["p_value"] == group["date_cluster_block_bootstrap"]["approx_two_sided_p"]
    assert group["statistically_supported_loss_improvement"] is True


def test_tournament_without_predeclared_power_plan_cannot_claim_superiority():
    result = evaluate_tournament(make_rows(120, skill=True), min_rows=100)
    group = result["groups"][0]
    assert group["sample_power_plan"]["status"] == "NOT_TESTED_MISSING_PREDECLARED_POWER_PLAN"
    assert group["statistically_supported_loss_improvement"] is False
