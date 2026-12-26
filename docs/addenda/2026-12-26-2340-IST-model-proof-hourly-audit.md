# MarketIntel MODEL-PROOF hourly audit — 2026-12-26 23:40 IST

## Scope and safety
Personal research / paper shadow only. $0 spend. No authorization or credentials requested, no restricted/chargeable source accessed, no raw bars retained, no merge/deployment/DB mutation/secret changes or investment execution. Every decision remains NO_TRADE. All TejHQ-derived material remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Repository and PR state
- Repository: https://github.com/visvin02-tech/Market-Intel
- Main HEAD observed before this documentation append: `7659d139bdf19ecebb29e9211c50d46dee6cf6ea`.
- PR #155 is **CLOSED / MERGED**, merged 2026-12-21 06:22:17Z, merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`; PR head `68a65bb20c65750968db17ce7167c6ce9492a539`. This is a factual state change from earlier logbook entries that described it as open. No merge was performed in this run.

## Current CI diagnosis
- Latest recovery run inspected: https://github.com/visvin02-tech/Market-Intel/actions/runs/51981401554, head SHA `7659d139bdf19ecebb29e9211c50d46dee6cf6ea`.
- Barrier jobs 1 and 2 each reproduced the same failure: 221 passed, 1 failed. Exact failure: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`; it expected deployed SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` to appear in a pull-request expression containing `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`.
- Barrier 3: compile=0, import=0, tests=1, API=0. Final aggregator correctly failed because all three barriers exported false. Diagnostic artifact ID `17925028205`, ZIP SHA-256 `edb209ee9cf6b7fc85aa259b25510b10ba2e12980edd8edaa4a6a820f13e7c6b`.
- PR #171 remains OPEN with proposed stale-SHA correction (head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`). PR #180 remains OPEN with smoke alignment proposal (head `f896017cd07908c72d65212ac94428538fd7e341`). Neither merged or deployed. No unchanged rerun was started.
- Separate post-test health monitor run 51985790878 succeeded, but this does not override the failed three-barrier result or prove predictive acceptance.

## Render deployment identity
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: LIVE deploy `dep-dce26ogn74is738pe56g`, exact pinned SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main service `srv-dc7rcbvlk1mc73fk1j1g`: latest listed LIVE deploy `dep-dckcbg56e07s73fj0r9g`, app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. No deploy was triggered.

## Shadow and source state
- `data/shadow/latest_run.json`: latest recorded source trading date 2026-12-18; 350 events = 120 forecasts + 220 gate audits + 10 settlements; structural status VALID, zero recorded errors; 0 new events in that recorded run. Prospective challenger scorecard remains 0 eligible / 48 comparisons; directional accuracy is NOT CALCULABLE, not 0%.
- latest_run Git blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; ledger Git blob SHA: `b0acedac7f0824c503040211e39ae280da1e946a`. SHA-256 of these full text files was NOT independently computed in this run; this is a documentation limitation, not a claimed pass.
- TejHQ keyless status URL https://api.tejhq.dev/v1/status was attempted via web retrieval and returned Internal Error. No newer trading date, no corporate-action absence, no settlement and no trigger update inferred. Existing trigger remains unchanged. TejHQ terms last updated 2026-11-26; exchange reuse rights remain unconfirmed.
- Saturday 2026-12-26: opening-gap scoring NOT TESTED because no regular NSE/BSE session; no opening prices inferred.

## Workflow wiring and acceptance
- Main contains `.github/workflows/model-shadow-validation.yml` and `.github/workflows/model-proof-historical-tournament.yml`; both push triggers are restricted to `research/model-proof-framework-2026-12-16`, with workflow_dispatch available. Main pushes do not automatically run these workflows under the current filters.
- Historical tournament and monthly scenario matrix: NOT TESTED this run. Independent predictive recomputation was not executed in this run.
- Engine defect remains: deployed API max horizon 60 sessions; hard-coded test_size=80 leaves insufficient 21/60-session fold test origins. Do not relax minimum sample criteria.
- Long-horizon prospective maturity: BLOCKED / NOT PROVEN. Predictive superiority: NOT PROVEN. External human review: NOT PERFORMED. Sector/index, event-labeled scenario and opening-gap tests: NOT TESTED where licensed/timestamped data and pre-open forecasts are absent.

## Next action and residual risk
1. Correct the stale release-SHA test on a research branch using the actual deployment identity / event-aware expected SHA, without weakening barriers; run exact-head tests before any merge.
2. Resolve workflow trigger coverage on main only through an explicitly approved research change; no dispatch or branch-filter change was made.
3. Retry keyless TejHQ status and action-feed availability next run; trigger only once for a genuinely newer trading date.
4. Preserve 0/48 prospective eligible scorecard status until matured settlement; do not claim accuracy.
5. Complete historical tournament only within current rights boundary, then independently recompute scorecard and hashes. Keep unsupported scenario cells NOT TESTED.
6. Keep all production changes and live execution disabled.
