# MarketIntel MODEL-PROOF surveillance — 23 December 2026, 19:39 IST

## Fresh repository and workflow verification

- Default-branch HEAD is `b474c81c533ee3ff9cbb84ad2e57ff66f454f35b` (commit time 2026-12-23T10:11:59Z). This is the 15:40 IST logbook-pointer commit; no newer main commit was observed.
- PR #155 is merged at `731d98fdc8abfc8931c1b5adb33c666826143126`.
- PR #168 remains open, non-draft, unmerged, head `0630a3101e4b8b81dce247b73151c3a74489079c`.
- PR #169 remains open, non-draft, unmerged, head `c1f21d02fd418462641a87742cfa098a622ba0e9`.
- PR #170 remains draft, unmerged, head `67012dc59d8abbbf64ce32714352b40afc6fcb54`.
- PR #171 remains draft, unmerged, head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`.
- PR #173 remains open/draft and unmerged at the time of this check; its earlier 16:43 addendum is not overwritten.

## CI exact failure reconfirmed

- Recovery run `51306384578` failed in final aggregator job `158495728512`.
- Barrier 1 job `158494006190` has 221 passed and 1 failed. Exact failing assertion:
  `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`.
- The test extracts the last logged deployed app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` and requires it to appear in `EXPECTED_APP_SHA`; the workflow expression instead contains PR SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` for pull_request and `github.sha` otherwise.
- Aggregator log shows b1=false, b2=false, b3=false. This confirms the same stale literal-SHA test contract defect; no unchanged rerun was made. PR #171 is the proposed draft correction and is not merged.
- No production release behavior, ancestry check, runtime assertion, or acceptance threshold was weakened.

## Workflow activation and data pipeline

- Main-branch files remain unchanged: shadow workflow blob SHA `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; historical tournament workflow blob SHA `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`.
- Both workflow push filters still list only `research/model-proof-framework-2026-12-16`; main activation remains BLOCKED pending reviewed integration of PR #170.
- Both workflow definitions are active and retain workflow_dispatch. Their presence does not prove a main-branch run.
- Latest repository Actions listing includes source refresh run `51352067307` on main, completed successfully. Its only job `refresh-sources` skipped the configured adapter refresh step, so it is not evidence of market-data ingestion or model validation.

## Shadow ledger and scorecard

- `data/shadow/latest_run.json` blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`. Latest trading date 2026-12-18; 350 events (120 forecasts, 220 gate audits, 10 settlements); 0 new events; 0 new gate audits; pinned engine `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; no raw market data persisted.
- `data/shadow/independent_audit.json` blob SHA: `8344710f20407a649c412d50df4c778adeada987`. PASS_LEDGER_INTEGRITY, 350 events, zero hash errors, zero input reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This audit does not certify predictive accuracy and is not external human review.
- Challenger scorecard remains at zero matured candidate forecasts, zero eligible directional observations and 48 predeclared comparisons not tested. Directional accuracy, calibration, bootstrap intervals and benchmark skill remain null/NOT TESTED; no percentage is asserted.
- Trigger file remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`. No trigger was updated.

## Render deployment identities

- Main application: service `srv-dc7rcbvlk1mc73fk1j1g`, live deploy `dep-dckcbg56e07s73fj0r9g`, SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Forecast engine: service `srv-dcai65p7lnhs73bkr7ng`, live deploy `dep-dce26ogn74is738pe56g`, SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Research endpoint: service `srv-dcidcj7lot8c73adfa8g`, live deploy `dep-dcidhitbedkc73ego4q0`, SHA `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- No secret or environment values were read. No deploy was triggered.

## Public source and rights check

- TejHQ terms page was freshly checked; it states updated 2026-11-26, personal use is free, raw-data publication/redistribution is prohibited, and TejHQ holds no NSE/BSE/NSE Indices licence. Exchange-level rights remain independently unconfirmed: https://tejhq.dev/data-terms
- Current docs say keyless OHLCV/snapshot/actions/status are EOD; adjusted prices and delivery require a free key; free Hugging Face data trails through end of month before last; current bulk parquet through latest close is paid and excluded: https://tejhq.dev/docs ; https://huggingface.co/datasets/tejhq/indian-markets
- Direct public fetch of `https://api.tejhq.dev/v1/status` failed in this run. Source trading date and action-feed completeness remain unverified. No inference of no corporate action, no settlement and no trigger.
- The latest source-refresh workflow job skipped its adapter refresh step; it does not change the above status.

## Acceptance disposition

- PASS: PR #155 merged; Render main/forecast/research service deploy identities verified; prior independent shadow ledger integrity.
- FAIL: main recovery CI stale-SHA assertion; final aggregator correctly failed.
- BLOCKED: main-branch shadow and historical workflow activation; TejHQ current trading-date/action-feed freshness; exchange-level rights.
- NOT TESTED: historical frozen top-50 tournament, monthly expanding-window scenarios, Jan–Jun to July strict forward test, regime/event strata, untouched confirmatory holdout, independent historical metric recomputation, date-cluster bootstrap/Holm, portfolio economics, opening-gap scoring.
- NOT PROVEN: predictive superiority; prospective 126/252-session maturity. External human review NOT PERFORMED. Deployed API 21/60-session fold-size defect remains.
- Next actions: validate PR #171 exact-head correction without weakening ancestry/runtime checks; review PR #170 before main activation; obtain a successful permitted source status/action check before any new-date trigger; run historical tournament only on the research branch and under personal-research restrictions.
- Residual risk: forecast skill remains unproven; no eligible prospective accuracy denominator. All data-derived work PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; $0; no live execution; NO_TRADE.
