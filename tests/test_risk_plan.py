from risk_plan import RiskPlanRequest, build_risk_plan


def payload(**overrides):
    data = {
        "symbol": "AUROPHARMA",
        "as_of": "2026-12-10T15:30:00+05:30",
        "observed_at": "2026-12-10T15:40:00+05:30",
        "price": 1865.3,
        "sma50": 1740,
        "sma200": 1541,
        "high_52w": 1956.4,
        "low_52w": 1106,
        "atr14": 35,
        "average_volume_20d": 1000000,
        "current_volume": 1700000,
        "annualized_volatility_pct": 32.1,
        "portfolio_equity_inr": 100000,
        "risk_per_trade_pct": 0.5,
        "max_position_pct": 10,
        "source_references": ["https://nseindia.com/quote", "https://aurobindo.com/share-performance"],
        "source_groups": ["exchange", "issuer"],
        "primary_source_present": True,
    }
    data.update(overrides)
    return data


def test_stretched_price_waits_for_pullback():
    result = build_risk_plan(RiskPlanRequest(**payload()))
    assert result["status"] == "WAIT_FOR_PULLBACK"
    assert result["trend"] == "UPTREND"
    assert result["entry_setups"]["52w_breakout"]["volume_gate_passed"] is False


def test_position_size_respects_risk_budget_and_position_cap():
    result = build_risk_plan(RiskPlanRequest(**payload()))
    sizing = result["entry_setups"]["pullback_50dma"]["position_sizing"]
    assert sizing["planned_stop_loss_inr"] <= sizing["risk_budget_inr"]
    assert sizing["position_value_inr"] <= sizing["position_cap_inr"]


def test_no_primary_source_assertion_blocks_action():
    result = build_risk_plan(RiskPlanRequest(**payload(primary_source_present=False)))
    assert result["status"] == "NO_ACTION"


def test_duplicate_source_groups_rejected():
    try:
        RiskPlanRequest(**payload(source_groups=["same", "same"]))
    except Exception as exc:
        assert "two distinct source groups" in str(exc)
    else:
        raise AssertionError("Expected duplicate source groups to fail")


def test_breakout_requires_price_and_volume_confirmation():
    result = build_risk_plan(RiskPlanRequest(**payload(price=2000)))
    assert result["entry_setups"]["52w_breakout"]["volume_gate_passed"] is True
