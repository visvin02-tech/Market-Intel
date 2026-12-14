"""Safe proxy integration for the isolated MarketIntel forecast service.

The proxy is deliberately read/analysis-only. It never places orders and does not
turn model output into an actionable recommendation. Trade decisions continue to
flow through MarketIntel's independently verified, fail-closed preflight.
"""
import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from fastapi import APIRouter, HTTPException, Request as FastAPIRequest
from forecast_rate_limit import SlidingWindowRateLimiter

router = APIRouter(prefix="/api/forecast-engine", tags=["forecast-engine"])
DEFAULT_ENGINE_URL = "https://marketintel-forecast-engine.onrender.com"
MAX_PROXY_BODY_BYTES = 2 * 1024 * 1024
_RATE_LIMITER = SlidingWindowRateLimiter()


def _enforce_rate_limit(request: FastAPIRequest, route: str, limit: int) -> None:
    # Use the ASGI peer address; never trust caller-supplied X-Forwarded-For.
    client_ip = request.client.host if request.client else 'unknown'
    retry_after = _RATE_LIMITER.check(f'{client_ip}:{route}', limit, 60)
    if retry_after is not None:
        raise HTTPException(status_code=429, detail={'code': 'FORECAST_PROXY_RATE_LIMITED', 'route': route}, headers={'Retry-After': str(retry_after)})


async def _read_json_payload(request: FastAPIRequest) -> dict:
    content_length = request.headers.get('content-length')
    if content_length:
        try:
            declared_size = int(content_length)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail='Invalid Content-Length.') from exc
        if declared_size > MAX_PROXY_BODY_BYTES:
            raise HTTPException(status_code=413, detail='Forecast request body exceeds 2 MiB.')
    body = await request.body()
    if len(body) > MAX_PROXY_BODY_BYTES:
        raise HTTPException(status_code=413, detail='Forecast request body exceeds 2 MiB.')
    try:
        payload = json.loads(body.decode('utf-8'))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise HTTPException(status_code=400, detail='Valid JSON is required.') from exc
    if not isinstance(payload, dict):
        raise HTTPException(status_code=422, detail='JSON object required.')
    return payload


def _engine_url() -> str:
    return os.getenv("MARKETINTEL_FORECAST_ENGINE_URL", DEFAULT_ENGINE_URL).strip().rstrip("/")


def _forward(path: str, method: str = "GET", payload: dict | None = None):
    base = _engine_url()
    if not base.startswith("https://"):
        raise HTTPException(status_code=503, detail={
            "code": "FORECAST_ENGINE_URL_INVALID",
            "message": "Forecast engine endpoint must use HTTPS.",
            "status": "UNAVAILABLE",
        })
    body = None if payload is None else json.dumps(payload).encode("utf-8")
    headers = {"Accept": "application/json"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    req = Request(base + path, data=body, headers=headers, method=method)
    # The isolated forecast service runs on a free cross-region instance and may cold-start.
    # Keep research POSTs tightly bounded; give the read-only health probe a separate bounded budget.
    timeout_seconds = 30 if method == "GET" and path == "/health" else 12
    try:
        with urlopen(req, timeout=timeout_seconds) as response:
            raw = response.read()
            return json.loads(raw.decode("utf-8")) if raw else {}
    except HTTPError as exc:
        detail = exc.read(2048).decode("utf-8", errors="replace")
        raise HTTPException(status_code=502, detail={
            "code": "FORECAST_ENGINE_UPSTREAM_ERROR",
            "upstream_status": exc.code,
            "message": detail[:1000],
            "status": "UNAVAILABLE",
        }) from exc
    except (URLError, TimeoutError, OSError, ValueError) as exc:
        raise HTTPException(status_code=503, detail={
            "code": "FORECAST_ENGINE_UNREACHABLE",
            "message": str(exc)[:500],
            "status": "UNAVAILABLE",
        }) from exc


@router.get("/health")
def forecast_engine_health(request: FastAPIRequest):
    _enforce_rate_limit(request, "health", 60)
    upstream = _forward("/health")
    if upstream.get("status") != "ok":
        raise HTTPException(status_code=503, detail={
            "code": "FORECAST_ENGINE_NOT_READY",
            "upstream": upstream,
            "status": "UNAVAILABLE",
        })
    return {
        "status": "ok",
        "integration": "connected",
        "engine": upstream,
        "decision_use": "research_only",
        "trade_execution": False,
    }


@router.post("/technical")
async def forecast_technical(request: FastAPIRequest):
    _enforce_rate_limit(request, "technical", 10)
    payload = await _read_json_payload(request)
    result = _forward("/forecast/technical", "POST", payload)
    return {
        "integration": "marketintel-forecast-engine",
        "result": result,
        "decision_use": "research_only",
        "warning": "Model output is not an independently verified trade recommendation. Use MarketIntel evidence gates and trade preflight; abstain when data or validation is incomplete.",
    }


@router.post("/scenarios")
async def forecast_scenarios(request: FastAPIRequest):
    _enforce_rate_limit(request, "scenarios", 20)
    payload = await _read_json_payload(request)
    result = _forward("/forecast/scenarios", "POST", payload)
    return {
        "integration": "marketintel-forecast-engine",
        "result": result,
        "decision_use": "assumption_driven_research_only",
        "warning": "Scenario output depends on supplied assumptions and does not independently validate evidence or probabilities.",
    }


@router.get("/validation/factor-requirements")
def forecast_factor_requirements(request: FastAPIRequest):
    _enforce_rate_limit(request, "factor-requirements", 30)
    return {
        "integration": "marketintel-forecast-engine",
        "result": _forward("/validation/factor-requirements"),
        "decision_use": "research_only",
    }


@router.post("/validation/walk-forward")
async def forecast_walk_forward_validation(request: FastAPIRequest):
    _enforce_rate_limit(request, "walk-forward", 3)
    payload = await _read_json_payload(request)
    result = _forward("/validation/walk-forward", "POST", payload)
    return {
        "integration": "marketintel-forecast-engine",
        "result": result,
        "decision_use": "historical_model_validation_only",
        "eligible_for_live_trading": False,
        "warning": "Historical validation does not authenticate source data or establish future profitability. Keep NO_TRADE until independent source, calibration and risk gates pass.",
    }


@router.post("/decision")
def forecast_decision_disabled(request: FastAPIRequest):
    _enforce_rate_limit(request, "decision", 30)
    raise HTTPException(status_code=409, detail={
        "code": "MODEL_DECISION_GATE_DISABLED",
        "message": "The prototype decision endpoint accepts caller-supplied verification flags. It is intentionally not exposed as a production decision route. Use /api/trade/preflight after independent evidence verification.",
        "action": "NO_TRADE",
    })
