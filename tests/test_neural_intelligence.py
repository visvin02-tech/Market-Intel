import json
from fastapi.testclient import TestClient


def test_v18_neural_endpoints_are_additive_and_fail_closed(tmp_path, monkeypatch):
    monkeypatch.setenv("MARKETINTEL_DB", str(tmp_path / "marketintel-test.db"))
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setenv("MARKETINTEL_API_TOKEN", "test-token")

    from main import app

    with TestClient(app) as client:
        headers = {"Authorization": "Bearer test-token"}
        health = client.get("/api/neural/health")
        assert health.status_code == 200
        assert health.json()["version"] == "18.0.0"
        assert "DECISION" in health.json()["specialists"]

        event = client.post("/api/neural/events", headers=headers, json={
            "event_type": "POLICY", "subject": "RBI",
            "occurred_at": "2026-12-11T09:00:00+05:30",
            "payload": {"change": "sample"}, "evidence": [],
            "verification": "UNVERIFIED"
        })
        assert event.status_code == 200
        assert event.json()["verification"] == "UNVERIFIED"

        edge = client.post("/api/neural/edges", headers=headers, json={
            "source": "RBI", "target": "BANKING", "relation": "RATE_SENSITIVITY",
            "impact_weight": 0.5, "evidence": [], "verification": "UNVERIFIED"
        })
        assert edge.status_code == 200

        propagated = client.post("/api/neural/scenarios/propagate", headers=headers, json={
            "origin": "RBI", "shock_pct": 1.0, "horizon": "MID", "max_hops": 2
        })
        assert propagated.status_code == 200
        assert propagated.json()["status"] == "PROVISIONAL_UNVERIFIED"
        assert propagated.json()["probabilities"] is None

        quality = client.post("/api/neural/research/quality", headers=headers, json={
            "subject": "Example Co", "horizon": "MID", "primary_sources": [],
            "independent_origins": [], "contrary_evidence": [], "critical_gaps": [],
            "analyst_verified": False, "as_of": None
        })
        assert quality.status_code == 200
        assert quality.json()["action"] == "NO_TRADE"
        assert quality.json()["status"] == "PROVISIONAL_NO_ACTION"

        compare = client.post("/api/neural/brokers/compare", headers=headers, json=[
            {"broker": "A", "evidence": []}, {"broker": "B", "evidence": []}
        ])
        assert compare.status_code == 200
        assert compare.json()["ranking"] is None

        assert client.get("/neural").status_code == 200
        assert client.get("/api/health").status_code == 200


def test_neural_rejects_non_https_evidence(tmp_path, monkeypatch):
    monkeypatch.setenv("MARKETINTEL_DB", str(tmp_path / "marketintel-test.db"))
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setenv("MARKETINTEL_API_TOKEN", "test-token")
    from main import app

    with TestClient(app) as client:
        response = client.post("/api/neural/events", headers={"Authorization": "Bearer test-token"}, json={
            "event_type": "NEWS", "subject": "Example", "occurred_at": "2026-12-11",
            "payload": {}, "evidence": ["http://example.com"]
        })
        assert response.status_code == 422
