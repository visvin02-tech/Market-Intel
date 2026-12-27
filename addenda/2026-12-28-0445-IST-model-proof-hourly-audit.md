# MarketIntel MODEL-PROOF hourly audit — 2026-12-28 04:45 IST

**Scope and operating boundary.** Read-only review of GitHub, workflow definitions, Render deployment identities and derived shadow records. Documentation-only append follows. $0 spend; `PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED`; every decision `NO_TRADE`. No credentials or environment values read, no authorization requested, no restricted/chargeable data accessed, no raw bars downloaded or persisted, no trigger changed, no merge/deploy, database/security mutation, or investment execution.

## Repository and implementation identity

- Repository: `visvin02-tech/Market-Intel`.
- Main HEAD inspected: `3b2311ad6fe03d27cb9a8752dddfc7d8d018f91f` (commit record: https://github.com/visvin02-tech/Market-Intel/commit/3b2311ad6fe03d27cb9a8752dddfc7d8d018f91f).
- PR #155 is CLOSED/MERGED; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`. Research branch `research/model-proof-framework-2026-12-16` still exists. No merge/deploy action taken in this run.
- Research-branch workflow definition blobs: `model-shadow-validation.yml` `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; `model-proof-historical-tournament.yml` `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`. Shadow workflow pins forecast source to deployed commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, tests ledger/challenger scoring, runs shadow settlement, independently audits ledger integrity, and persists derived metadata only. Historical workflow removes `artifacts/model-proof-cache` before artifact publication and publishes only derived outputs.
- PR #186/#187 open/unmerged status is carried forward from the prior 03:46 IST logbook record, not independently re-read in this run.

## Deployment and workflow evidence

- Forecast Render service `srv-dcai65p7lnhs73bkr7ng`: LIVE deploy `dep-dce26ogn74is738pe56g`, exact deployed SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main Render service `srv-dc7rcbvlk1mc73fk1j1g`: LIVE deploy `dep-dckcbg56e07s73fj0r9g`, SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. Both are Free and not suspended. Public ingress allowlist `0.0.0.0/0` was observed; no network/auth change made. No secret values inspected.
- Recovery workflow run `52173054109` on main HEAD `3b2311ad6fe03d27cb9a8752dddfc7d8d018f91f`: three barrier jobs completed SUCCESS; final aggregation FAILED. Prior run artifact `18001755387`, SHA-256 `23d937fa74e39d72213f8713ca0b1c4177ea0534fba91bbab2c71d3741213b54`. Recorded test outcome is 221 passed / 1 failed; sole failure is stale expected app SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` versus actual deployed app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. No unchanged rerun initiated.
- Historical tournament run `50740896972` completed its bounded tests successfully, but the strict collection step was SKIPPED by the existing source-rights approval gate. Artifact `17412341941`, 816 bytes, SHA-256 `43dbef0c29a3c42c8b2991f65f46d1d454c8c1f64deebf4e14186e7fb903f9dd`, is gate/environment evidence only—not a historical scorecard or accuracy result.

## Prospective shadow and accuracy accounting

- `data/shadow/latest_run.json` blob `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: completed timestamp `2026-12-20T20:18:54.038604Z`; latest source trading date `2026-12-18`; 10/10 symbols loaded; 350 events (120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT); zero new events; raw market data persisted=false; source rights `PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED`; trading authorization=false.
- Ledger blob `b0acedac7f0824c503040211e39ae280da1e946a`. The recorded independent structural audit blob `8344710f20407a649c412d50df4c778adeada987` reports `PASS_LEDGER_INTEGRITY`, 350 events, zero errors, zero input reconstruction mismatches, and ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This audit checks hashes/event relationships only; it does not certify predictive accuracy. The ledger hash is carried forward from the recorded audit, not freshly recomputed in this run.
- Challenger scorecard blob `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: zero matured candidate forecasts, zero eligible matched forecasts, directional accuracy N/A (not 0%), no date clusters, no confidence interval; 48 candidate/benchmark/horizon comparisons are NOT TESTED. Candidate probabilities/abstentions are not outcome accuracy. Previously recorded AXISBANK 252-session diagnostic 1/10 = 10% is PRELIMINARY / LOW POWER and not confirmatory or pooled.
- TejHQ status endpoint https://api.tejhq.dev/v1/status was attempted and was inaccessible through the current retrieval route. Current trading date and action feed remain BLOCKED/UNKNOWN; no inference about absence of corporate actions and no trigger update. Trigger remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`. Retry next hourly run; dispatch only after a newer trading date is directly verified.
- Opening scan: NOT TESTED; this run occurred at 04:45 IST, before the NSE/BSE opening. No opening prices or gap directions inferred.

## Acceptance matrix

| Gate | Status | Evidence / limitation |
|---|---|---|
| PR #155 integration and research branch identity | PASS | PR merged; research branch and exact workflow definitions inspected |
| Forecast engine deployment pin | PASS | Render LIVE at exact deployed SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` |
| Main app deployment identity | PASS | Render LIVE at `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` |
| Recovery suite final acceptance | FAIL | 221 passed / 1 failed; stale SHA fixture |
| Historical tournament bounded tests | PASS | Run `50740896972` |
| Historical source collection / strict holdout | BLOCKED | Rights gate skipped collection; 816-byte artifact is gate evidence only |
| Prospective ledger structural integrity | PASS (recorded) | 350 events, zero structural errors; not freshly recomputed this run |
| Prospective candidate accuracy | NOT PROVEN | 0/0 matured candidate forecasts; directional accuracy N/A |
| TejHQ current source date and corporate actions | BLOCKED | Status endpoint inaccessible; source freshness/actions unknown |
| New shadow run | BLOCKED / NOT TRIGGERED | No newer trading date verified; trigger unchanged |
| Opening-gap accuracy | NOT TESTED | Pre-open run; no opening observation |
| Full monthly/symbol/horizon/regime scenario matrix | NOT TESTED | No licensed, timestamp-verified dataset evidence for this run |
| Sector/index scenario tests | NOT TESTED | Verified sector labels and official index inputs not established |
| Full portfolio economics | NOT TESTED | No complete chronological portfolio simulation; per-forecast costs are not a substitute |
| 126/252-session prospective maturity | NOT PROVEN | Outcomes not matured/verified |
| 21/60-session deployed API fold adequacy | FAIL / DEFECT RECORDED | Existing `test_size=80` yields fewer than five test origins; do not relax minimum criteria |
| Independent historical metric recomputation | NOT TESTED | No current rights-cleared historical scorecard artifact |
| External human review | NOT PERFORMED | Computational ledger audit is not human review |
| 100% accuracy / predictive superiority | NOT PROVEN | No powered, untouched, independently recomputed evidence |

## Next actions and residual risk

1. Correct the stale smoke SHA fixture only on the reviewed isolated PR branch; require exact-head tests before considering merge. No deployment without explicit approval.
2. Retry TejHQ status/action-feed availability next hourly run. Trigger at most once only if a newer source trading date is verified; otherwise preserve BLOCKED/UNKNOWN.
3. Keep the historical holdout blocked unless the existing source-rights gate permits it without changing authorization or accessing chargeable data. Do not treat gate evidence as model evidence.
4. Preserve the 21/60-session fold-size defect as an engineering issue; propose a separate research patch and do not deploy.
5. Continue pre-open freeze verification and post-open gap scoring only when verified open/previous-close data and matching pre-open forecasts exist.
6. Complete scenario coverage, baseline-paired metrics, confidence intervals, Holm correction, calibration and portfolio economics only when the required data and timestamps are legitimately available.

Residual risks: stale shadow date/ledger; unavailable action feed; closed historical rights gate; no matured candidate denominator; untested scenario strata; 21/60 deployed fold defect; public ingress exposure; no external human review. Overall completion is PARTIAL, not 100%.

**Safety invariant:** $0 spend; no authorization request; no restricted/chargeable source; no raw-bar persistence; no merge/deploy; no secrets/DB/security mutation; no live trade, broker order or IPO application. `PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED`; `NO_TRADE`.
