from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("forecast_rate_limit", ROOT / "forecast_rate_limit.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_sliding_window_allows_limit_then_returns_retry_after():
    clock = [100.0]
    limiter = module.SlidingWindowRateLimiter(clock=lambda: clock[0])
    assert limiter.check("client-a:technical", 2, 60) is None
    assert limiter.check("client-a:technical", 2, 60) is None
    assert limiter.check("client-a:technical", 2, 60) == 60
    clock[0] = 161.0
    assert limiter.check("client-a:technical", 2, 60) is None


def test_rate_limits_are_isolated_by_client_and_route():
    limiter = module.SlidingWindowRateLimiter(clock=lambda: 10.0)
    assert limiter.check("client-a:technical", 1, 60) is None
    assert limiter.check("client-a:technical", 1, 60) == 60
    assert limiter.check("client-b:technical", 1, 60) is None
    assert limiter.check("client-a:scenarios", 1, 60) is None


def test_invalid_limits_are_rejected():
    limiter = module.SlidingWindowRateLimiter(clock=lambda: 0.0)
    try:
        limiter.check("client", 0, 60)
    except ValueError:
        pass
    else:
        raise AssertionError("zero request limit must be rejected")


def test_forecast_proxy_has_bounded_rates_and_request_body():
    source = (ROOT / "forecast_integration.py").read_text()
    assert "MAX_PROXY_BODY_BYTES = 2 * 1024 * 1024" in source
    assert '_enforce_rate_limit(request, "technical", 10)' in source
    assert '_enforce_rate_limit(request, "walk-forward", 3)' in source
    assert "X-Forwarded-For" in source
    assert "Retry-After" in source
