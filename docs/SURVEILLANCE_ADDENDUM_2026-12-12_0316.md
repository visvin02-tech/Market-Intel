# MarketIntel surveillance addendum — 2026-12-12 03:16 IST

This is a read-only operational snapshot plus a documentation-only handoff merge. It is not production go-live certification.

## GitHub and recovery pipeline

- Main HEAD before handoff merge: `0e8712a06b737b7f3544225e74d8b8bf4875507f`.
- PR #22 merged at 2026-12-11 20:47:20 UTC. Merge commit: `0e8712a06b737b7f3544225e74d8b8bf4875507f`.
- Main recovery workflow #113, run `48872465691`, completed success. Independent job inspection confirmed Barrier 1, Barrier 2, Barrier 3 and Final status all completed successfully. This is the first verified all-three-barrier pass on the main merge SHA.
- PR #21 was documentation-only (four files under `docs/`), mergeable, and all four recovery workflow jobs on head `dbda9cd558b8051b90a87680f05b2c3573e582d8` passed. It was squash-merged during this surveillance run. Merge SHA: `fcd927c51f6694367a564f9892760071c1bf3d2d`. No application code or production configuration was changed by this merge.
- Latest source refresh workflow #159, run `48873375269`, reports overall success, but its `Refresh configured market/news adapters` step was explicitly SKIPPED. This is not evidence of a source refresh or live feed.
- Main post-test health monitor #271, run `48879657680`, reports success.
- PR #18 and #20 remain merged to main; PR #19 remains merged to the forecast deployment branch; PR #17 is closed unmerged/superseded.

## Render production and drift

Main Render service:
- Service `srv-dc7rcbvlk1mc73fk1j1g`, Oregon, free plan, auto-deploy enabled for `main`.
- Latest recorded live deployment remains `dep-dce26pl9fdbs73en8gm0`, SHA `fb276c4018d0255b4832cfcfb3952f47953a3927`, completed 2026-12-11 16:23:52 UTC.
- Main HEAD after PR #22 is `0e8712a06b737b7f3544225e74d8b8bf4875507f`; after documentation PR #21 merge it is `fcd927c51f6694367a564f9892760071c1bf3d2d`.
- The intervening PR #22 commit changes only `.github/workflows/ci.yml`; PR #21 adds four documentation files. Therefore the known production-vs-main drift is workflow/documentation only, not application-code drift. The app deployment is not claimed to include these non-runtime changes.
- Render service events showed no deployment after the 16:23:52 UTC deployment. No production deploy was initiated because the later changes are workflow/documentation only.
- Render application logs show repeated `GET /api/health 200` through 2026-12-11 21:44:31 UTC. The instance then logged orderly shutdown at 21:44:36 UTC. This is historical route evidence; no direct fresh HTTP request or readiness payload was available in this cycle.
- Service network allowlist remains `0.0.0.0/0`; endpoint authentication/least-privilege review is still required.
- Forecast service `srv-dcai65p7lnhs73bkr7ng`, Singapore, free plan, remains on branch `marketintel-forecast-engine-deploy`; deployment `dep-dce26ogn74is738pe56g`, SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, status live in the last deployment listing. No new forecast deployment was required.

## Environment and data configuration

- Direct Render env-key inventory for main: `MARKETINTEL_API_TOKEN`, `PYTHONUNBUFFERED`. Forecast service: `PYTHONUNBUFFERED`. Linked environment groups were not inspected; absence of other keys is not established.
- Exchange workflow `.github/workflows/exchange-ingestion.yml` requires GitHub Actions secret `MARKETINTEL_API_TOKEN`. The previously recorded run `48834465205` failed at configuration validation because the secret was missing. No secret value was read or modified.
- Database `dpg-dc7rebl9el5s7390udi0-a`: PostgreSQL 16, Singapore, free, available, no HA, no pool, expiry 2027-01-01. Read-only connector query succeeds.
- Latest schema inventory returned no user tables (empty result). Active-connection metrics showed 0 for most five-minute samples between 20:30 and 21:45 UTC, with a single sample of 1 at 21:00 UTC. This does not demonstrate application persistence.
- Main service is Oregon; database Singapore. Runtime DB URL and linked env groups are unverified. Do not migrate, create resources, change allowlists, or alter billing without approval and backup/rollback evidence.
- R2 credentials/archive operation remain unverified.
- No licensed/reconciled live NSE/BSE feed or five-year point-in-time dataset is evidenced. Source refresh #159 skipped its adapter execution.

