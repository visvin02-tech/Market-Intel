# MarketIntel MODEL-PROOF surveillance — 2026-12-24 19:41 IST

## Verified engineering milestone

- PR #180 exact head: `f896017cd07908c72d65212ac94428538fd7e341`, branch `fix/production-smoke-current-main-sha-2026-12-24`, base main `b474c81c533ee3ff9cbb84ad2e57ff66f454f35b`. It remains OPEN / DRAFT / UNMERGED. Its one-line change updates the pull_request expected deployed-main SHA from stale `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` to `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`; main push behavior remains `${{ github.sha }}`.
- Exact-head workflow runs for PR #180: production live read-only acceptance run `51450468491` (run #563) PASS; three-barrier recovery run `51450468428` (run #1102) PASS, with all three barriers and final consolidation jobs PASS; IPO pre-listing route smoke `51450468489` PASS. Isolated forecast-service smoke `51450468333` (run #567) was CANCELLED and is not counted as a pass.
- Production acceptance job `158996665440` passed. Its log confirms expected/live main release SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, HTTP 200 across all checked routes, historical insufficient-data fail-closed response, and unauthenticated write/admin guards returning 401. The output explicitly retained `readiness_overall=NOT_PRODUCTION_READY_ALLOWED` and `trade_permission=NO_TRADE`; this is a read-only smoke pass, not full production readiness.
- Recovery run `51450468428` final consolidation job `158991895284` logged Barrier 1=true, Barrier 2=true, Barrier 3=true. This supersedes the prior failed recovery run only for this exact PR head; earlier failed runs remain historical evidence.

## Current deployed identities — freshly checked through Render deploy lists

- Main app service `srv-dc7rcbvlk1mc73fk1j1g`: LIVE deploy `dep-dckcbg56e07s73fj0r9g`, commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: LIVE deploy `dep-dce26ogn74is738pe56g`, exact pinned commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`: LIVE deploy `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- No secrets or environment values were read; no deployment or configuration change was made.

## PR/workflow state

- PR #155 remains merged historically.
- PR #180 remains draft/unmerged despite the exact-head production/recovery smoke successes above. Do not treat the draft change as integrated into main.
- PR #170 remains draft/unmerged; main branch push filters for both `.github/workflows/model-shadow-validation.yml` and `.github/workflows/model-proof-historical-tournament.yml` still include only `research/model-proof-framework-2026-12-16`. Main-branch trigger activation remains BLOCKED.
- PR #181 is a separate draft documentation PR. No PR was merged in this run.
- Main workflow blob SHAs: shadow `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; historical `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`.

## Prospective shadow and scorecard

- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: latest trading date `2026-12-18`; last recorded completion `2026-12-20T20:18:54Z`; 350 events = 120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT; no events appended in that run; no raw market data persisted; engine commit pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Independent ledger audit blob SHA `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY, 350 events, zero hash/reconstruction errors, ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is structural integrity only, not predictive accuracy or external human review.
- Challenger scorecard blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: zero matured candidate forecasts, zero eligible origins, 48 declared comparisons; directional accuracy and confidence intervals null/NOT TESTED, maturity coverage 0%. No unsupported percentage is reported.
- TejHQ status URL `https://api.tejhq.dev/v1/status` was retried via public web open and remained inaccessible. Source trading_date and action-feed completeness are unverified; no trigger, settlement, or inference of no corporate action was made.

## Historical tournament and rights

- Historical run `50740896972` completed its code/tests and artifact upload, but the source-rights approval step skipped external collection because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`. No adjusted EOD tournament/holdout result was produced. This gate remains unchanged.
- TejHQ terms URL `https://tejhq.dev/data-terms`, revision 2026-11-26, reconfirmed: TejHQ states it has no NSE/BSE/NSE Indices licence; MIT applies to code, not market data; personal use is distinct from business/product use; raw data may not be redistributed. Exchange-level reuse rights remain independently unconfirmed. Source page: https://tejhq.dev/data-terms .
- No paid endpoint, additional authorization, Aswin dataset, Yahoo scraping, raw market bar persistence, or restricted/chargeable data used.

## Acceptance disposition

- PASS: PR #180 exact-head read-only production route acceptance; PR #180 exact-head three-barrier recovery and final consolidation; Render deploy identity checks; prior independent shadow ledger structural audit.
- BLOCKED: PR #180 remains unmerged; PR #170 main workflow activation remains unmerged; TejHQ status/action freshness unavailable; historical external collection blocked by unchanged rights gate.
- NOT TESTED: frozen top-50 historical tournament; monthly expanding-window scenario matrix and strict Jan–Jun→July forward test; per-symbol/regime/month metrics; untouched confirmatory holdout; independent historical scorecard recomputation; date-cluster bootstrap/Holm; opening-gap forecast scoring; full portfolio economics.
- NOT PROVEN: predictive superiority; prospective 126/252-session maturity; full production readiness. External human review NOT PERFORMED.
- Existing deployed API 21/60-session test-size defect remains; no minimum sample criteria relaxed.
- Residual status: PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; $0 spend; every decision NO_TRADE. No merge, deployment, trigger update, credential/authorization request, secret read, or live execution.
- Next actions: retain PR #180 exact-head CI evidence for normal review; reconcile PR #170 with current main before any integration; obtain verifiable source status/action data before a new-date trigger; do not claim historical accuracy without eligible licensed/rights-compliant outcomes.

Evidence:
- PR #180: https://github.com/visvin02-tech/Market-Intel/pull/180
- Production acceptance run: https://github.com/visvin02-tech/Market-Intel/actions/runs/51450468491
- Recovery run: https://github.com/visvin02-tech/Market-Intel/actions/runs/51450468428
- Forecast service smoke (cancelled): https://github.com/visvin02-tech/Market-Intel/actions/runs/51450468333
- Historical rights-gated run: https://github.com/visvin02-tech/Market-Intel/actions/runs/50740896972
