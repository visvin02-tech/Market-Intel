from shadow_validation import append_events, make_event, parse_ledger, verify_ledger


def test_append_is_idempotent_and_forecasts_are_immutable():
    forecast = {
        "event_id": "e1", "event_type": "FORECAST", "forecast_id": "f1",
        "symbol": "RELIANCE", "horizon_sessions": 5,
    }
    text, count = append_events("", [forecast])
    assert count == 1
    same, count = append_events(text, [forecast])
    assert count == 0
    assert same == text
    changed = dict(forecast, probability_up=0.9)
    try:
        append_events(text, [changed])
        assert False, "forecast mutation should be rejected"
    except ValueError:
        pass


def test_settlement_requires_existing_forecast_and_only_one_settlement():
    forecast = {"event_id": "e1", "event_type": "FORECAST", "forecast_id": "f1"}
    text, _ = append_events("", [forecast])
    settlement = {
        "event_id": "e2", "event_type": "SETTLEMENT", "forecast_id": "f1",
        "settlement_status": "MATURED_PRICE_RETURN",
    }
    text, count = append_events(text, [settlement])
    assert count == 1
    assert verify_ledger(parse_ledger(text))["status"] == "VALID"
    try:
        append_events(text, [dict(settlement, event_id="e3")])
        assert False, "duplicate settlement should be rejected"
    except ValueError:
        pass


def test_event_hash_detects_tampering():
    event = make_event({"event_id": "e1", "event_type": "FORECAST", "forecast_id": "f1"})
    text = __import__("json").dumps(event) + "\n"
    assert verify_ledger(parse_ledger(text))["status"] == "VALID"
    tampered = dict(event, forecast_id="changed")
    try:
        parse_ledger(__import__("json").dumps(tampered) + "\n")
        assert False, "tampering should be rejected"
    except ValueError:
        pass


def test_orphan_settlement_is_blocked():
    result = verify_ledger([make_event({
        "event_id": "e2", "event_type": "SETTLEMENT", "forecast_id": "missing"
    })])
    assert result["status"] == "BLOCKED"
    assert result["errors"][0]["error"] == "ORPHAN_SETTLEMENT"


def test_supplemental_gate_audit_is_immutable_and_linked():
    forecast = {"event_id": "e1", "event_type": "FORECAST", "forecast_id": "f1"}
    text, _ = append_events("", [forecast])
    audit = {
        "event_id": "e2", "event_type": "GATE_AUDIT", "forecast_id": "f1",
        "reconstructed_input_hash_matches": True,
        "official_engine_gate": {"status": "ABSTAIN"},
    }
    text, count = append_events(text, [audit])
    assert count == 1
    assert verify_ledger(parse_ledger(text))["gate_audits"] == 1
    try:
        append_events(text, [dict(audit, event_id="e3")])
        assert False, "duplicate gate audit should be rejected"
    except ValueError:
        pass


def test_distinct_gate_audit_versions_can_be_appended_without_rewriting():
    forecast = {"event_id": "e1", "event_type": "FORECAST", "forecast_id": "f1"}
    text, _ = append_events("", [forecast])
    v1 = {"event_id": "e2", "event_type": "GATE_AUDIT", "audit_version": "official_v1",
          "forecast_id": "f1", "official_engine_gate": {"status": "ABSTAIN"}}
    v2 = {"event_id": "e3", "event_type": "GATE_AUDIT", "audit_version": "candidate_v2",
          "forecast_id": "f1", "candidate_validation_gate": {"status": "LOW_POWER"}}
    text, count = append_events(text, [v1, v2])
    assert count == 2
    assert verify_ledger(parse_ledger(text))["gate_audits"] == 2
