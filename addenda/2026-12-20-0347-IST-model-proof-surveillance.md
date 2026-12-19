# MarketIntel model-proof surveillance — 20 December 2026, 03:47 IST

## Verified repository state
- PR #155: OPEN, UNMERGED; https://github.com/visvin02-tech/Market-Intel/pull/155
- Exact PR head: `e38e1bb1c30d96ebc1c298d43e281e2b014e1889`
- Base/main SHA: `62c1b52488922173495cfd00c9edd06d38bdc3e2`
- Seven pull_request workflows completed successfully on the exact PR head: 50540966091 (production acceptance), 50540966094 (model-proof framework), 50540966106 (historical tournament), 50540966100 (IPO pre-listing smoke), 50540966105 (IPO V2), 50540966098 (forecast smoke), 50540966171 (three-barrier recovery).
- Tournament job 155948689452: setup/dependencies/environment/compile/tests/rights check PASS; actual “Collect official EOD and evaluate strict 2025-2026 holdout” step SKIPPED because the rights approval flag remains false. Artifact 17330439864, 816 bytes, is a gate artifact, not a scorecard. Raw data was not collected by this run.

## Shadow evidence
- `data/shadow/latest_run.json` blob SHA: `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`; latest source trading date 2026-12-16; 60 forecasts, 160 gate audits, 220 total events, 0 settlements; ledger audit status VALID; no raw market data persisted.
- Forecast engine pinned in shadow records: `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; model code hash `ee4264a1408e5ae48f538e8806bc786e3817bd78ff6e6ace808ef1c4a91315f7`.
- Ledger blob SHA: `3852cd87733eba6c889f1b343d89709bb49e63f7`. Independent shadow audit script SHA: `5ca83121e21d480484832324baf5f2d7e51ef98f`; script explicitly checks hashes/append-only relationships and does not certify forecast accuracy or constitute external review.
- Existing 252-session AXISBANK candidate record: 10 OOS observations; AUC 0.04; Brier 0.379142 versus base 0.278839; return MAE 0.348667 versus zero-return MAE 0.291201; LOW_POWER_NOT_PROVEN and FAIL_OR_INCONCLUSIVE. Other candidate records vary, but the 21/60/126/252-session rows generally have only 20 or 10 OOS observations, below the 30-observation minimum. One isolated 60-session benchmark pass with 20 observations remains low-power and is not proof. 1/5-session records have more observations but mixed results and no accepted statistical superiority.
- No settlement was attempted: TejHQ status endpoint could not be retrieved on this run, so no newer trading date or corporate-action state was established. No trigger was issued.

## Render deployment verification
- Research endpoint live deploy: `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- Forecast engine live deploy: `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main application live deploy: `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`.
- No deployment, configuration, secret, database or network changes.

## Source screening
- TejHQ terms URL https://tejhq.dev/data-terms, revision dated 2026-11-26: personal use only under TejHQ terms; no NSE/BSE/NSE Indices licence; raw redistribution prohibited; exchange rights remain independently unconfirmed. Dataset README https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md describes adjusted prices, actions, symbol history and liquidity universe but says data ends at the month before last.
- OGD India GODL https://data.gov.in/Godl can permit reuse only for individual datasets explicitly carrying that licence; verify each dataset's licence metadata and release timestamps before use. Portal terms https://data.gov.in/terms-of-use say individual dataset licence metadata governs and third-party material may require separate permission.
- NSE Data Sharing & Usage Policy https://www.nseindia.in/static/market-data/nse-data-policy and NSE Index product terms https://www.nse.in/static/nse-indices/products-services show market/index rights are not granted merely by public visibility. No NSE index data was used. Sector/index tests remain NOT TESTED.

## Acceptance
- Engineering CI on exact PR head: PASS 7/7.
- Historical adjusted-price holdout: BLOCKED by closed rights flag; no scorecard.
- Predictive superiority: NOT PROVEN; independent full historical metric recomputation not run because no eligible historical scorecard exists.
- Shadow ledger integrity: latest_run reports VALID; separate audit script is independent of forecast engine but not external human review.
- Shadow freshness: BLOCKED; latest source date remains 2026-12-16.
- Full portfolio economics, sector/index tests: NOT TESTED.
- 126/252-session prospective outcomes: NOT MATURED.
- External human review: NOT PERFORMED.
- All decisions NO_TRADE; $0 spend; PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

Next action: retry source status/action-feed checks next scheduled pass; do not trigger unless a strictly newer source trading_date is verified. Preserve the rights gate. Continue short-horizon shadow maturation only with complete price and action evidence. Do not merge or deploy PR #155 without explicit approval.
