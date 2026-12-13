# MarketIntel hourly surveillance addendum — 2026-12-14 05:16 IST

## Scope
Read-only GitHub, Render and Neon inspection. Documentation-only update; no production/database writes, migrations, deployments, merges, secrets, billing, network changes or trading actions.

## Evidence
- Main SHA at branch creation: `96ca77cac93cc94c337315fa9380ce2eb25e6d6c`; main recovery CI run [49161853678](https://github.com/visvin02-tech/Market-Intel/actions/runs/49161853678) SUCCESS across three barriers and aggregation.
- PR #68 remains open/non-mergeable at `6f4ab59553669b3271d034ad70ab79e614a7f284`; its prior CI/tournament passes are historical and do not cure divergence or known model artifact defects. Competing #67/#65/#64/#59/#57 and older #69/#62/#26/#23 remain open; no merge/closure.
- Main Render service `srv-dc7rcbvlk1mc73fk1j1g`, Oregon Free, latest listed LIVE deploy `dep-dcf31mq9lscs73fjcr10`, app SHA `18e44965cb195ba75f10bd3ecc11d63205eaa8dc`. Logs show `GET /api/health` HTTP 200 through 2026-12-13 23:47:02Z. Full readiness/route smoke NOT TESTED. Ingress remains `0.0.0.0/0`.
- Forecast service `srv-dcai65p7lnhs73bkr7ng`, Singapore Free, LIVE deploy `dep-dce26ogn74is738pe56g`, SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. Last observed `/health` 200 at 05:46Z on 13 Dec, followed by orderly shutdown 06:01Z. Fresh health/auth NOT TESTED; ingress remains `0.0.0.0/0`.
- Neon read-only SQL at 23:46 UTC: Oregon PostgreSQL 16.16, project `curly-band-84276734`, branch `br-young-star-arqyrg6y`; migration v3, `development_logbook` 22 rows, `mi_exchange_bars` 0, `mi_exchange_evidence` 0. Same-project recovery branches are ready but are not independent encrypted backups. No DB writes.
- Owner dependency: prior explicit monitor confirmed GitHub Actions secret `MARKETINTEL_API_TOKEN` missing. This run did not inspect secret presence/value. Owner must configure the existing authorised Render token as repository Actions secret under exactly that name. Do not paste it into chat.
- Model artifacts remain NON-PROMOTABLE: evaluation windows overlap 2024 universe selection rather than untouched 2025–2026; FRED errors were swallowed and macro series empty; 784/2,352 scorecard rows used training prevalence as probabilities; Chronos frequency inference failed 16 attempts; NBEATS had eight one-origin rows. No corrected untouched artifact accepted.

## Acceptance matrix
| Gate | Status | Evidence / next action |
|---|---|---|
| Main CI | PASS | Run 49161853678 |
| Main deployment identity | PASS (last listed) | Recheck after any deployment |
| Main health | PASS (log evidence only) | Full independent route smoke |
| Main readiness/routes | NOT TESTED | Verify all required GET and fail-closed routes |
| Forecast health/auth | NOT TESTED | Fresh health/auth check; map callers |
| Same-region PostgreSQL/logbook | PASS | Oregon PG16.16, migration v3, 22 rows |
| Schema v4 / NSE ingestion | BLOCKED | Clean current-main change, deploy/readiness; owner secret |
| PIT adjusted total-return data | BLOCKED | Corporate-action, ISIN and publication-time verification |
| Predictive edge | NOT ACCEPTED | Corrected holdout, costs, calibration and statistical tests |
| Intelligence E2E/frontend parity | NOT TESTED | Evidence ingestion, replay and stale-input tests |
| Independent encrypted backup/restore | BLOCKED | Export, checksum, isolated restore, rollback |
| Network/auth review | BLOCKED | Map callers before any allowlist change |
| Broker execution | DISABLED BY POLICY | Keep disabled |

## Competitive engineering
Keep lightweight DVC-style content-hash manifests, MLflow-style lineage metadata, LEAN-style deterministic replay and independent lookahead perturbation tests. Evaluate bounded resumable partitions for auxiliary collection only after core chronology fixes; acceptance requires interruption/restart to reproduce identical ordered rows/hash without gaps or duplicates. No new dependency added.

## Decision
PARTIAL / RESEARCH ONLY / NO TRADE. No paid service, purchase, upgrade, broker order, IPO application or trade. Maintain $0 spend, same-region PostgreSQL, strict recovery/secret controls and 2027-01-01 deadline.
