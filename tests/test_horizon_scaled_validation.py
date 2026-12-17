from forecast_validation import horizon_scaled_design

def test_short_horizons_keep_existing_test_size():
    for horizon in (1, 5):
        design = horizon_scaled_design(horizon, 80, 300, 4)
        assert design["effective_test_size"] == 80
        assert design["effective_min_train_size"] == 300
        assert design["minimum_test_origins_per_fold"] == 5

def test_21_session_horizon_gets_five_test_origins_per_fold():
    design = horizon_scaled_design(21, 80, 300, 4)
    assert design["effective_test_size"] == 105
    assert design["effective_min_train_size"] == 300
    assert design["minimum_bars_required"] == 741

def test_60_session_horizon_gets_five_test_origins_and_training_warmup():
    design = horizon_scaled_design(60, 80, 300, 4)
    assert design["effective_test_size"] == 300
    assert design["effective_min_train_size"] == 310
    assert design["minimum_bars_required"] == 1570

def test_invalid_design_dimensions_fail_closed():
    try:
        horizon_scaled_design(0, 80, 300, 4)
        assert False, "zero horizon must be rejected"
    except ValueError:
        pass
