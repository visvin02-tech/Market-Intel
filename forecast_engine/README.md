# MarketIntel Forecast Engine (isolated service)

Separate forecasting API for MarketIntel. This is a research/starter service: no live exchange/vendor feed, no broker execution, and no unattended trade placement. It accepts caller-supplied OHLCV and scenario inputs. Evidence/validation flags are prototype inputs and must be computed server-side before production recommendations.

Run: `pip install -r requirements.txt && uvicorn forecast_api:app --host 0.0.0.0 --port 8000`

Endpoints: `/health`, `/forecast/technical`, `/forecast/scenarios`, `/decision`, `/docs`.
