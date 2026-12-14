# MarketIntel hourly surveillance — 2026-12-14 08:16 IST

- Observation window: approximately 2026-12-14 02:43–02:50 UTC. Actor: MarketIntel Completion Programme. Baseline main SHA: `5b00b7ee0e7e62b395e58e43edc68682254262ea`.
- Scope: read-only GitHub, Render, Neon and external-source inspection, followed by this documentation-only append. No secrets read or printed; no DB writes/migrations; no deploy, merge, allowlist change, purchase, trade, broker order or IPO application.

## Repository and CI
- Authoritative repository resolved from the actual Render service configuration: [visvin02-tech/Market-Intel](https://github.com/visvin02-tech/Market-Intel), not the similarly named `jeffreymathew/MarketIntel` repository. Default branch `main`; GitHub connector reports admin/push permission.
- Current main SHA: `5b00b7ee0e7e62b395e58e43edc68682254262ea` (docs-only logbook commit).
- Latest three-barrier push run [49194050609](https://github.com/visvin02-tech/Market-Intel/actions/runs/49194050609) completed SUCCESS: barriers 1–3 and final aggregation all passed. Latest scheduled post-test monitor [49200314335](https://github.com/visvin02-tech/Market-Intel/actions/runs/49200314335) completed SUCCESS as a monitor job, not product acceptance.
- Monitor job [151356115802](https://github.com/visvin02-tech/Market-Intel/actions/runs/49200314335/job/151356115802) independently called production `GET /api/health`: HTTP 200, curl exit 0 at 2026-12-14 02:43:39Z. Response identified MarketIntel version 18.0.0 and status ok. The same job's sanitized branch logic recorded GitHub Actions `MARKETINTEL_API_TOKEN` as MISSING; authenticated NSE ingestion therefore remains owner-blocked. Do not disclose or request the token value. Owner action: add the already-authorised Render token as repository Actions secret named exactly `MARKETINTEL_API_TOKEN`.
- Open research PRs remain unresolved. PR #68 (integrated schema-v4/research implementation) is DIVERGED against current main: 34 commits ahead / 29 behind, merge-base `71ccfb5e9ad0e22add0d786d131f653c43a493b3`; do not merge. PR #59 (NSE ingestion) is also DIVERGED: 10 ahead / 53 behind, merge-base `6cba4c3544bcd8d192a7e3027f79ee5749567ba7`; do not merge. Documentation PR #72 is stale/non-mergeable. Other historical research PRs remain open; no mass closure performed.
- Main's current `.github/workflows/public-data-tournament.yml` still bundles collection and auxiliary models in a single 299-minute job. The file references `scripts/public_data_tournament.py` and `scripts/marketintel_advanced_research.py`, which are not present in the current main tree inventory. This requires a current-main workflow/code reconciliation; do not assume the divergent PR #68 implementation has landed or rerun an unchanged workflow.

## Render
- Main service `srv-dc7rcbvlk1mc73fk1j1g`: Oregon, Free, not suspended, public allowlist `0.0.0.0/0`. Latest listed LIVE deployment remains `dep-dcf31mq9lscs73fjcr10`, app SHA `18e44965cb195ba75f10bd3ecc11d63205eaa8dc`; no new deploy was triggered.
- Render internal request logs on instance `srv-dc7rcbvlk1mc73fk1j1g-fqtb7` show repeated `GET /api/health 200` through 2026-12-14 02:47:19Z. Queried main app error/warn logs returned no records. This is positive base-health evidence, not an expanded route smoke.
- External route retrieval for `/api/system/readiness`, `/api/storage/health`, `/api/market-data/status`, `/api/exchange-intelligence/health`, `/api/backtest/health`, `/api/forecast-engine/health` and `/api/historical/health` was not available through the current web retrieval route. Mark these current checks NOT TESTED, not PASS.
- Forecast service `srv-dcai65p7lnhs73bkr7ng`: Singapore, Free, not suspended, public allowlist `0.0.0.0/0`; latest listed LIVE deploy `dep-dce26ogn74is738pe56g`, SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. Its latest available app logs remain stale at 2026-12-13 06:01Z orderly shutdown after earlier `GET /health 200`; no current forecast route/auth verification. No error/warn records returned in queried logs. Do not infer current availability from old logs.

## Neon / database
- Neon project `curly-band-84276734`, default branch `br-young-star-arqyrg6y`, database `marketintel`, role `marketintel_app`, PostgreSQL 16.16, region `aws-us-west-2` (Oregon), matching the main Render service.
- Read-only SQL at approximately 02:48 UTC: schema migration v3; `development_logbook=22`; `mi_exchange_bars=0`; `mi_exchange_evidence=0`; `mi_data_manifests` absent. Public tables include audit, development_logbook, direction_ledger, exchange bars/evidence, neural tables, legacy programme_logbook and schema_migrations.
- Existing no-compute branches remain present: `backup-20261213-0535`, `backup-20261213-v3`, `marketintel-snapshot-pre-v4-2026-12-13`, and restore-drill branch `restore-drill-20261213-1126`. A read-only query on the restore-drill branch returned migration v3, 9 development_logbook rows, zero bars/evidence, and no manifest table. This demonstrates branch-level point-in-time restoration of that older state, but is not an independent encrypted export/restore or a current-state recovery certification. No branch was deleted or modified.

## Model/data forensic gates
- Existing historical tournament metrics remain NON-PROMOTABLE. Prior independent artifact review established: test origins overlap 2024 universe-selection data and include 2023/2024 rather than an untouched 2025-01-01–2026-11-11 holdout; FRED failures are silently swallowed and macro series absent; 784/2,352 rows use training-prevalence baselines rather than model probabilities; all 16 Chronos attempts fail frequency inference; NBEATS is only eight one-origin rows. No corrected artifact has been accepted on current main.
- Current main's tournament workflow is still a single 299-minute job with heavy model packages. The prior timeout was a compute/runtime design failure, but the critical defects above are methodology/observability defects and must be fixed separately.
- Actions source scan: GitHub's official concurrency documentation explains pending-run replacement and the optional `queue: max` behavior; official Freqtrade lookahead-analysis documentation describes perturbing/sliced backtests and comparing indicator/signal outputs to detect future leakage. Adapt only the testing concept; do not copy GPL code. Sources: [GitHub Actions concurrency](https://docs.github.com/en/actions/concepts/workflows-and-actions/concurrency), [Freqtrade lookahead analysis](https://www.freqtrade.io/en/latest/lookahead-analysis/). Proposed measurable adaptation: holdout boundary regression tests plus future-data perturbation tests that fail if pre-cutoff predictions/features change; bounded partition/checkpoint tests and separate core/deep artifacts. Decision: ADAPT narrowly, no new dependency.

## Acceptance matrix
| Gate | Status | Evidence | Next action / accountable dependency |
|---|---|---|---|
| Main branch identity | PASS | `5b00b7ee0e7e62b395e58e43edc68682254262ea` | Keep records current |
| Three-barrier CI | PASS | Run 49194050609, all barriers SUCCESS | Does not certify product |
| Main API base health | PASS (limited) | Monitor 49200314335; HTTP 200 at 02:43:39Z; Render logs through 02:47:19Z | Run expanded smoke via trusted workflow |
| Main extended route smoke | NOT TESTED | Direct route retrieval unavailable | Restore/dispatch safe smoke path |
| Forecast service health/auth | BLOCKED / NOT TESTED | Last app log 2026-12-13 06:01Z; no fresh route check | Obtain fresh independent health/auth evidence |
| Same-region PostgreSQL | PASS | Neon Oregon PG16.16, default branch, migration v3 | Preserve same-region |
| Canonical DB logbook | PASS (inventory) | 22 rows; restore drill has older 9-row snapshot | Continue append-only audit |
| Schema v4 / manifest registry | BLOCKED | migration v3; manifest table absent | Reconcile schema-v4 changes on fresh main branch |
| Production exchange bars/evidence | BLOCKED | 0 / 0 rows | Owner configures Actions secret; then validated ingestion |
| GitHub Actions token | BLOCKED — OWNER | Monitor job confirms missing | Owner adds existing Render token as repository secret `MARKETINTEL_API_TOKEN` |
| Historical PIT adjusted total-return data | BLOCKED | No verified manifest or PIT adjustment | Corporate actions, symbol/ISIN history and publication-time controls |
| Predictive edge | NOT ACCEPTED | Known holdout, macro, probability and frequency defects | Correct tests, rerun, untouched holdout, net costs and statistical validation |
| Intelligence module E2E | NOT TESTED | No current evidence ingestion | Route/schema/source/audit/replay/frontend acceptance |
| Forecast ingress/auth review | BLOCKED | Broad public allowlist; fresh auth evidence absent | Map legitimate callers and verify auth; no policy change without rollback |
| Independent encrypted backup/restore | BLOCKED | Point-in-time branch drill only | Encrypted export, checksum, isolated restore, rollback |
| Broker execution | DISABLED BY POLICY | Binding user decision | Keep disabled; RESEARCH ONLY / NO TRADE |

## Outcome and next action
Outcome PARTIAL. Main service is responding and same-region PostgreSQL is present, but current production route coverage is not fully smoke-tested; forecast health is stale; schema v4 and ingestion are blocked; all existing model metrics remain non-promotable. Immediate owner dependency is the missing Actions secret. Engineering next step is a fresh current-main research branch fixing evaluation-window leakage, FRED diagnostics, probability metric applicability and validated NSE session frequency, plus a bounded/resumable tournament design with future-perturbation tests. Maintain $0 spend, no secret exposure, no unsafe migration, no trading and the 2027-01-01 delivery deadline.
