# Forecast proxy abuse controls — 2026-12-14

The main MarketIntel app exposes server-side proxy routes under /api/forecast-engine. The Singapore forecast service is being restricted to Render Oregon egress, but that alone does not stop a public caller from using the main app as a proxy. This change adds bounded request controls to the main app.

- Per-client, per-route sliding-window limits: health 60/min; technical forecast 10/min; scenarios 20/min; factor requirements 30/min; walk-forward validation 3/min; disabled decision route 30/min.
- JSON request bodies are capped at 2 MiB before forwarding.
- Rate-limited requests return HTTP 429 with a Retry-After header.
- Client identity uses the ASGI peer address; caller-supplied X-Forwarded-For is not trusted.
- The limiter is in-memory and resets on process restart or instance replacement. It is a free-tier abuse guard, not a substitute for user authentication or a distributed WAF.
- Forecast outputs remain research-only; the decision route remains disabled and no trading action is possible.

Residual security requirement: the main app's broader data APIs still need a user-authentication review. Do not describe rate limiting as authentication.
