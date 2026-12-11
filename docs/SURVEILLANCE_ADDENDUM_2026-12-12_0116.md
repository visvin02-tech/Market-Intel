# MarketIntel Surveillance Addendum — 2026-12-12 01:16 IST

## Snapshot and evidence

This addendum supersedes earlier assumptions only where it contains newer evidence. It does not declare production readiness.

### GitHub
- Main HEAD: `a0f36b7395036fb58e05bbf859404d93197651a0`.
- PR #18 merged to main; PR #19 merged to `marketintel-forecast-engine-deploy`; PR #20 merged to main. PR #17 is closed unmerged/superseded.
- PR #21 (engineering handoff) is open and clean/mergeable at head `92ffe759cc7d3ec04491c3e89e18f768b9e8a5a1`; not merged.
- PR #21 run #110, GitHub run `48851183771`: Barrier 1 passed; Barrier 2 and Barrier 3 were skipped. This is not a complete three-barrier acceptance.
- PR #22, `Make all three recovery barriers independent and mandatory`, is open at head `2a8f9162c7ac6af76f3518fac87ccddb143dfa77`. Workflow-only change: Barrier 2 and 3 run independently, final-status requires all three barriers true. Run #111 (`48861923203`) was queued at snapshot; no conclusion yet. Do not merge until all three jobs and final status pass.
- Exchange ingestion workflow run #1 `48834465205` failed at configuration validation because GitHub repository secret `MARKETINTEL_API_TOKEN` was absent; the ingestion request was skipped. The workflow source confirms it requires this secret. No secret value was accessed or changed.
- Source refresh run #158 `48860049232` succeeded, but workflow code explicitly skips refresh when the same secret is missing; inspect job output before interpreting success as data refresh.
- Forecast engine run #29 `48824156307` succeeded at deployed SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. Forecast API code labels itself a research prototype, reports `live_market_data=false`, `broker_execution=false`, and its `/decision` endpoint intentionally returns HTTP 409. Caller-supplied bars are marked unverified; model output is not live-trading eligible.

### Render
- Main service `srv-dc7rcbvlk1mc73fk1j1g`, Oregon, free plan, configured branch main; current deployment `dep-dce26pl9fdbs73en8gm0`, SHA `fb276c4018d0255b4832cfcfb3952f47953a3927`, status live.
- Forecast service `srv-dcai65p7lnhs73bkr7ng`, Singapore, free plan, configured branch `marketintel-forecast-engine-deploy`; deployment `dep-dce26ogn74is738pe56g`, SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, status live.
- Both services have network allowlist `0.0.0.0/0`; public reachability requires endpoint-level authentication review.
- Direct service env-key names: main has `MARKETINTEL_API_TOKEN`, `PYTHONUNBUFFERED`; forecast has `PYTHONUNBUFFERED`. Linked environment groups are not included in this listing and remain uninspected.
- Render PostgreSQL `dpg-dc7rebl9el5s7390udi0-a`: available, PostgreSQL 16, Singapore, free plan, no HA, no connection pool, expires 2027-01-01. Current allowlist includes `223.237.30.176/32`, `216.24.60.109/32`, `216.24.60.110/32`.
- A fresh read-only SQL query succeeded and returned database `marketintel_v12_db`, PostgreSQL 16.16, UTC timezone, and zero public tables.
- Render metrics for 2026-12-11 18:50–19:50 UTC show PostgreSQL active connections = 0 at every five-minute sample. Main service HTTP request-count/latency metrics were empty; CPU/memory metrics stopped after 19:10 UTC. Forecast service metrics were empty in this window. This is insufficient to prove current HTTP availability or DB use. Service control-plane status is live, but current direct API health/readiness could not be independently fetched in this run.
- The application README says Render's SQLite fallback is ephemeral when `DATABASE_URL` is not configured. Because the direct main-service env listing does not show `DATABASE_URL` and linked groups are not inspected, the likely SQLite fallback is a hypothesis requiring runtime confirmation, not a proven fact.

