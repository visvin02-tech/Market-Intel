# IPO lifecycle and realized outcome ledger

The ledger stores rights-permitted, hash-bearing source observations. It supports:
- Idempotent lifecycle event capture and retrieval.
- Realized listing outcomes at open, close and 1/5/20/60-session horizons.
- Transparent percentage return calculations.
- Aggregate outcome coverage and return summaries.

PostgreSQL is used when DATABASE_URL is configured; SQLite is a local fallback. Writes are protected by the existing application-wide admin/auth middleware. The API does not fetch or infer exchange data. Source hashes and rights status are mandatory; data completeness and representativeness remain separately validated.

Endpoints:
- POST /api/ipo/ledger/events
- GET /api/ipo/ledger/{ipo_id}/events
- POST /api/ipo/ledger/outcomes
- GET /api/ipo/ledger/outcomes/summary

The outcome summary is descriptive only. It must not be treated as a calibrated model or used for APPLY until a point-in-time IPO universe, withdrawn/delisted cases, chronological validation and model approval gates are satisfied.
