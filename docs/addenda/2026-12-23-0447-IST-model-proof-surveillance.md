# MarketIntel MODEL-PROOF surveillance — 2026-12-23 04:47 IST

Scope: read-only connected GitHub/Render inspection and public-source screening. No merge, deployment, trigger update, raw market-data collection, secret/config access, rights change, spend or investment execution.

## Repository and pull requests

- Main HEAD observed: `1cd77cbe40912a4decd0e70cc432f4a79613ddb3` (latest commit timestamp 2026-12-22T21:18:30Z).
- PR #155 is merged at `731d98fdc8abfc8931c1b5adb33c666826143126`.
- PR #168 OPEN / ready for review, exact head `0630a3101e4b8b81dce247b73151c3a74489079c`. Its description identifies the recovery defect precisely: steps marked `continue-on-error` were evaluated using `steps.*.outcome`; GitHub preserves a failed raw outcome even after a successful retry, while `conclusion` reflects final success. PR #168 also replaces literal release SHA matching with commit-ancestry validation. Exact-head CI runs 50744915825 (recovery), 50744915840 (production acceptance), and 50744915957 (release gate) all succeeded. This is PR-only evidence; not merged or deployed.
- PR #169 OPEN, exact head `c1f21d02fd418462641a87742cfa098a622ba0e9`; calibration work is not merged/deployed.
- PR #170 OPEN / DRAFT, exact head `67012dc59d8abbbf64ce32714352b40afc6fcb54`. Exact-head runs 50878844542, 50878844555 and 50878844567 succeeded; production acceptance run 50878844639 failed. Draft remains unmerged.
- PR #171 OPEN / DRAFT, exact head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`. Recovery run 50962099202 and isolated forecast smoke 50962099205 succeeded; production acceptance run 50962099184 failed. Draft remains unmerged.
- PR #172 OPEN / DRAFT, exact head `44bda3cf5d7d0533526ae8bbe1f132e84410566c`.
- Latest main recovery run in current Actions listing remains #1066 / ID 51172435674, failed after three barrier jobs succeeded; its final consolidation failed. The run predates PR #168's correction. Do not rerun unchanged main workflow. Latest scheduled main health/source-refresh runs 51193094413 and 51190098435 completed successfully; these are health/source-refresh jobs, not historical predictive acceptance.

## Workflow activation

Current main workflow file blob SHAs:
- `.github/workflows/model-shadow-validation.yml`: `c6b884c724d925b1f1fd7d61c485e54c66908e1c`.
- `.github/workflows/model-proof-historical-tournament.yml`: `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`.

Both push filters still include only `research/model-proof-framework-2026-12-16`, not `main`. PR #170 proposes adding main. No trigger-file update was attempted because it would not activate these workflows under the current main configuration and no approved workflow correction has been merged.

## Render deployment verification

Latest deploy records:
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: LIVE, deploy `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main application service `srv-dc7rcbvlk1mc73fk1j1g`: LIVE, deploy `dep-dckcbg56e07s73fj0r9g`, commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`: LIVE, deploy `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- No secrets or environment values were read. Forecast engine pin remains unchanged; no deployment initiated.

## Shadow state and data freshness

Latest `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`:
- Latest recorded source date 2026-12-18; completed 2026-12-20T20:18:54Z.
- 10/10 symbols loaded; 120 frozen forecasts; 220 gate audits; 10 ledger settlement events; 350 total events; no new events appended.
- Forecast engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- `raw_market_data_persisted=false`; `trading_authorized=false`; rights status `PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED`.
- Challenger scorecard remains 48 comparisons, zero matured candidate forecasts/eligible outcomes, 0% maturity coverage; prospective directional accuracy N/A. The 10 ledger settlement events are not matured challenger forecast outcomes.
- TejHQ direct status endpoint was attempted again in this run and was inaccessible. No new source trading date or complete corporate-action feed verified. No absence of corporate actions inferred; no trigger or settlement changed.

## Public terms/source screening

TejHQ data terms page retrieved on 2026-12-23; it states last updated 2026-11-26. It confirms personal research/backtesting/paper shadow use, prohibits raw-data publication/redistribution, states TejHQ has no NSE/BSE/NSE Indices data licence, and says exchange terms apply independently. The MIT licence applies to code, not market data. Source: https://tejhq.dev/data-terms . TejHQ's 2026-12-18 announcement confirms latest-close whole-parquet bulk endpoint is Retail/Pro; excluded under the $0 constraint: https://tejhq.dev/blog/bulk-parquet-downloads . No paid endpoint or credential used.

## Acceptance matrix

- PASS: PR #155 merged; deployed forecast engine exact pin verified; Render live deploy identities verified; PR #168 exact-head recovery, production acceptance and release-gate CI previously passed.
- FAIL: latest main recovery consolidation run 51172435674 (pre-PR #168 main commit).
- BLOCKED: main activation of shadow/historical workflows; current TejHQ status/action freshness; historical data tournament under deferred NSE authorization and unconfirmed exchange rights.
- NOT TESTED: fresh independent scorecard recomputation this run; full top-50 per-symbol/month scenario matrix; strict Jan–Jun→July frozen forward test; untouched confirmatory holdout; date-cluster bootstrap and Holm inference; complete paired benchmark analysis; verified sector/index/event strata; full cost-aware portfolio simulation.
- NOT PROVEN: predictive superiority; prospective 126/252-session maturity by deadline.
- External human review: NOT PERFORMED. Computational audits do not constitute human certification.

## Next action and residual risk

Review PR #168's exact-head evidence for approval; do not merge without explicit approval. Keep PR #170/#171 drafts unmerged pending complete exact-head checks and approval. Do not change the data-rights gate or production pin. Retry TejHQ status/action freshness on the next scheduled run; trigger only if a newer trading date is positively verified and the approved workflow path is active. Continue to label all outputs PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0; NO_TRADE.
