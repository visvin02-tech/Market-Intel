# MarketIntel MODEL-PROOF surveillance — 2026-12-25 02:49 IST

## Verified repository and workflow state
- Main at inspection: `e58fbde09d433293e34b2d71fe0ffead24c68d77`.
- PR #170 remains open/draft, head `67012dc59d8abbbf64ce32714352b40afc6fcb54`; PR #171 remains open/draft, head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`.
- Shadow workflow blob: `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; historical workflow blob: `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`. Both still limit push triggers to the research branch and have no schedule. Main activation remains BLOCKED pending approved PR review.
- Latest visible Actions run: source refresh `51667115125`, SUCCESS, not a model-proof run.

## Shadow and scorecard evidence
- latest_run.json blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; source date 2026-12-18; completed 2026-12-20 20:18:54 UTC; 350 events, 120 forecasts, 220 gate audits, 10 settlements; 0 new events and 0 new gate audits in recorded run; 10/10 symbols loaded; ledger status recorded VALID.
- challenger_scorecard.json blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`; 48 predeclared combinations, 0 matured eligible candidate forecasts. Directional accuracy and confidence intervals are unavailable; no accuracy claim is justified.
- The earlier AXISBANK 252-session diagnostic (10 observations) remains preliminary/LOW_POWER only and is not a confirmatory result.

## Render deployment identity
- Forecast engine LIVE: deploy `dep-dce26ogn74is738pe56g`, SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main app LIVE: deploy `dep-dckcbg56e07s73fj0r9g`, SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Research endpoint LIVE: deploy `dep-dcidhitbedkc73ego4q0`, SHA `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- Read-only deploy metadata only; no secrets or environment values accessed.

## Data rights and status
TejHQ terms at https://tejhq.dev/data-terms (page states last updated 2026-11-26) distinguish keyless raw OHLCV/snapshot/action endpoints from adjusted prices requiring a free API key and paid-only endpoints. TejHQ states it has no NSE/BSE exchange licence; MIT applies to code, not market data. Source documentation: https://tejhq.dev/docs . The direct status endpoint https://api.tejhq.dev/v1/status was retried but remains inaccessible through the available retrieval route. Source trading date is therefore unverified; no trigger was changed and no shadow run dispatched. All use remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Acceptance matrix
| Gate | Status | Evidence / blocker |
|---|---|---|
| Engine deployment identity | PASS | Exact deployed SHA above |
| Workflow activation on main | BLOCKED | Branch filters; PR #170 draft |
| Prospective challenger accuracy | NOT TESTED | 0 matured eligible forecasts |
| Historical tournament | NOT TESTED | No new model-proof run/artifact verified this cycle |
| Opening-gap accuracy | NOT TESTED | No verified source/open/previous-close and eligible frozen pre-open set |
| 126/252-session prospective outcomes | BLOCKED | Not matured |
| External human review | NOT PERFORMED | No reviewer engaged |

## Safety and next action
No raw data fetched or persisted; no credentials requested; no paid/restricted data; no merge, deployment, spending or live execution. Every decision remains NO_TRADE. Next: obtain approved review of PR #170, verify source trading date through a permitted route, then trigger at most once for a new trading date. Historical/scenario work remains exploratory until rights, chronology and independent recomputation gates pass.
