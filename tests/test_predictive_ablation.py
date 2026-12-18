import numpy as np
import pandas as pd
from scripts.run_predictive_ablation_experiments import (
    fit_variant_models, calibrated_probability, sample_symbols, VARIANTS,
    non_overlapping_fold_origins
)

def test_sample_selection_is_deterministic_and_bounded():
    symbols=[f"S{i:03d}" for i in range(50)]
    first=sample_symbols(symbols)
    second=sample_symbols(list(reversed(symbols)))
    assert first == second
    assert len(first) == 20
    assert first == sorted(first)

def test_platt_models_use_calibration_partition_and_return_valid_probabilities():
    rng=np.random.default_rng(7)
    n=500
    x=rng.normal(size=n)
    y=(x+rng.normal(scale=.8,size=n)>0).astype(int)
    frame=pd.DataFrame({
        "x":x,"target_up":y,"forward_return":x*.01,
    })
    fitted=fit_variant_models(frame,["x"])
    assert fitted is not None
    models,calibrators=fitted
    assert set(models)=={"LOGIT_BALANCED","LOGIT_UNWEIGHTED"}
    assert set(calibrators)=={"LOGIT_BALANCED","LOGIT_UNWEIGHTED"}
    sample=frame[["x"]].iloc[:30]
    for variant in VARIANTS:
        key="LOGIT_BALANCED" if variant.endswith("BALANCED") else "LOGIT_UNWEIGHTED"
        if variant.startswith("PLATT_"):
            p=calibrated_probability(models[key],calibrators[key],sample)
        else:
            p=models[key].predict_proba(sample)[:,list(models[key].classes_).index(1)]
        assert np.isfinite(p).all()
        assert ((p>=0)&(p<=1)).all()

def test_insufficient_calibration_partition_fails_closed():
    frame=pd.DataFrame({"x":np.arange(30,dtype=float),
                        "target_up":[0,1]*15,
                        "forward_return":np.arange(30,dtype=float)})
    assert fit_variant_models(frame,["x"]) is None

from scripts.run_predictive_ablation_experiments import expected_calibration_error

def test_weighted_ece_matches_bin_weighted_gap():
    p=np.array([.1,.1,.9,.9])
    y=np.array([0,0,1,1],dtype=float)
    assert np.isclose(expected_calibration_error(p,y,10), 0.1)

def test_ece_rejects_invalid_probability():
    try:
        expected_calibration_error([1.2],[1.0])
        assert False, "invalid probability must fail"
    except ValueError:
        pass

from scripts.run_predictive_ablation_experiments import build_sample_market_features

def test_sample_market_context_is_leave_one_stock_out():
    rows=[]
    for day in pd.date_range("2024-01-01",periods=25,freq="B"):
        step=(day-pd.Timestamp("2024-01-01")).days
        rows.append({"symbol":"A","date":day,"model_close":100.0*(1.02**step)})
        rows.append({"symbol":"B","date":day,"model_close":100.0})
        rows.append({"symbol":"C","date":day,"model_close":100.0})
    factors=build_sample_market_features(pd.DataFrame(rows),["A","B","C"])
    a=factors[factors.symbol=="A"].sort_values("date")
    assert len(a)==25
    assert a.sample_market_coverage.iloc[-1] == 2
    assert np.isclose(a.sample_market_ret_1.iloc[-1],0.0)
    assert np.isclose(a.sample_market_breadth.iloc[-1],0.0)
    assert np.isfinite(a.sample_market_ret_20.iloc[-1])


def test_horizon_aligned_origins_do_not_overlap_across_refit_boundaries():
    horizon = 5
    folds = [(100, 163), (163, 226), (226, 289)]
    origins = [i for start, end in folds for i in non_overlapping_fold_origins(start, end, horizon)]
    assert origins == sorted(set(origins))
    assert all(b - a >= horizon for a, b in zip(origins, origins[1:]))
    for origin in origins:
        assert origin % horizon == 0
