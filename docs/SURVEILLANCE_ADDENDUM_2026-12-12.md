# MarketIntel surveillance addendum — 2026-12-12 00:16 IST

This addendum supplements `CODER_HANDOFF.md`. It records fresh read-only checks. It does not change application code or production infrastructure.

## Current GitHub state

- Main HEAD remains `a0f36b7395036fb58e05bbf859404d93197651a0` (commit timestamp 2026-12-11 16:24:35 UTC).
- PR #21 (engineering handoff) is OPEN and now reports mergeable=true, mergeable_state=clean. Head SHA: `42026d85d6ee702def15c58dcb3551d7abe60089`. Base SHA: `a0f36b7395036fb58e05bbf859404d93197651a0`.
- PR #21 branch recovery workflow #109, run `48840189545`, completed SUCCESS at 2026-12-11 17:48:18 UTC. The job breakdown confirms Barrier 1 PASS; Barriers 2 and 3 SKIPPED because Barrier 1 passed. This is not an independent three-barrier pass.
- Main source refresh #157, run `48844136780`, completed SUCCESS at 2026-12-11 18:09:18 UTC.
- Main post-test health monitor #263, run `48840484598`, completed SUCCESS at 2026-12-11 17:49:27 UTC.
- Production route smoke #2, run `48824616964`, previously completed SUCCESS at 2026-12-11 16:24:54 UTC.
- Forecast CI #29, run `48824156307`, completed SUCCESS at 2026-12-11 16:25:09 UTC on SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Exchange ingestion workflow #1, run `48834465205`, completed FAILURE at 2026-12-11 17:16:59 UTC. The configuration validation step failed because repository secret `MARKETINTEL_API_TOKEN` was unavailable to the workflow; the ingestion step was SKIPPED. This is a repository secret/configuration blocker, not evidence of an NSE/BSE endpoint outage. No secret value was accessed.

## Current Render state

Main service:
- ID `srv-dc7rcbvlk1mc73fk1j1g`, URL https://marketintel-v12-o4qc.onrender.com
- Region Oregon, plan Free, configured branch main, auto-deploy on commit.
- Latest deployment remains `dep-dce26pl9fdbs73en8gm0`, LIVE at `fb276c4018d0255b4832cfcfb3952f47953a3927`.
- Service network allowlist is `0.0.0.0/0` (public). This requires a security review and least-privilege restriction plan; no change was made.
- Direct service environment key names: `MARKETINTEL_API_TOKEN`, `PYTHONUNBUFFERED`. Linked environment groups are not included by this listing; absence of other variables is not established.

