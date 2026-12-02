# MarketIntel V12.2 — Platform-wide Direction API

This repository is being initialized for the V12.2 direction-ledger deployment.

## Deployment state
- The V12.2 patch archive was locally tested (11 tests passed).
- The production app must fail closed: publishing is disabled until `MARKETINTEL_API_TOKEN` is set as a secret environment variable.
- Market data, research sources, and deployment hosting must be connected/configured separately. This service does not fabricate evidence or prices.

## Run
```bash
pip install -r requirements.txt
export MARKETINTEL_API_TOKEN="replace-with-a-long-random-secret"
uvicorn main:app --host 0.0.0.0 --port 8000
```

## API
- `GET /api/health`
- `GET /api/intelligence/directions?domain=IPO&limit=25`
- `POST /api/intelligence/direction` — requires `Authorization: Bearer <MARKETINTEL_API_TOKEN>`

Unverified or conflicting evidence yields `NO RECOMMENDATION`; clients are not asked to perform verification. The service records outstanding verification work internally.

See `render.yaml` for Render Blueprint configuration. Add the secret in the Render dashboard after creating the service.