## Automation status

The three ChatGPT automations were independently found enabled:
- Hourly Live Surveillance.
- Daily Morning Market Brief.
- Daily Evening Market Close.

GitHub scheduled workflows are separate. A green scheduled workflow with a skipped ingestion/refresh step is not a successful data-feed acceptance.

## P0–P5 milestone ledger

| Phase / owner | Dependency | Target window | Status | Last attempt | Retry count this run | Next action | Acceptance test | Blocker |
|---|---|---|---|---|---:|---|---|---|
| P0 Platform/SRE | Render + app diagnostics | Day 0–1 | Partial | 03:16 IST | 1 service/event/env/DB audit | Inspect linked env groups and runtime DB fingerprint; recheck readiness | Current deployed SHA, health/readiness routes, actual persistent DB | No direct fresh readiness response; DB not proven used |
| P1 Backend/QA | Green CI/review | Day 1–2 | Recovery gate passed; release partial | 03:16 IST | 0 new code retries | Recheck post-merge main SHA and application-code diff | All barriers pass, security checks and production routes verified | Production app still on prior application SHA; security review open |
| P2 DevOps | Owner approval, backup, DB access | Day 2–4 | Blocked | 03:16 IST | 1 read-only DB/schema/metrics inspection | Establish secure runtime DB configuration and backup plan | Persistent schema/data across restart and restore rehearsal | Empty schema, region mismatch, free DB expiry; credentials/group unknown |
| P3 Data engineering | GitHub secret + licensed source entitlement | Day 3–6 | Blocked | 03:16 IST | 0 retries of unchanged missing-secret job | Owner configures GitHub Actions secret; confirm provider entitlement | Actual EOD/live snapshot, freshness, coverage, provenance, duplicates, fallback and independent reconciliation | Secret missing on prior run; source refresh step skipped; licensed feed unverified |
| P4 Quant research | Point-in-time dataset and complete engine audit | Day 5–8 | Blocked / research-only | Prior forecast CI #29 | 0 real-data trials | Obtain common point-in-time dataset, audit engine and build scorecard | Full horizon-specific walk-forward, untouched holdout, after-cost and statistical promotion gate | No five-year adjusted point-in-time dataset or independent reproducibility |
| P5 QA/SRE | P0–P4 | Day 8–10 | Partial | 03:16 IST | 0 full E2E retries | Auth, stale/conflicting feed, backup/restore, load and recovery tests | Complete signed go-live scorecard; every critical fault fails closed | DB, feed, security and forecast acceptance open |

## Safety and next priorities

- Keep decision status `RESEARCH_ONLY / NO TRADE`.
- No broker or IPO action was performed.
- No secrets were exposed or changed.
- No paid plan, billing, DB migration, allowlist, or production deploy was changed.
- Next priority order: (1) owner supplies missing GitHub secret and confirms licensed source access; (2) establish application-to-Postgres persistence and backup; (3) verify current health/readiness and endpoint auth; (4) obtain five-year point-in-time dataset and run full forecast protocol; (5) complete E2E operational acceptance.

## Public framework benchmark references

- QuantConnect LEAN: https://github.com/QuantConnect/Lean — event-driven engine, historical data normalization and live/backtest architecture patterns.
- NautilusTrader: https://github.com/nautechsystems/nautilus_trader — deterministic event-driven replay and execution/risk architecture.
- MLflow: https://github.com/mlflow/mlflow — experiment tracking, model lineage and registry patterns.

These are public-source design references only. License review and testable integration work remain required; no claim of completed integration is made.