Forecast service:
- ID `srv-dcai65p7lnhs73bkr7ng`, URL https://marketintel-forecast-engine.onrender.com
- Region Singapore, plan Free, configured branch `marketintel-forecast-engine-deploy`, auto-deploy on commit.
- Latest deployment remains `dep-dce26ogn74is738pe56g`, LIVE at `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Service network allowlist is `0.0.0.0/0` (public). Authentication review is required.
- Direct service environment key names: `PYTHONUNBUFFERED`. Linked environment groups were not inspected.

## Fresh PostgreSQL verification — important correction to previous network-error narrative

A new Render Postgres inspection and single-statement SQL query succeeded in this cycle.

- Instance: `dpg-dc7rebl9el5s7390udi0-a`
- Status: available; PostgreSQL 16; database `marketintel_v12_db`; Singapore; Free plan.
- Expiry: 2027-01-01 06:14:06 UTC.
- High availability: disabled. Connection pool: none. Read replicas: none.
- Current allowlist observed: `223.237.30.176/32`, `216.24.60.109/32`, `216.24.60.110/32`. The earlier reported `216.24.60.108/32` requirement was not reproduced in this successful read-only query; do not add it based on the earlier error alone.
- Read-only query returned database name `marketintel_v12_db`, PostgreSQL version `16.16`, current schema `public`.
- A separate information_schema query returned an empty list: **zero non-system tables**.
- Render active-connections metrics showed zero connections for all sampled points between 2026-12-11 17:47 and 18:47 UTC.

Interpretation: the database is reachable through the Render connector, but the application is not demonstrated to use it. Empty public schema and zero sampled connections are consistent with an unused/uninitialized database, but do not by themselves prove the app's runtime storage mode. Main app is Oregon and database Singapore, so region mismatch remains. No schema migration, database write, allowlist edit, credential retrieval or cutover was performed.

## API endpoint inspection limitation

Direct API URLs could not be fetched through the web inspection channel in this run. Historical route-smoke and Render request-log evidence remain available, but no new HTTP response is claimed here. Render request logs queried for the period beginning 2026-12-11 18:00 UTC returned no records for either service. Re-run authenticated/unauthenticated endpoint smoke through the approved GitHub workflow or an authorized runtime probe.

## Scheduled automation state

The following ChatGPT automations were found enabled and active:
- MarketIntel hourly surveillance.
- MarketIntel evening market close.
- MarketIntel morning market brief.

The latest surveillance automation result still reflects the previous finding about missing GitHub secret. This addendum is a new read-only audit; no automation settings were changed.

## Updated milestone ledger

| Phase / owner | Status | Last attempt | Retry count this cycle | Next action | Acceptance test | Blocker |
|---|---|---|---:|---|---|---|
| P0 Platform / SRE | PARTIAL | 2026-12-12 00:16 IST | 1 read-only audit | Verify runtime app DB and current readiness endpoints; inspect linked env groups | Deployed SHA, route inventory, runtime DB fingerprint and readiness all agree | DB empty and no active connections; endpoint probe unavailable in this run |
| P1 Backend / QA | PARTIAL | 2026-12-11 17:48 UTC | 0 | Keep PR #21 open for review; do not merge automatically | Reviewed documentation PR and CI; full application tests/security scan green | Recovery workflow barriers 2/3 skipped; PR #21 not merged |
| P2 DevOps / DB owner | BLOCKED | 2026-12-12 00:16 IST | 1 | Confirm application runtime DB target, backup, region plan and expiry strategy with owner | Durable same-region DB, schema, backup/restore, restart persistence and rollback verified | Empty database; app/DB region mismatch; free expiry; plan/approval needed |
| P3 Data engineering | BLOCKED | 2026-12-11 17:16:59 UTC | 1 failure observed | Owner configures existing GitHub Actions secret securely; then run workflow and inspect provider/entitlement settings | Successful ingestion response plus timestamp/freshness, provenance, coverage, deduplication, rate-limit and independent reconciliation | `MARKETINTEL_API_TOKEN` missing in GitHub Actions; licensed BSE/filing/live provider entitlement not verified |
| P4 Quant research | BLOCKED for promotion | 2026-12-11 16:25 UTC | 0 new model trials | Obtain point-in-time five-year dataset and audit actual forecast engine/training artifacts | Full cutoff-safe walk-forward, benchmark, cost, uncertainty, regime and independent reproducibility scorecard | No accepted dataset; no model-superiority evidence |
| P5 QA/SRE | PARTIAL | 2026-12-11 17:49 UTC | 0 | Run endpoint auth matrix, stale/conflicting feed simulation, backup/restore and load tests | End-to-end recovery and security scorecard with no skipped critical checks | Data and database dependencies; public service network allowlists need review |

## Safe next actions

1. Repository owner configures the already-required GitHub Actions secret through GitHub Settings > Secrets and variables > Actions. Do not place its value in code, logs or chat. Re-run the ingestion workflow only after the key is present.
2. Database owner confirms which database the main service uses at runtime. Inspect linked Render environment groups and safe health diagnostics; do not expose connection strings.
3. Resolve the database region/expiry and backup plan before any migration or cutover. No paid plan or new database is authorized by this addendum.
4. Review the public `0.0.0.0/0` service allowlists and forecast endpoint authentication; agree a narrow access plan before changing network policy.
5. Run the forecast acceptance protocol using the 2026-11-11 information cutoff. Keep research-only/no-trade state until statistical promotion criteria pass.

**Decision safeguard:** RESEARCH_ONLY / NO TRADE. No orders or IPO applications were placed. No paid service, billing, credentials, database writes, migrations, deployments or access-control changes were made.
