# MarketIntel MODEL-PROOF surveillance — 2026-12-24 06:49 IST

## Verified engineering milestone

- PR #180 exact head: `f896017cd07908c72d65212ac94428538fd7e341`, open, draft, unmerged.
- Three-barrier recovery run #1102 / workflow run `51450468428` completed successfully. All three barrier jobs and final aggregator have successful conclusions. Jobs: `158990341495`, `158990907558`, `158991349075`, `158991895284`.
- Live production acceptance run #563 / workflow run `51450468491` succeeded; job `158996665440`.
- IPO route smoke run #561 / workflow run `51450468489` succeeded.
- Isolated forecast-service smoke run #567 / workflow run `51450468333` was cancelled; it is not a pass.
- This validates the PR-head recovery correction and read-only production acceptance only. It does not merge PR #180 or deploy it.

## Main-branch workflow activation

- Main shadow workflow blob SHA: `c6b884c724d925b1f1fd7d61c485e54c66908e1c`.
- Main historical tournament workflow blob SHA: `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`.
- Both push filters still name only `research/model-proof-framework-2026-12-16`; `main` is absent.
- PR #170 remains open/draft/unmerged at head `67012dc59d8abbbf64ce32714352b40afc6fcb54`. No merge or workflow activation was performed.

## Render deployment identities

- Main application: LIVE deploy `dep-dckcbg56e07s73fj0r9g`, SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Forecast engine: LIVE deploy `dep-dce26ogn74is738pe56g`, exact required SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Research endpoint: LIVE deploy `dep-dcidhitbedkc73ego4q0`, SHA `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- No secrets or environment values read.

## Shadow evidence

- Main `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; latest trading date `2026-12-18`; completion `2026-12-20T20:18:54Z`.
- Recorded events: 350 total (120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT); no new events and no new gate audits in the recorded run.
- Main challenger scorecard blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: zero matured candidate forecasts, zero eligible origins, family size 48; directional accuracy and confidence intervals null / NOT TESTED. This is not 0% accuracy.
- Independent ledger audit blob SHA `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY, 350 events, zero hash errors, zero input reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This audit does not certify predictive accuracy or constitute external human review.
- Trigger remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`.

## Data freshness and rights

- Public TejHQ status URL `https://api.tejhq.dev/v1/status` was attempted via web lookup and returned inaccessible. Latest source trading date and action-feed completeness therefore remain unverified. No trigger update, settlement or inference of no corporate action.
- TejHQ terms revision 2026-11-26: `https://tejhq.dev/data-terms`. TejHQ states it has no NSE/BSE/NSE Indices licence; data is personal-use only under the applicable terms and raw redistribution is prohibited. Exchange-level rights remain independently unconfirmed.
- Public docs: `https://tejhq.dev/docs`. Keyless OHLCV/snapshot/actions/status; adjusted prices require a free API key. No key was requested or used; no paid endpoint accessed.
- Source publication states that nightly data is generally ready by next morning IST; this is not a substitute for checking the live status response.

## Acceptance disposition

- PASS: PR #180 exact-head three-barrier recovery and final aggregator; live read-only production acceptance; IPO route smoke; current Render deployment identities; prior shadow ledger structural audit.
- NOT TESTED: isolated forecast-service smoke (cancelled); historical top-50 tournament; Jan–Jun to July strict forward test; monthly scenario matrix; regime/event strata; date-cluster bootstrap/Holm; full chronological portfolio economics; opening-gap forecast accuracy.
- BLOCKED: main-branch push activation of shadow and historical workflows; current TejHQ trading-date and corporate-action freshness.
- NOT PROVEN: predictive superiority; prospective 126/252-session outcomes. The deployed API's 21/60-session test-size defect remains.
- External human review: NOT PERFORMED.
- All outputs remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0 spend; no additional NSE authorization; no live execution; every decision NO_TRADE.
