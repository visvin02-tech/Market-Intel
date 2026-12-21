# MarketIntel MODEL-PROOF surveillance — 2026-12-22 03:46 IST

## Repository and workflow state
- Repository: visvin02-tech/Market-Intel; inspected main and PR #170 exact head.
- PR #155 remains merged; merge commit recorded in the programme history: 731d98fdc8abfc8931c1b5adb33c666826143126.
- PR #170 is OPEN / DRAFT, base main, head branch `fix/model-proof-workflows-main-branch-2026-12-21`, exact head `67012dc59d8abbbf64ce32714352b40afc6fcb54`; two workflow files changed. No merge or deployment.
- Direct fetch of both workflow files on main confirms their push filters still list only `research/model-proof-framework-2026-12-16`. Fetch of both files at PR #170 head confirms `main` is included. Therefore the correction is present only on the unmerged PR branch.
- `fetch_commit_workflow_runs` for the exact PR head returned unrelated IPO smoke, recovery, forecast smoke and production acceptance runs; no PR-specific workflow verification run was returned. Production acceptance run 50878844639 concluded failure; no unchanged rerun.
- Main latest inspected commit: `97f2844dfbd13e6f5fa1bb2e4a56dfc92a1d6e7a` (documentation commit).

## Live Render deployment state
- Forecast engine deploy `dep-dce26ogn74is738pe56g` is LIVE at exact pinned commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main app deploy `dep-dckcbg56e07s73fj0r9g` is LIVE at `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- No deploy, secret read, environment read, configuration change or spending.

## Prospective shadow evidence
- Main `data/shadow/latest_run.json` blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`.
- Latest recorded source date: 2026-12-18; completed_at_utc 2026-12-20T20:18:54Z.
- 350 ledger events: 120 forecasts, 220 gate audits, 10 settlements; 0 new events in recorded run.
- Independent audit JSON reports PASS_LEDGER_INTEGRITY, 0 errors, 0 reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is structural integrity only, not accuracy certification or external human review.
- Challenger scorecard blob SHA: `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`; 0 matured candidate settlements, 48 predeclared comparisons, all NOT TESTED; directional accuracy N/A, not 0%.
- Trigger file remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`. No trigger update.

## Public-source and rights check
- Fresh web search surfaced TejHQ data terms, last updated 2026-11-26: https://tejhq.dev/data-terms . Terms permit private personal research/backtesting, prohibit raw-data publication/redistribution, and state TejHQ holds no exchange licence; exchange-level reuse rights remain unconfirmed.
- TejHQ status URL https://api.tejhq.dev/v1/status was explicitly opened in this run and returned an internal access error. No source trading_date or corporate-action feed verified; no inference of no action.
- Hugging Face dataset card reiterates that MIT covers pipeline code, not exchange-derived data: https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md .
- No dataset files or raw market bars were fetched or persisted. No restricted or paid data used.

## Acceptance
- PASS: current recorded shadow-ledger structural audit; Render deploy pin check.
- BLOCKED: source freshness/action feed; PR #170 main-branch activation until approved merge; full historical collection under the existing source-rights gate.
- NOT TESTED: full frozen top-50 monthly scenario matrix; complete per-symbol/horizon/regime metrics; date-cluster bootstrap and Holm confirmatory family; full chronological portfolio economics; independently recomputed historical scorecard.
- NOT PROVEN: predictive superiority, challenger accuracy, immature 126/252-session prospective outcomes.
- NOT PERFORMED: external human review.
- Engine defect remains: deployed API max horizon 60 sessions and hard-coded test_size=80 yields fewer than five test origins for 21/60-session validation; minimum sample criteria were not weakened.
- All outputs PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0 spend. Every decision NO_TRADE. No merge, deployment, data-rights bypass or investment execution.
