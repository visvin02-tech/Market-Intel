# 2026-12-22 16:40 IST — MODEL-PROOF surveillance addendum

## Scope and safety
Read-only surveillance of the MarketIntel model-proof programme. No workflow rerun, dataset fetch, source trigger, ledger edit, merge, deployment, database migration, credential/secret change, rights-gate change, or investment execution was performed. Spend: $0. Every decision remains NO_TRADE. All TejHQ-derived results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Repository and research branch
- Repository: https://github.com/visvin02-tech/Market-Intel
- Main SHA observed by the latest main push workflow: `6747c7239804d49db4f4e39ba73d364c28e0eadc`.
- PR #155: CLOSED/MERGED; merged head `68a65bb20c65750968db17ce7167c6ce9492a539`, merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`. The research branch continues beyond the merged PR head; do not treat later research-branch commits as deployed.
- PR #170: OPEN/DRAFT, head `67012dc59d8abbbf64ce32714352b40afc6fcb54`; compare against main shows DIVERGED, 3 commits ahead / 31 behind, merge base `3b296f47702371f8615d521cd77b2107b45da7b2`. It only changes the two workflow branch filters to add main. Do not merge stale head; reconcile on a fresh main-based branch and require exact-head CI.
- PR #171: OPEN/DRAFT, head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`. The proposed test repair is not merged.

## Workflow and CI evidence
- Current main workflow blobs: prospective shadow `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; historical tournament `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`.
- Both workflows still have push branch filters restricted to `research/model-proof-framework-2026-12-16`; main pushes to `data/shadow/trigger.txt` will not auto-run them. Workflow dispatch remains configured. Main-branch activation is BLOCKED pending a reconciled, tested change.
- Main recovery run ID `51031260937` (run #1051) completed FAILURE. Barrier 1, barrier 2 and barrier 3 all succeeded. Final consolidation job `157557275171` failed because barrier 1's full pytest run reported 221 passed / 1 failed: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`. Exact assertion: latest recorded live app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` was required to appear literally in the PR-only `EXPECTED_APP_SHA` expression containing `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` and `${{ github.sha }}`. This is a stale test assertion; it is not a failure of the three underlying barriers. PR #171 proposes the test correction, but it remains unmerged. No unchanged rerun performed.
- Evidence: https://github.com/visvin02-tech/Market-Intel/actions/runs/51031260937 ; https://github.com/visvin02-tech/Market-Intel/pull/170 ; https://github.com/visvin02-tech/Market-Intel/pull/171

## Shadow ledger and scorecard
- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: completed 2026-12-20T20:18:54.038604Z; latest trading date 2026-12-18; pinned forecast engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; 10/10 symbols loaded; 120 forecasts, 220 gate audits, 10 settlements, 350 events; zero new events and zero new gate audits; raw data persistence false; trading_authorized false.
- `data/shadow/independent_audit.json` blob SHA `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY; 350 events; zero errors and zero reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This verifies event/hash structure only; predictive accuracy is not certified and external human review remains NOT_PERFORMED.
- `data/shadow/challenger_scorecard.json` blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 48 predeclared comparisons, zero matured candidate forecasts, zero eligible outcomes, 0% maturity coverage. Directional accuracy and balanced accuracy are null/N/A, not zero; bootstrap and confidence intervals are NOT TESTED. No headline accuracy or predictive superiority claim is justified.

## Live deployment and source status
- Render forecast engine service `srv-dcai65p7lnhs73bkr7ng`, live deploy `dep-dce26ogn74is738pe56g`, commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Render research endpoint service `srv-dcidcj7lot8c73adfa8g`, live deploy `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- Render main app service `srv-dc7rcbvlk1mc73fk1j1g`, live deploy `dep-dckcbg56e07s73fj0r9g`, commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- No secrets or environment values were read.
- Direct keyless TejHQ status URL https://api.tejhq.dev/v1/status remained inaccessible in this check. Current source trading date and corporate-action feed are BLOCKED / NOT VERIFIED; do not infer that no action occurred. No trigger update or settlement was made.
- TejHQ terms at https://tejhq.dev/data-terms (revision 2026-11-26) permit private personal research/backtesting but prohibit raw data redistribution and state TejHQ has no NSE/BSE/NSE Indices licence. Exchange-level reuse rights remain independently unconfirmed.

## Acceptance matrix
- PASS: PR #155 merged; deployed forecast engine SHA pin verified; structural shadow-ledger audit.
- PASS: all three recovery barriers in run `51031260937`.
- FAIL: recovery workflow final consolidation due to the stale expected-SHA test assertion above.
- BLOCKED: main-branch automatic shadow/historical workflow triggers; current TejHQ status/action freshness; historical tournament under the unchanged closed source-rights gate.
- NOT TESTED: top-50 per-symbol/month/regime scenario matrix; strict Jan–Jun to July forward case; full paired benchmark inference and date-cluster bootstrap on matured candidate forecasts; verified sector/index/news event strata; complete chronological portfolio simulation with turnover, fees, slippage, taxes and risk-adjusted metrics.
- NOT PROVEN: predictive superiority; 126/252-session prospective outcomes.
- External human review: NOT PERFORMED.

## Next actions
1. Rebase/recreate the two-workflow main-branch trigger change from current main and run exact-head CI; do not merge or deploy automatically.
2. Keep the TejHQ rights gate unchanged; retry keyless status/action freshness on the next scheduled pass and trigger only after a newer trading date is positively verified.
3. Preserve immutable shadow forecasts; settle only when complete price and corporate-action evidence exists.
4. Keep the API 21/60-session fold-size defect open; do not weaken minimum sample criteria.
5. Continue scenario, accuracy and portfolio evidence only where data rights and timestamp requirements are satisfied. Maintain NO_TRADE and $0 constraints.
