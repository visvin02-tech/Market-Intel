# MarketIntel release notes — 2026-12-11

## Merged changes
- Forecast research scorecard with chronological validation, probability calibration diagnostics and a research-only abstention gate.
- Conditional entry/risk planner with ATR-based invalidation and position sizing.
- Storage archive checksum validation now imports the regular-expression dependency and has focused regression coverage.

## Production acceptance
A merged commit is not proof of deployment. Verify the Render deployed SHA, health/readiness routes, database persistence, market-data freshness and storage connectivity separately. Market-data source authentication, durable database connectivity and R2 credentials remain external acceptance gates.
