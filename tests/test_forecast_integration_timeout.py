import json

import forecast_integration


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False

    def read(self):
        return json.dumps(self.payload).encode("utf-8")


def test_read_only_health_probe_uses_bounded_cold_start_timeout(monkeypatch):
    seen = {}

    def fake_urlopen(request, timeout):
        seen["timeout"] = timeout
        return FakeResponse({"status": "ok"})

    monkeypatch.setattr(forecast_integration, "urlopen", fake_urlopen)
    assert forecast_integration._forward("/health") == {"status": "ok"}
    assert seen["timeout"] == 30


def test_forecast_research_post_keeps_short_timeout(monkeypatch):
    seen = {}

    def fake_urlopen(request, timeout):
        seen["timeout"] = timeout
        return FakeResponse({"result": "research-only"})

    monkeypatch.setattr(forecast_integration, "urlopen", fake_urlopen)
    assert forecast_integration._forward("/forecast/technical", method="POST", payload={"symbol": "TEST"}) == {"result": "research-only"}
    assert seen["timeout"] == 12
