import pytest
from pydantic import ValidationError


def _setup(tmp_path, monkeypatch):
    monkeypatch.setenv("MARKETINTEL_DB", str(tmp_path / "marketintel-test.db"))
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setenv("MARKETINTEL_API_TOKEN", "test-token")
    import main
    from neural_intelligence import initialize_neural_schema
    main.initialize_database_schema()
    initialize_neural_schema()
    return main


def test_v18_neural_core_is_additive_and_fail_closed(tmp_path, monkeypatch):
    main = _setup(tmp_path, monkeypatch)
    import neural_intelligence as neural

    health = neural.neural_health()
    assert health["version"] == "18.0.0"
    assert "DECISION" in health["specialists"]
    assert "/api/neural/health" in main.app.openapi()["paths"]
    assert "/neural" in main.app.openapi()["paths"]

    event = neural.add_event(neural.EventIn(
        event_type="POLICY", subject="RBI",
        occurred_at="2026-12-11T09:00:00+05:30",
        payload={"change": "sample"}, evidence=[], verification="UNVERIFIED"
    ))
    assert event["verification"] == "UNVERIFIED"

    edge = neural.add_edge(neural.EdgeIn(
        source="RBI", target="BANKING", relation="RATE_SENSITIVITY",
        impact_weight=0.5, evidence=[], verification="UNVERIFIED"
    ))
    assert edge["status"] == "RECORDED"

    propagated = neural.propagate_scenario(neural.PropagationIn(
        origin="RBI", shock_pct=1.0, horizon="MID", max_hops=2
    ))
    assert propagated["status"] == "PROVISIONAL_UNVERIFIED"
    assert propagated["probabilities"] is None
    assert propagated["impacts"][0]["illustrative_impact_pct"] == 0.5

    quality = neural.research_quality(neural.ResearchQualityIn(
        subject="Example Co", horizon="MID", primary_sources=[],
        independent_origins=[], contrary_evidence=[], critical_gaps=[],
        analyst_verified=False, as_of=None
    ))
    assert quality["action"] == "NO_TRADE"
    assert quality["status"] == "PROVISIONAL_NO_ACTION"

    compare = neural.compare_brokers([
        neural.BrokerIn(broker="A", evidence=[]),
        neural.BrokerIn(broker="B", evidence=[])
    ])
    assert compare["ranking"] is None
    assert len(neural.list_events()["items"]) == 1
    assert len(neural.list_runs()["items"]) == 3


def test_neural_rejects_non_https_evidence(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    from neural_intelligence import EventIn
    with pytest.raises(ValidationError):
        EventIn(event_type="NEWS", subject="Example", occurred_at="2026-12-11",
                payload={}, evidence=["http://example.com"])
