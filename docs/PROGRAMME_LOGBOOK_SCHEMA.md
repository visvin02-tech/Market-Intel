# Superseded: programme_logbook

The programme_logbook design is no longer the canonical implementation. MarketIntel now uses the existing development_logbook table as its single runtime development/deployment logbook. See docs/DEVELOPMENT_LOGBOOK.md for the current schema, API, append-only controls and acceptance criteria.

Do not enable the old MARKETINTEL_ENABLE_PROGRAMME_LOGBOOK feature flag or create another logbook table. The existing programme_logbook table observed in PostgreSQL is retained as legacy/unverified data; do not drop it until its contents and row count are inspected.
