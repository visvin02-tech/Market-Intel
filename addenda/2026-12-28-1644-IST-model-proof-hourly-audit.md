# MarketIntel model-proof hourly audit — 2026-12-28 16:44 IST / 11:14 UTC

## Scope and provenance
- Repository: [visvin02-tech/Market-Intel](https://github.com/visvin02-tech/Market-Intel); default branch: main.
- Workflow run: [52274729866](https://github.com/visvin02-tech/Market-Intel/actions/runs/52274729866), triggered by push at commit `090112c937a54a393b9e828b26c5b607c3c6c63f`; workflow conclusion: failure.
- The current main logbook was read at blob SHA `fd1bb9b609df9240c6b547ba0a3bdc8378937d5b`. Latest recorded logbook main commit before this append: `3f1c5c0a59e2c240746bf036ce8c3004963fdaba`.
- Research branch `research/model-proof-framework-2026-12-16` still exists. No branch merge, deployment, secrets, database, or security configuration was changed.
- Forecast service's pinned deployed code remains `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` (carried-forward deployment identity; not freshly queried from Render in this run). Main application deployment SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` is the latest deployment identity recorded in the logbook; not re-queried from Render in this run.

## Recovery workflow diagnosis
- Jobs 1–3 completed successfully at the Actions job level, but their barrier result files all reported `false`; final aggregation therefore failed. This is not a runner/dependency-install failure.
- Downloaded diagnostic artifact `marketintel-barrier-3-diagnostics-52274729866` (artifact ID `18041109244`, created 2026-12-28T10:23:13Z). Artifact SHA-256: `07329fe3b9f3e9064209b1329f35136826a969053054a7ce16084bd01615ba5d`.
- Final pytest summary: **221 passed, 1 failed**. The single failure is `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`.
- Exact cause: workflow `.github/workflows/production-live-acceptance-smoke.yml` sets expected PR app SHA to `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, while the latest deployment SHA extracted from the logbook is `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`; the test asserts that the latter must occur in the workflow expression and fails. This is a stale/mismatched smoke SHA contract, not a demonstrated forecast-model failure.
- The 221 passing tests include model-proof chronology, leakage, bootstrap/Holm, probability challenger, shadow immutability, and fail-closed rights-gate tests. Unit-test success does not establish predictive superiority or live deployment acceptance.
- No unchanged rerun was launched and no fixture was weakened. Corrective action: reconcile the smoke workflow's expected SHA against the independently verified deployment record on an isolated review branch, then rerun the focused test and full bounded suite. Do not deploy from that repair without explicit approval.

## Shadow and data freshness
- Read `data/shadow/latest_run.json` at blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: latest trading date `2026-12-18`; completion `2026-12-20T20:18:54.038604Z`; 350 ledger events (120 forecasts, 220 gate audits, 10 settlements); recorded structural audit VALID; zero new events and zero new gate audits. No new shadow run or settlement is claimed.
- The API status URL [TejHQ status](https://api.tejhq.dev/v1/status) could not be retrieved in this run (web retrieval error; direct runtime DNS lookup also failed). Current source trading date and corporate-action feed state therefore remain UNKNOWN/BLOCKED. No trigger file was changed.
- The currently published [TejHQ data terms](https://tejhq.dev/data-terms), last updated 2026-11-26, say TejHQ has no NSE/BSE exchange licence; the MIT licence applies to code, not exchange data; personal-use restrictions and no raw-data redistribution remain. All derived results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Acceptance matrix
| Gate | Status | Evidence / reason |
|---|---|---|
| Three recovery barrier job execution | PASS (job execution only) | Run 52274729866; all three jobs completed |
| Recovery validation | FAIL | 221/222 tests; stale expected app SHA mismatch |
| Shadow ledger recorded structural check | PASS (recorded only) | latest_run.json says VALID; not freshly recomputed |
| Prospective directional accuracy | NOT PROVEN | Matured eligible denominator remains 0/0; N/A, not 0% |
| TejHQ freshness / corporate actions | BLOCKED | Status endpoint unavailable; source date/action state unknown |
| New shadow trigger | NOT TRIGGERED | No newer source trading date verified |
| Historical strict holdout | BLOCKED | Existing source-rights gate remains closed |
| Opening-gap accuracy | NOT TESTED | No verified opening/previous-close pair and frozen pre-open predictions |
| Full symbol × horizon × regime × month scenario matrix | NOT TESTED | No complete accepted evaluation artifact |
| Independent historical recomputation | NOT TESTED | No rights-cleared historical scorecard |
| Full portfolio economics | NOT TESTED | No complete chronological cost/turnover/tax/risk simulation |
| 21/60-session deployed fold adequacy | FAIL / DEFECT | Existing test-size design remains underpowered |
| 126/252-session prospective maturity | NOT PROVEN | Outcomes have not matured and settled |
| External human review | NOT PERFORMED | No independent reviewer engaged |
| Predictive superiority / 100% accuracy | NOT PROVEN | No powered, untouched confirmatory evidence |

## Safety and next actions
- $0 spend. No credentials/authorization request, restricted or chargeable dataset, raw-bar persistence, merge, deployment, secret/DB/security change, or investment execution.
- Every decision remains NO_TRADE. Computational audit is not external human review.
- Next: isolate and review the SHA-contract repair; obtain a successful source status/action check before any trigger; trigger at most once for a genuinely newer source date; preserve all minimum sample/power criteria. Long-horizon acceptance must wait for actual maturity.
- Overall result: **PARTIAL / NOT ACCEPTED**.
