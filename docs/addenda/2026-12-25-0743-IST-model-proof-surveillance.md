# MarketIntel MODEL-PROOF surveillance — 2026-12-25 07:43 IST

**Scope:** Read-only programme inspection and append-only documentation. No data download, merge, deployment, credential/authorization request, rights change, spend or investment execution. All decisions remain NO_TRADE. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Current public-source and rights review

- TejHQ API reference was freshly checked. It states keyless access is limited to raw OHLCV, snapshot and corporate-action endpoints; adjusted prices require a free API key; Retail/Quant endpoints and latest-close bulk downloads are paid and excluded. The Hugging Face parquet history is described as trailing the latest month. Source: https://tejhq.dev/docs (checked 2026-12-25).
- TejHQ data terms revision remains 2026-11-26. Personal private research/backtesting is permitted under TejHQ's terms; raw data redistribution is prohibited; TejHQ states it has no NSE/BSE/NSE Indices licence and cannot grant exchange rights. Exchange-level reuse rights remain unconfirmed. Source: https://tejhq.dev/data-terms.
- Direct https://api.tejhq.dev/v1/status retrieval was attempted again through the available public lookup and returned an access error. Current source trading_date and action-feed completeness are NOT VERIFIED. No trigger update, settlement, or inference of no corporate action was made.
- NSE's official 2026 equity holiday calendar lists 25-Dec-2026 (Friday) as Christmas. No opening-gap observation is applicable today. Official source: https://www.nseindia.in/resources/exchange-communication-holidays (checked 2026-12-25).

## GitHub repository / PR state

Repository: https://github.com/visvin02-tech/Market-Intel (default branch main).

- PR #155: CLOSED / MERGED. Exact head `68a65bb20c65750968db17ce7167c6ce9492a539`; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`.
- PR #170: OPEN / DRAFT, head `67012dc59d8abbbf64ce32714352b40afc6fcb54`. Its diff adds `main` to the push-branch filters for the shadow and historical workflows. It remains unmerged; no workflow activation on main.
- PR #180: OPEN / DRAFT, head `f896017cd07908c72d65212ac94428538fd7e341`. Its diff changes the PR smoke's expected live application SHA from stale `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` to currently deployed `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. This fixes the current PR acceptance check but is a fixed-SHA assertion and must be reviewed for future deploy ancestry semantics; no merge.
- PR #183: OPEN / DRAFT, head `e287b733e28b26ab628c1a1406740f3c1bb23bf1`. Its checks expose stale-main behavior: production smoke waits for `8cb3cd...` while the live app reports `934af443...`; the main recovery aggregator reads three false outputs despite barrier jobs reporting success. This run's logs do not establish the underlying three barrier step results because the aggregator consumes job outputs. Run IDs: recovery `51700324488`, production acceptance `51700324463`; failing job IDs `159821003614` and `159819898850`.
- PR #180's own latest relevant checks are green: recovery run `51450468428` and production acceptance run `51450468491`. The production smoke on PR #183 remains red because it is based on a main snapshot that does not contain the PR #180 correction. Do not repeat unchanged failed runs.
- Main workflow files were freshly fetched. `.github/workflows/model-shadow-validation.yml` blob SHA `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; `.github/workflows/model-proof-historical-tournament.yml` blob SHA `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`. Both still push-trigger only on `research/model-proof-framework-2026-12-16`; neither has an hourly schedule. PR #170 is the pending minimal activation correction.
- Latest_run blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; latest recorded trading date 2026-12-18; completion timestamp 2026-12-20T20:18:54Z; 350 events (120 forecasts, 220 gate audits, 10 settlements); 0 new events; 0 gate audits appended; 10/10 symbols loaded; no raw market data persisted. Exact forecast engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Independent shadow audit blob SHA `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY, 350 events, zero event hash errors, zero input reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. It explicitly does not certify predictive accuracy and is not external human review.
- Challenger scorecard blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 48 predeclared combinations, zero matured candidate forecasts, zero eligible origins/date clusters; directional accuracy, balanced accuracy, MCC, Brier, calibration and confidence intervals remain null / NOT TESTED. Maturity coverage 0%. Do not substitute candidate probabilities for matured observations.
- Trigger file remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`. No trigger write or workflow dispatch.

## Render live deployment inspection

Read-only Render deploy listings confirm:
- Main application service `srv-dc7rcbvlk1mc73fk1j1g`: LIVE deploy `dep-dckcbg56e07s73fj0r9g`, exact commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: LIVE deploy `dep-dce26ogn74is738pe56g`, exact pinned commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`: LIVE deploy `dep-dcidhitbedkc73ego4q0`, exact commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- No secrets or environment values were read; no deploy was triggered.

## Acceptance disposition

| Gate | Status | Evidence / blocker |
|---|---|---|
| PR #155 framework integration | PASS | Merged commit above |
| Shadow ledger structural integrity | PASS | Independent audit blob and ledger SHA above |
| Current Render deploy identity | PASS | Three live deploy records above |
| Main workflow activation | BLOCKED | PR #170 open/draft; current filters research-branch only |
| Production smoke on PR #180 head | PASS | Run 51450468491 |
| Recovery on PR #180 head | PASS | Run 51450468428 |
| Main/PR #183 recovery aggregator | FAIL / unresolved | Run 51700324488 final aggregator receives false/false/false; barrier job conclusions alone do not prove step outputs |
| Production smoke on PR #183 head | FAIL | Run 51700324463; expected old SHA vs actual current live SHA |
| Historical top-50 adjusted-return tournament | NOT TESTED / BLOCKED | Rights gate remains closed; no adjusted data credentials or exchange authorization |
| Jan–Jun -> July and monthly scenario matrix | NOT TESTED | No historical tournament output / frozen top-50 confirmatory pack |
| Opening-gap directional accuracy | NOT APPLICABLE TODAY | Official NSE calendar confirms Christmas closure |
| Prospective challenger directional accuracy | NOT TESTED | 0 matured eligible candidate forecasts / 48 combinations |
| 126/252-session prospective maturity | BLOCKED / NOT PROVEN | Outcomes not matured |
| External human review | NOT PERFORMED | Computational audit only |

## Next actions and residual risks

1. Review PR #170 and PR #180 under normal approval; do not merge without explicit approval. Ensure any production smoke check validates the intended deployed commit/ancestry without weakening runtime verification or pinning an obsolete SHA.
2. Diagnose recovery output wiring from exact barrier **step outputs** and job output declarations; do not infer barrier success from job-level conclusion alone. Make a narrow patch and bounded test only after exact cause is established.
3. Keep historical tournament blocked unless the existing rights gate permits a lawful source path; do not flip flags, request credentials or substitute raw OHLCV for adjusted total returns.
4. Preserve minimum sample criteria, frozen holdout and all abstentions. No historical scenario, bootstrap/Holm inference or portfolio economics is accepted without a reproducible tournament artifact.
5. Retry source status/action checks on the next scheduled run; do not infer data freshness or absence of corporate actions from the failed status request.

All evidence remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No spend, authorization request, paid/restricted data, raw bars, merge, deployment, or live execution. Every decision remains NO_TRADE.
