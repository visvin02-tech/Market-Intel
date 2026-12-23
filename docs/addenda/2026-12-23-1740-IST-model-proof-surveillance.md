# MarketIntel model-proof surveillance — 2026-12-23 17:40 IST

## Scope and safety
Read-only programme verification plus append-only documentation. $0 spend; no paid endpoint, paid-tier TejHQ data, additional NSE authorization, restricted access, raw-data persistence, secret/config change, merge, deployment, migration, broker order, trade or IPO application. Every decision remains NO_TRADE. Derived outputs are PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Repository and CI
- Repository: https://github.com/visvin02-tech/Market-Intel
- Latest main SHA verified from PR base/current main history: `b474c81c533ee3ff9cbb84ad2e57ff66f454f35b`.
- PR #155 remains merged at `731d98fdc8abfc8931c1b5adb33c666826143126`.
- PR #168 open, head `0630a3101e4b8b81dce247b73151c3a74489079c`; #169 open, head `c1f21d02fd418462641a87742cfa098a622ba0e9`; #170 draft, head `67012dc59d8abbbf64ce32714352b40afc6fcb54`; #171 draft, head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`; #173 is this documentation PR. No PR merged.
- Main push run `51306384578` (head `b474c81c533ee3ff9cbb84ad2e57ff66f454f35b`) completed FAILURE. Barrier jobs 1, 2 and 3 completed as jobs, but each validation suite failed the same assertion: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`. Exact mismatch: test requires deployed app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` to appear literally in an expression whose PR branch contains stale SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`. Each of barriers 1 and 2 reports 221 passed / 1 failed; barrier 3 reports compile=0, import=0, tests=1, api=0. Final aggregator received b1=false, b2=false, b3=false and correctly failed. Artifact ID `17649789017`, SHA-256 `d92c6a4762922eff61fdca32a77db1c941743989c4021b023d9a7571d58b8339`. No unchanged rerun.
- PR #171's correction is still draft/unmerged and has no status checks exposed by the combined-status endpoint in this run. Do not claim the correction passes. PR #168 remains open/unmerged.
- Both model-proof workflow files on main still list only `research/model-proof-framework-2026-12-16` in their push branch filters; main is not included. PR #170 remains draft. Thus main-triggered shadow and historical tournament activation is BLOCKED. No workflow dispatch or trigger write performed.

## Render deployments
Fresh deploy lists:
- Main application `srv-dc7rcbvlk1mc73fk1j1g`: LIVE `dep-dckcbg56e07s73fj0r9g`, commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Forecast engine `srv-dcai65p7lnhs73bkr7ng`: LIVE `dep-dce26ogn74is738pe56g`, pinned commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Research endpoint `srv-dcidcj7lot8c73adfa8g`: LIVE `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
No deployment was triggered and no secrets/environment values were read.

## Shadow ledger and scorecard
- `data/shadow/latest_run.json`: latest source date 2026-12-18; completed 2026-12-20T20:18:54Z; 350 events (120 forecasts, 220 gate audits, 10 settlements); zero new events and zero new gate audits; 10/10 symbols loaded; no raw market data persisted; pinned engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Independent audit: `PASS_LEDGER_INTEGRITY`, 350 events, zero hash errors, zero reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This proves ledger structure only, not predictive accuracy; external human review NOT_PERFORMED.
- Challenger scorecard: zero matured candidate forecasts, zero eligible origins, zero date clusters, 48 predeclared comparisons; directional accuracy, balanced accuracy, MCC, Brier and confidence intervals are null/NOT TESTED. No prospective accuracy claim is valid.

## Public data-source check
- TejHQ data terms current page says updated 2026-11-26; personal research/backtesting/paper trading is allowed, but data is not covered by the MIT code licence, TejHQ has no NSE/BSE/NSE Indices licence, and raw data publication/redistribution is prohibited. Exchange-level rights remain unconfirmed. https://tejhq.dev/data-terms
- TejHQ's current AI/data documentation explicitly describes the API as end-of-day only and says there is no intraday data. Therefore this source cannot substantiate live opening-gap surveillance. https://tejhq.dev/ai
- The public Hugging Face parquet history trails by more than one month; latest-close bulk downloads are Retail/Pro only and excluded. https://tejhq.dev/ ; https://tejhq.dev/blog/bulk-parquet-downloads (18 Dec 2026).
- Direct `https://api.tejhq.dev/v1/status` retrieval was retried in this run and remained inaccessible. Source trading date and corporate-action feed completeness remain UNVERIFIED. Do not infer no corporate actions; no trigger update or settlement.
- Opening directional accuracy remains BLOCKED / NOT TESTED: no authenticated live opening feed and no matured pre-open eligible forecast records. Historical daily OHLCV is not an intraday opening feed.

## Acceptance
- PASS: Render deployment identities; prior independent shadow-ledger integrity audit.
- FAIL: main recovery run `51306384578` due to the stale hard-coded SHA test assertion.
- BLOCKED: main-branch workflow activation; TejHQ source-date/action freshness; opening-gap live source; exchange-level data rights.
- NOT TESTED: frozen top-50 tournament, monthly expanding windows, Jan–Jun→July strict forward test, scenario/regime matrix, untouched holdout, independent historical recomputation, bootstrap/Holm and portfolio economics.
- NOT PROVEN: predictive superiority and 126/252-session prospective maturity. API 21/60-session test-size defect remains. External human review NOT PERFORMED.
- Next action: fix the test contract in the research PR and verify exact-head CI; obtain normal review for #170 before main workflow activation; use only rights-compliant EOD data for historical testing and do not claim opening-gap coverage without a genuine pre-open/live source.
