# MarketIntel MODEL-PROOF surveillance — 2026-12-22 00:47 IST

## Run outcome

- **PASS (repository inspection):** Main-branch historical and prospective-shadow workflow definitions were inspected. Both currently list only `research/model-proof-framework-2026-12-16` under push branches; neither includes `main`. This contradicts prior surveillance statements that main was already included.
- **PASS (research branch correction):** Branch `fix/model-proof-workflows-main-branch-2026-12-21` now contains `main` in both workflow push filters. Historical workflow blob SHA: `5a4f0c0e8d9f5ce63f3024635a35001edb8ad49c`. Shadow workflow update commit: `67012dc59d8abbbf64ce32714352b40afc6fcb54`. This is an unmerged research correction; no deployment occurred. GitHub returned no push workflow runs for that commit.
- **NOT VERIFIED:** The exact PR association/number for this branch was not available from the connected GitHub actions used in this run. Do not describe the branch as a verified PR or merge.
- **BLOCKED (historical data):** Workflow run [50742362682](https://github.com/visvin02-tech/Market-Intel/actions/runs/50742362682), job 156580304891, passed bounded tests and source-rights gate, but step “Collect official EOD and evaluate strict 2025-2026 holdout” was **skipped**. Artifact `marketintel-core-eod-holdout-20261214` is 816 bytes, SHA-256 `eb759060ddcf19fd6914d77c8e0962fcacf63dc8121debc78f497287753dfeb6`; it is not historical model-performance evidence.
- **PASS (shadow ledger structural check as last recorded):** main `data/shadow/latest_run.json` reports latest trading date 2026-12-18, 350 events (120 forecasts, 220 gate audits, 10 settlements), zero audit errors, zero new events appended, raw market data not persisted. This record completed 2026-12-20 20:18:54 UTC; it is stale for current source freshness.
- **BLOCKED (freshness/action feed):** Public web retrieval of `https://api.tejhq.dev/v1/status` failed as inaccessible. No newer trading date or corporate-action absence was inferred; trigger file was not changed.
- **PASS (Render deployment identity):** Forecast engine remains live on `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. Main app remains live on `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- **FAIL (production acceptance):** Run [50831169065](https://github.com/visvin02-tech/Market-Intel/actions/runs/50831169065), job 156878474483, failed at “Verify current Render deployment and fail-closed production routes”. Previous recorded comparison: actual app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, expected `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`. Health response alone does not satisfy release identity; later readiness/security assertions were skipped. No unchanged rerun or deployment.
- **NOT PROVEN:** Predictive superiority, full top-50 historical scorecard, scenario matrix, full portfolio economics and external human review. Long-horizon prospective outcomes remain NOT PROVEN. All decisions NO_TRADE.

## Data rights

TejHQ terms revision 2026-11-26: https://tejhq.dev/data-terms. Personal research/backtesting is described as permitted by TejHQ's terms; raw redistribution is prohibited; TejHQ states it has no NSE/BSE/NSE Indices licence and cannot grant exchange rights. All results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No restricted or paid dataset was accessed.

## Next action

Verify the branch/PR state and CI for the two-workflow main-filter correction. Keep it unmerged pending explicit approval. Retry source freshness/action checks on the next scheduled run. Resolve release identity only through an approved release process. Do not bypass source-rights gates or lower minimum sample thresholds.

## Evidence and limitations

- Workflow run: 50742362682; job: 156580304891; artifact digest above.
- Workflow run: 50831169065; job: 156878474483.
- Main latest-run JSON blob SHA: see repository history; ledger itself was not changed in this run.
- TejHQ API status retrieval: unavailable in this web run.
- Independent ledger audit proves event structure only, not model accuracy. No external human review was performed.
- Spend: $0. No merge, deployment, credential change, live trade, broker order or IPO application.
