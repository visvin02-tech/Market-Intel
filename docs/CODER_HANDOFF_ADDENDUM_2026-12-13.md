# MarketIntel coder handoff addendum — 2026-12-13

This addendum supersedes older operational assumptions in earlier sections of docs/CODER_HANDOFF.md where they conflict with the current owner decisions. Retain the earlier history; do not erase prior evidence.

## Binding owner decisions
- Database: same_region; target PostgreSQL in the same region as the main application (Render Oregon).
- Market data: existing; use already-authorised sources and public/free datasets only after provenance and terms review.
- Spending: zero purchase; no paid service, paid API, subscription, paid trial requiring payment details, paid infrastructure upgrade, paid data/model endpoint, or paid provider activation. Public documentation review is permitted; paid services must not be accessed.
- No live trades, broker orders or IPO applications. Keep RESEARCH ONLY / NO TRADE whenever validation is incomplete.

## Current deployment and code state
- Main Render service srv-dc7rcbvlk1mc73fk1j1g is Oregon/Free. Latest application-code deployment dep-dcf2cenf3r2c73fg7il0 is LIVE at 4857ec635d0357cb12da1de866cc3fcdb609fd87. Render logs show startup complete and base /api/health HTTP 200.
- Forecast service srv-dcai65p7lnhs73bkr7ng is Singapore/Free; it is not co-located with the main app.
- The app health endpoint explicitly returns database=postgres_configured only when DATABASE_URL is present; otherwise it returns sqlite_ephemeral. It also reports market_data=NOT CONNECTED when MARKET_DATA_JSON_URL is absent and reports API-token presence without exposing the token.
- Direct environment-key lists do not include DATABASE_URL or MARKET_DATA_JSON_URL, but linked environment groups are not included in those lists. Use the live health payload and inspect linked groups before concluding they are absent.
- The historical router is included in main.py; CI recovery runs #147 and #151 passed all three barriers. Run #163 exposed a final aggregation expression bug even though all three barrier jobs passed; PR #37 corrected hyphenated job output access with bracket notation. Run #170 passed all three barriers and final aggregation.
- PR #31, #33, #34 and #37 are merged. PR #38 is the current clean-base research pipeline PR; a free-only tournament run is in progress. The previous tournament run #33 failed at compile due a literal escaped newline; that defect was corrected before the current run.

## Database decision and free alternative
- Existing Render PostgreSQL dpg-dc7rebl9el5s7390udi0-a is PostgreSQL 16, Singapore, Free, expires 2027-01-01 06:14 UTC, has no HA/pool/replicas, and a read-only inspection found no non-system tables. It is not accepted as the durable production database.
- Neon Free in Oregon aws-us-west-2 is the preferred exact-region candidate: 1 GB, 100 CU-hours/month, 5 GB egress/month, no credit card, and 6-hour Free instant-restore window. Compute scales to zero after five minutes idle. Build an independent encrypted backup and restore test; do not treat the six-hour restore window as a long-term backup.
- The Neon connector has been suggested but is not yet connected. Do not create or configure a project until the connector/account is available and the exact $0 Free plan is confirmed. No payment method or paid add-on is permitted.
- Until a durable database is connected and restore-tested, keep the version-controlled GitHub logbook as the development record and mark runtime DB audit persistence as BLOCKED. Do not silently use ephemeral SQLite as a durable fallback.

## Market-data source policy and expanded history
- Official NSE reports include daily bhavcopy, UDiFF, security-wise price-volume archives, historical index data and derivatives archives. NSE's 2024 circulars identify the July 8, 2024 transition from older CM bhavcopy to UDiFF; use a two-era parser and validate each era against official source samples.
- Do not use NSE's paid EOD historical trade-data subscription under the zero-purchase decision.
- TejHQ's public Parquet dataset advertises NSE history from 2010-01-04, adjusted prices, corporate actions, symbol history, liquidity universe and delivery data. Its terms are personal-use-only, do not permit raw-data redistribution, and the maintainer states it holds no NSE/BSE data licence. MIT covers pipeline code only, not data. Do not ingest it until personal-only use is confirmed; if the project is for a business, clients or multiple users, exclude it. No TejHQ paid F&O endpoints may be used.
- The current 2024-2026 artifact is not a five-year point-in-time dataset. Extend the official free archive pipeline or use a terms-compatible public dataset only after verification. Resolve symbol/ISIN changes, delistings, adjusted total returns, publication timestamps and macro vintages.

## Model and module acceptance
- Free-only research code excludes hosted TimeGPT, TimesFM 3.0 restricted pretrained weights and unofficial Yahoo hourly data. Chronos-3 and NeuralForecast may run locally under their open-source licenses. HAR-RV remains blocked without an authorised open intraday dataset.
- Both baseline and advanced stock universes must be selected using pre-test 2024 liquidity, not 2026 outcomes. Macro factor groups must be absent when macro series are empty. Historical-prevalence probabilities must be labelled as baselines, not model-generated probabilities.
- The initial data artifact contained 1,521,671 NSE EOD rows (2024-01-01–2026-11-11), 3,151 symbols, 95,808 index rows, 5,938 corporate-action rows and 11,374 legacy financial-results rows. Macro series were empty; 54 index parsing failures were observed; corporate-action broadcast timestamps were missing. This is not accepted as complete point-in-time data.
- main.py currently mounts routers for consumer VOC, IPO, IPO demand/feed, market data/open, readiness, trade preflight, decision scenarios, market sensing, pre-inflection, exchange intelligence, backtesting, forecast engine, neural intelligence, storage, risk planning and historical intelligence. Router inclusion is code presence, not module acceptance.
- The readiness endpoint still reports end-to-end trade as BLOCKED_NO_TRADE because fresh authorised data, full research engine, durable DB and validated risk policy are not complete; broker integration is intentionally disabled.
- Each module needs route/schema tests, evidence provenance, contrary evidence, stale/conflict tests, persistence, audit, deterministic replay and frontend/backend consistency before acceptance.

## Required next steps
1. Capture the current free-only tournament run result and artifact; fix any compile/data/model failure with a targeted bounded retry.
2. Verify the extended production smoke against live routes: historical health, stored-decision fail-closed response, readiness, storage, unauthenticated write rejection and health payload database/market-data state.
3. Connect Neon Free Oregon, create schema on an isolated branch, add append-only audit tables, configure secrets securely, test restart persistence, export/restore and rollback. No cutover until all checks pass.
4. Extend official NSE history to at least five years with a two-era parser, source hashes, corporate-action adjustment, symbol history and delisted universe treatment.
5. Build actual dated macro series and validate FRED/RBI/other public source availability; empty macro inputs must remain unavailable.
6. Complete nested walk-forward, untouched holdout, transaction-cost, statistical-significance, multiple-testing, regime and stress tests.
7. Accept IPO, sector-to-company, pre-inflection, Aurobindo Pharma, Milky Mist, VOC, portfolio/risk and dashboard modules individually only when their evidence matrix is complete.

## Append-only engineering record
Every future work unit must record UTC/IST timestamp, repository branch and SHA, files changed, dependency versions/licences, workflow IDs and outcomes, Render deploy ID/SHA, source/data manifest and hashes, database migration/backup state, test evidence, residual risk and next action. Never store secrets or private financial/user data in the public repository.
