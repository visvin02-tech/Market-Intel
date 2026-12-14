from pathlib import Path
import importlib.util
import ipaddress
import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("forecast_access", ROOT / "forecast_access.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_render_oregon_egress_cidr_allows_observed_main_app_caller():
    networks = module.parse_trusted_cidrs("74.220.48.0/20")
    assert module.is_trusted_caller("74.220.48.219", networks)
    assert module.is_trusted_caller("74.220.63.254", networks)


def test_unrelated_public_ip_is_denied():
    networks = module.parse_trusted_cidrs("74.220.48.0/20")
    assert not module.is_trusted_caller("20.171.2.194", networks)
    assert not module.is_trusted_caller("127.0.0.1", networks)


def test_invalid_or_empty_allowlist_fails_closed():
    with pytest.raises(ValueError):
        module.parse_trusted_cidrs("")
    with pytest.raises(ValueError):
        module.parse_trusted_cidrs("74.220.48.0/20,not-a-cidr")


def test_forecast_api_disables_public_schema_and_caps_request_sizes():
    source = (ROOT / "forecast_api.py").read_text()
    validation = (ROOT / "forecast_validation.py").read_text()
    assert "docs_url=None,redoc_url=None,openapi_url=None" in source
    assert 'request.url.path == "/health" and request.method == "GET"' in source
    assert "FORECAST_TRUSTED_CALLER_CIDRS" in source
    assert "max_length=2500" in source
    assert "max_length=10" in source
    assert "max_length=2500" in validation
