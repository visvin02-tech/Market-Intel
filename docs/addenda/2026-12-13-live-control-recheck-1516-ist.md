# MarketIntel live control recheck — 2026-12-13 15:16 IST

**UTC:** 2026-12-13 09:46  
**Repository:** https://github.com/visvin02-tech/Market-Intel  
**Outcome:** PARTIAL — core service LIVE; full platform acceptance remains open.

## Verified observations

- Main Render service `srv-dc7rcbvlk1mc73fk1j1g`: Oregon Free; LIVE deployment `dep-dcf31mq9lscs73fjcr10`, SHA `18e44965cb195ba75f10bd3ecc11d63205eaa8dc`; deployment completed 05:45:54 UTC.
- Render application logs contain repeated `GET /api/health 200` through 09:04:02 UTC and graceful shutdown at 09:04:08 UTC. This is not a substitute for the extended production smoke.
- Forecast service `srv-dcai65p7lnhs73bkr7ng`: LIVE deployment `dep-dce26ogn74is738pe56g`, SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deployed 11 December 16:24:32 UTC.
- Render currently lists two web services and no dedicated background worker.
- PR #68 is OPEN; PR #67 is also OPEN. No merges or closures performed.
- Tournament run `49076326880`: collection and chronological benchmark succeeded; advanced model/auxiliary dataset job remains in progress; artifact upload pending; artifact list empty.
- Direct web route probes were inaccessible. No fresh readiness payload, production route smoke or DB row-count query is claimed. Last accepted production baseline is smoke #18/schema v3/Oregon PostgreSQL; historical market bars/evidence count was zero.
- Public ingress and forecast authentication review remain open. No configuration, secret, DB, billing or network changes made.

## Acceptance matrix

| Gate | Status | Evidence / next action |
|---|---|---|
| Main deployment | PASS | Live deploy above; repeat full smoke |
| Historical smoke | PASS (prior evidence) | Run fresh after next accepted deploy |
| PR #68 CI | PASS (prior exact-head evidence) | Keep exact-head checks current |
| Tournament artifacts | BLOCKED | Finish run; review coverage and scorecard |
| NSE ingestion | BLOCKED | Owner-managed Actions authentication / OIDC |
| Schema v4 | NOT DEPLOYED | Review migration, backup and rollback first |
| PIT adjusted data/model | BLOCKED | Corporate actions, universe history, costs, holdout |
| Intelligence E2E | BLOCKED | Provenance, stale-data tests, replay, UI parity |
| Forecast security | BLOCKED | Auth and public ingress review |
| Independent backup/restore | BLOCKED | Encrypted export and separate-target restore |
| Full production smoke | NOT TESTED | Direct route retrieval unavailable |

## Next actions

1. Complete and inspect tournament artifact.
2. Reconcile PR #68 with #67; do not merge solely on green CI.
3. Resolve authenticated ingestion without exposing secrets.
4. Gate schema-v4 deployment on backup/rollback evidence.
5. Verify production data ingestion, PIT validation, security, modules and dashboard parity.

No paid service, trade, broker order, IPO application or irreversible operation was used. Maintain **RESEARCH ONLY / NO TRADE**.
