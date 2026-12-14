# Forecast service access hardening — 2026-12-14

## Observed production caller

Render request logs show the main Oregon MarketIntel app's server-side calls to the Singapore forecast service arriving from `74.220.48.219`. The same source was correlated with main-app `/api/forecast-engine/health` requests. Public request logs also show unrelated external probes against `/openapi.json` and `/decision`; the latter returned the prototype's HTTP 409 fail-closed response.

The observed source is within Render's Oregon egress allocation `74.220.48.0/20`. Render's documentation says outbound addresses are regional ranges shared across services and that a service can use any IP in its assigned ranges. The range is therefore a shared regional trust boundary, not a dedicated identity for this app.

References:
- Render outbound IP documentation: https://render.com/docs/outbound-ip-addresses
- Render geofeed / address registration: https://render.com/geofeed.csv
- Range evidence: https://ipregistry.co/AS16509/74.220.48.0/24 and https://ipv4.bgp.he.net/net/74.220.55.0/24

## Change

- Disable public OpenAPI, Swagger and ReDoc endpoints.
- Keep only `GET /health` public for service monitoring.
- Require every forecast, decision and validation endpoint to originate from a configured trusted CIDR.
- Fail closed with 503 if the allowlist is absent or malformed; return 403 for untrusted clients.
- Bound technical input to 625–2,500 bars, scenario input to at most 10 scenarios, and validation inputs to 2,500 rows.
- Use the observed Render Oregon shared egress CIDR `74.220.48.0/20` as the initial trusted range. This is not exclusive to the main app; it includes other Oregon Render services. It can change, so monitor denied requests and update only from verified Render outbound ranges.

## Rollback / acceptance

Set or remove `FORECAST_TRUSTED_CALLER_CIDRS` only after reviewing the current Render service's outbound ranges. If the main app's proxy smoke returns 403, keep model routes fail-closed, inspect the denied source IP, and add only a verified Render Oregon range. Do not reopen public model access. The health endpoint remains available throughout.

No dedicated outbound IP, paid plan, secret, database or broker connection is required.
