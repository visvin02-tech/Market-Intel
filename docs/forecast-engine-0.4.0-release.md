# Forecast Engine 0.4.0 — release notes (2026-12-11)

## Behaviour change
The technical forecast endpoint now requires chronological out-of-sample research validation before it can emit a model probability. It requires at least 625 ordered OHLCV bars with timezone-parseable timestamps. If validation does not pass every configured research benchmark, the endpoint returns `ABSTAIN` with `NO_TRADE`.

## Endpoints
- `GET /health`
- `POST /forecast/technical`
- `POST /forecast/scenarios`
- `POST /validation/walk-forward`
- `GET /validation/factor-requirements`
- `POST /decision` remains disabled and fail-closed.

## Important limitations
- Caller-supplied data is not independently authenticated.
- Passing synthetic CI fixtures verifies code paths only; it does not establish market forecasting skill.
- No live market feed or broker execution is connected.
- The evaluator still needs stronger statistical significance, uncertainty intervals, full costs, liquidity/market-impact modelling and a final untouched holdout before investment use.
