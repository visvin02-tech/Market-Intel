# MarketIntel hourly surveillance addendum — 2026-12-14 03:16 IST

## Scope and evidence
Read-only inspection of GitHub, Render, and Neon. Main branch observed at `9ed3b3b6bff3d770b5c044ca7a0c1300ffe3a4aa`. Render and database checks performed at approximately 2026-12-13 21:45–21:46 UTC. No secret values accessed, no DB writes, no migration, deployment, merge, allowlist change, purchase, trade, broker order, or IPO application.

## Verified state
- GitHub repository: [visvin02-tech/Market-Intel](https://github.com/visvin02-tech/Market-Intel), default branch main. Latest main commit is documentation-only, extending the logbook at 02:16 IST. Latest push CI recorded in the previous logbook entry: run [49149083794](https://github.com/visvin02-tech/Market-Intel/actions/runs/49149083794), all three barriers PASS; no inference that it validates the open PRs.
- PR #68 head `6f4ab59553669b3271d034ad70ab79e614a7f284` remains OPEN and DIVERGED from current main: 34 ahead / 23 behind; compare reports merge-base `71ccfb5e9ad0e22add0d786d131f653c43a493b3`. Historical exact-head CI runs 49109531883 (forecast), 49109531885 (three-barrier), and 49109531889 (tournament) are completed SUCCESS, but they predate current main and do not address the forensic model-evaluation defects. Do not merge.
- PR #69 is an open documentation-only surveillance PR; its base is stale. It is not a substitute for a new current-main logbook record. Other research branches/PRs remain duplicated/stale (#67, #65, #64, #62, #59, #57 and older open work); do not mass-close without checking dependency and evidence state.
- Main Render service `srv-dc7rcbvlk1mc73fk1j1g` latest listed LIVE deploy remains `dep-dcf31mq9lscs73fjcr10`, application SHA `18e44965cb195ba75f10bd3ecc11d63205eaa8dc`. Internal Render logs show repeated `GET /api/health 200` through 2026-12-13 21:46:54Z on instance `srv-dc7rcbvlk1mc73fk1j1g-74j8d`. This is internal request-log evidence only, not a fresh external readiness or expanded production smoke. Direct route inspection via the available web retrieval path failed (API endpoints inaccessible). Forecast service latest listed LIVE deploy remains `dep-dce26ogn74is738pe56g` at SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; no fresh independent forecast route/auth test was completed.
- Neon project `curly-band-84276734`, primary branch `br-young-star-arqyrg6y`, database `marketintel`, PostgreSQL 16, region Oregon. Read-only SQL confirms schema migration v3, `development_logbook` 22 rows, `mi_exchange_bars` 0, `mi_exchange_evidence` 0. Schema v4 / `mi_data_manifests` remains absent. Catalog confirms canonical logbook and exchange tables exist. No DB writes.
- Previously recorded secret-presence check found GitHub Actions secret `MARKETINTEL_API_TOKEN` missing. This run did not inspect secret presence or value. Authenticated ingestion therefore remains BLOCKED until owner adds the already-authorised Render token as repository Actions secret with exactly that name. Do not paste or share it in chat.

## Critical model forensic gates (still open)
Previous artifact review remains decisive: test origins overlapped the 2024 liquidity-universe selection and include 2023/2024 rather than a clean 2025-01-01–2026-11-11 untouched holdout; FRED exceptions were silently swallowed and macro series absent; 784/2,352 scorecard rows used training-prevalence probabilities; all 16 Chronos attempts failed frequency inference; NBEATS had eight one-origin rows only. Existing metrics are NON-PROMOTABLE. A new current-main branch must add regression tests for date/fold boundaries, explicit per-series macro failure status, correct probability-metric applicability, validated NSE-session frequency contracts, and multi-origin deep-model evaluation before bounded rerun.

## Acceptance matrix
| Gate | Status | Evidence | Next action / dependency |
|---|---|---|---|
| Main branch baseline | PASS | `9ed3b3b6bff3d770b5c044ca7a0c1300ffe3a4aa` | Continue append-only records |
| PR #68 current-main alignment | BLOCKED | 34 ahead / 23 behind; merge-base 71ccfb5 | Create a fresh replacement branch from current main; do not merge divergent PR |
| Main Render deployment identity | PASS (last listed) | `dep-dcf31mq9lscs73fjcr10`, app SHA 18e44965... | Reconcile after application-code change |
| Internal app health request logs | PASS (limited) | HTTP 200 through 21:46:54Z | External route/readiness smoke still NOT TESTED |
| Full production smoke | NOT TESTED | API route fetch inaccessible; no new workflow smoke | Restore route test path; run expanded smoke only after safe route availability |
| Same-region PostgreSQL and canonical logbook | PASS | Neon Oregon PG16; logbook 22 rows | Preserve |
| Schema v4 / manifest registry | BLOCKED | migration v3; v4 manifest table absent | Reconcile and validate PR; deploy only after CI and rollback checks |
| Production market bars/evidence | BLOCKED | bars 0; evidence 0 | Await v4, owner token configuration, authorised backfill |
| Actions token dependency | BLOCKED — OWNER | Prior presence monitor missing | Owner adds existing authorised token as Actions secret `MARKETINTEL_API_TOKEN` |
| PIT adjusted total-return data | BLOCKED | No verified adjustment manifest | Corporate-action, symbol/ISIN, publication-time and total-return validation |
| Predictive edge | BLOCKED / NOT ACCEPTED | Forensic defects listed above | Correct methodology, fresh untouched holdout, realistic costs and statistical tests |
| Intelligence E2E modules | NOT TESTED / BLOCKED | No current evidence ingestion | Route/schema/source/persistence/replay/frontend tests per module |
| Forecast auth/public exposure | BLOCKED | No fresh forecast route test; broad public ingress previously recorded | Map legitimate callers and verify auth; no allowlist changes without rollback |
| Independent encrypted backup/restore | BLOCKED | Same-project recovery branches are not independent backups | Encrypted export, checksum, isolated restore, rollback evidence |
| Broker execution | DISABLED BY POLICY | Binding user decision | Keep disabled |

## Competitive engineering note
No new competitive code change was warranted in this interval. Continue the previously documented lightweight DVC-style content-hash manifests, MLflow-style run lineage, LEAN-style deterministic replay and Freqtrade-style future-perturbation tests as design references only; no heavyweight service/dependency is added. The highest-risk gap remains validation methodology, not missing model count.

## Outcome and next action
Outcome PARTIAL. Main internal health requests and Neon persistence inventory are current; production external readiness remains unverified. Next critical action is a clean, current-main forensic-fix branch with regression tests and a bounded research artifact, while the owner resolves the Actions secret dependency. Then validate schema v4 and ingestion only after deployment/readiness checks. Maintain $0 spend, same-region Oregon PostgreSQL, RESEARCH ONLY / NO TRADE. Deadline remains 2027-01-01; do not relax acceptance gates.