### Schedules
- Hourly Live Surveillance automation: active.
- MarketIntel Morning Market Brief: active, daily 09:00 IST.
- MarketIntel Evening Market Close: active, daily 21:30 IST.
- GitHub source refresh runs every 15 minutes; current successful run may be a skip if token missing.
- GitHub exchange ingestion scheduled weekdays at 16:00 UTC / 21:30 IST; last observed run failed before ingestion due missing secret.

## Newly diagnosed workflow defect and targeted fix

The existing `.github/workflows/ci.yml` made Barrier 2 conditional on Barrier 1 failing, Barrier 3 conditional on both prior barriers failing, and the final status accepted any one barrier passing (logical OR). Thus a green run could contain skipped barriers. This violates the requested independent acceptance protocol.

PR #22 changes the workflow so all barriers run independently and final status requires all three to pass. Await run #111 and verify each barrier's own conclusion before merge. If this change causes deterministic failures, inspect artifacts and fix the underlying issue; do not weaken the acceptance gate.

## Updated milestone ledger

| Phase / owner | Status | Dependency | Last attempt / retry | Next action | Acceptance | Blocker |
|---|---|---|---|---|---|---|
| P0 Platform/SRE | Partial | Render and app diagnostics | SQL read-only succeeded; fresh API check unavailable | Verify current API health/readiness, linked env groups and runtime DB identity | Current deployed SHA, routes, health, runtime persistence independently confirmed | No fresh direct HTTP proof; zero DB tables; zero DB connections sampled |
| P1 Backend/QA | Partial | PR review and complete CI | PR #22 run #111 queued; PR #21 run #110 had barriers 2/3 skipped | Wait for #111 and inspect all barrier jobs; resolve PR #21 CI state | All barriers independently pass; production routes smoke and full tests pass | Missing independent barrier evidence; exchange workflow config |
| P2 DevOps | Blocked | Owner access, backups, plan approval | Fresh SQL read-only query; no writes | Confirm linked env groups/runtime DB; secure backup and restore plan; request approval for paid/same-region DB | Restart persistence, migration rehearsal, verified restore, rollback | Zero public tables, zero sampled active DB connections, region mismatch, expiry 2027-01-01 |
| P3 Data engineering | Blocked | GitHub secret and licensed providers | Exchange run #1 failed before ingestion | Owner configures GitHub secret; verify Render token matching without exposing value; then controlled EOD ingestion | Timestamp, freshness, coverage, provenance, duplicates, rate limits, outage fallback and independent reconciliation | GitHub secret missing; BSE/filings/provider entitlements and historical dataset unverified |
| P4 Quant research | Blocked for promotion | Point-in-time data and audited engine | Forecast CI #29 passed code/smoke only | Build common five-year point-in-time dataset; audit actual engine, logs, retraining and model artefacts; run prescribed OOS protocol | Full scorecard with hashes, fold boundaries, metrics, CI, trial count, stress tests and reproducibility | No dataset or model superiority evidence; forecast API explicitly research-only |
| P5 QA/SRE | Partial | P0–P4 | Production smoke workflow exists; current metrics sparse | Verify auth, stale/conflict fail-closed, backup/restore, load and alerting | Signed end-to-end go-live acceptance | Runtime DB, feed and current API evidence incomplete |

## Immediate owner actions
1. Configure the already expected GitHub Actions secret `MARKETINTEL_API_TOKEN` through GitHub repository settings. Do not put the value in chat or code.
2. Verify whether Render's linked environment groups provide `DATABASE_URL`; if not, owner must supply/configure the internal connection securely after confirming database identity. Do not change billing, network allowlists or storage cutover without approval.
3. Verify current main and forecast endpoint health/readiness directly and inspect current Render logs. Empty metrics are not proof of outage but also do not prove healthy traffic.
4. Await PR #22 independent-barrier run #111; do not merge while any barrier is skipped or failing.
5. Obtain authorized/licensed market data and historical point-in-time dataset before any forecasting promotion.

**Safety state:** RESEARCH_ONLY / NO_TRADE. No broker actions, IPO applications, credential changes, billing changes, database writes, migrations, allowlist changes or production deployments were performed in this surveillance cycle.
