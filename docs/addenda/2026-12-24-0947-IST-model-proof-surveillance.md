# MarketIntel MODEL-PROOF surveillance — 2026-12-24 09:47 IST

## Repository and workflow state

- Repository: https://github.com/visvin02-tech/Market-Intel
- PR #155 remains CLOSED/MERGED at merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`; no merge performed in this run.
- PR #180 remains OPEN/DRAFT/UNMERGED, exact head `f896017cd07908c72d65212ac94428538fd7e341`, base main `b474c81c533ee3ff9cbb84ad2e57ff66f454f35b`. Exact-head runs: recovery barriers #51450468428 SUCCESS; live production acceptance #51450468491 SUCCESS; IPO route smoke #51450468489 SUCCESS; isolated forecast service smoke #51450468333 CANCELLED. These are engineering/read-only acceptance checks, not predictive evidence.
- PR #170 remains OPEN/DRAFT/UNMERGED at `67012dc59d8abbbf64ce32714352b40afc6fcb54`; it adds main to the two model-proof workflow push filters but the change is not on main. PR #171 remains OPEN/DRAFT/UNMERGED at `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`; it adjusts the stale-SHA test contract. PR #181 remains OPEN/DRAFT/UNMERGED at `d93fb047307b856ef7980de8ba7f33fd2c090d04`; no exact-head workflow run was returned. No PR was merged or dispatched.
- Main workflow file blob SHAs: shadow `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; historical tournament `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`. Both push filters list only `research/model-proof-framework-2026-12-16` plus workflow_dispatch. Main automatic activation remains BLOCKED pending review of PR #170.
- Existing core EOD holdout workflow run #50742362682 (head merge commit #155) had compile/targeted tests pass and rights check complete, but the external collection/evaluation step was SKIPPED. Artifact #17412158476 is 816 bytes, SHA-256 `eb759060ddcf19fd6914d77c8e0962fcacf63dc8121debc78f497287753dfeb6`; this is rights-gate evidence, not holdout forecasts or a predictive scorecard.

## Deployment identity

- Render main application: LIVE deploy `dep-dckcbg56e07s73fj0r9g`, commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Render forecast engine: LIVE deploy `dep-dce26ogn74is738pe56g`, exact pinned commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Read-only deploy lists were refreshed. No secrets or environment values read; no deploy triggered.

## Shadow ledger and accuracy

- Research branch `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; completion `2026-12-20T20:18:54.038604Z`; latest trading date `2026-12-18`; 10/10 symbols; zero fetch errors in that recorded run; zero new events and zero gate audits appended.
- Ledger metadata: 350 events (120 forecasts, 220 gate audits, 10 settlements); forecast engine pin `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; model code hash `e3cc61fac8c25cf5aefafe627fac4264a184f936838271a4c87a6ebda64816d4`; raw market data persisted=false; trading_authorized=false.
- Independent audit blob SHA `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY, 350 events, zero errors; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is a structural hash/relationship audit, not a predictive-accuracy certification or external human review.
- Challenger scorecard blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: status NOT_PROVEN_NO_MATURED_CANDIDATE_FORECASTS; zero matured candidate forecasts and zero eligible forecast origins; 48 comparisons; directional accuracy and confidence intervals null/NOT TESTED. Do not report 0% accuracy: denominator is zero.
- Trigger remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`.

## Public data and opening check

- Fresh TejHQ status URL request to https://api.tejhq.dev/v1/status remains inaccessible through the available public lookup; no live `trading_date` or action-feed completeness verified. No trigger update, settlement, or inference of no corporate action.
- Current TejHQ terms (last updated 2026-11-26): https://tejhq.dev/data-terms. TejHQ says it has no NSE/BSE/NSE Indices licence; raw data redistribution is prohibited; private personal research is distinct from commercial/multi-user use. Exchange-level rights remain independently unconfirmed. All outputs PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- Current API documentation: https://tejhq.dev/docs. Keyless OHLCV/snapshot/actions/status are end-of-day endpoints; adjusted prices require a free key. No key was requested or used. The public Hugging Face dataset card https://huggingface.co/datasets/tejhq/indian-markets says parquet trees trail by more than a month (to end of month before last); it is not a current intraday/opening feed. No raw dataset downloaded.
- Opening-gap check: NOT TESTED/BLOCKED. No verified current open/previous close pair or matching frozen pre-open forecast evidence. No 2% gap claims, no index opening magnitudes, and no opening-gap accuracy percentage.

## Acceptance and next action

- PASS: PR #180 recovery barriers/final aggregator, live main-app read-only acceptance, IPO route smoke, Render deploy identity, prior shadow ledger structural audit.
- CANCELLED/NOT TESTED: isolated forecast-service smoke.
- BLOCKED: main workflow push activation (PR #170 not merged); fresh TejHQ source date/action completeness; historical collection behind existing rights gate.
- NOT TESTED: frozen top-50 historical tournament, monthly expanding scenario matrix (including Jan–Jun→July), regime/event strata, untouched confirmatory holdout, fresh independent metric recomputation, date-cluster bootstrap/Holm, complete cost-aware portfolio simulation, opening-gap validation.
- NOT PROVEN: predictive superiority and prospective 126/252-session outcomes. External human review NOT PERFORMED. Existing deployed API 21/60-session `test_size=80` fold-size defect remains; do not relax minimum sample criteria or deploy a fix without approval.
- Next action: preserve current gates; retry status/action feed on the next scheduled pass; only trigger one run if a newer source trading date is verifiably returned; review exact-head PR checks and workflow activation through normal approval; do not use restricted or paid data. Maintain $0 spend and NO_TRADE.
