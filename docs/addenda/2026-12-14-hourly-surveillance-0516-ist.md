# MarketIntel hourly surveillance addendum — 2026-12-14 05:16 IST

## Scope and evidence
Repository, Render service/deployment/logs and Neon state were inspected. No production writes, migrations, deployments, merges, secret values, billing changes, network changes, purchases or trades were performed.

## Current verified state
- Main GitHub CI: [run 49161853678](https://github.com/visvin02-tech/Market-Intel/actions/runs/49161853678) SUCCESS on main SHA `9ed3b3b6bff3d770b5c044ca7a0c1300ffe3a4aa`, three barriers plus aggregation.
- PR #68 remains open/non-mergeable at `6f4ab59553669b3271d034ad70ab79e614a7f284`; prior CI/tournament passes are historical and do not cure divergence or the independent artifact defects. Competing PRs #67/#65/#64/#59/#57 and old documentation PRs #69/#62 remain open; no unsafe merge/closure.
- Main Render: Oregon Free, deploy `dep-dcf31mq9lscs73fjcr10`, app SHA `18e44965cb195ba75f10bd3ecc11d63205eaa8dc`; logs show repeated `/api/health` HTTP 200 through 23:47:02Z on 13 Dec. Full readiness and route smoke NOT TESTED. Public ingress `0.0.0.0/0` remains.
- Forecast Render: Singapore Free, deploy `dep-dce26ogn74is738pe56g`, SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; last observed `/health` 200 at 05:46Z 13 Dec then orderly shutdown at 06:01Z. Fresh health/auth NOT TESTED; public ingress remains.
- Neon Oregon PostgreSQL 16.16, project `curly-band-84276734`, branch `br-young-star-arqyrg6y): migration v3, development_logbook 22 rows, exchange bars 0, evidence 0. Same-project recovery branches remain ready; independent encrypted backup/restore is still BLOCKED.
- Owner dependency: previously confirmed missing GitHub Actions secret `MARKETINTEL_API_TOKEN`. Owner must configure the already-authorised Render token as repository Actions secret with that exact name. No value was accessed or requested.
- Model artifact promotion remains rejected due to holdout overlap, silent FRED failures/empty macro, prevalence-baseline probability misuse, Chronos frequency failures and one-origin NBEATS. No corrected untouched 2025–2026 artifact accepted.

## Acceptance matrix
| Gate | Status | Next action |
|---|---|---|
| Main CI | PASS | Preserve run 49161853678 |
| Main deployment identity | PASS (last listed) | Recheck after any deploy |
| Main health | PASS (log evidence only) | Fresh independent route smoke |
| Main readiness/full route smoke | NOT TESTED | Verify all required GET and fail-closed routes |
| Forecast health/auth | NOT TESTED | Fresh route/auth check; map callers |
| Same-region PostgreSQL/logbook | PASS | Retain |
| Schema v4 and ingestion | BLOCKED | Clean PR, deploy and readiness; owner Actions secret |
| PIT-adjusted total-return data | BLOCKED | Corporate-action, ISIN and publication-time verification |
| Predictive edge | NOT ACCEPTED | Corrected untouched holdout, costs, calibration and statistical tests |
| Intelligence E2E/frontend parity | NOT TESTED | Evidence ingestion and deterministic replay tests |
| Independent encrypted backup/restore | BLOCKED | Export, checksum, isolated restore, rollback |
| Network/auth review | BLOCKED | Map callers and verify auth before changes |
| Broker execution | DISABLED BY POLICY | Keep disabled |

## Competitive engineering
No new dependency is justified. Keep lightweight DVC-style content-hash manifests, MLflow-style run lineage, LEAN-style deterministic replay and independent lookahead perturbation tests. For long-running auxiliary collection, evaluate bounded resumable partitions/checkpoints only after the core evaluation-window defect is corrected. Acceptance: interrupt/restart reproduces the same ordered rows and manifest hash without duplicates or skipped partitions. Decision: ADAPT as a small testable pattern; defer implementation until core forensic corrections.

## Decision
PARTIAL. Maintain $0 spend, same-region Oregon PostgreSQL, strict secret and recovery controls, RESEARCH ONLY / NO TRADE. Deadline 2027-01-01; no gate is waived to meet it.
