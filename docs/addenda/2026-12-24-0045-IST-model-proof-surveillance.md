# MarketIntel MODEL-PROOF surveillance — 2026-12-24 00:45 IST

## Current-run evidence

- Repository: https://github.com/visvin02-tech/Market-Intel (default branch main).
- PR #155 is merged; research branch `research/model-proof-framework-2026-12-16` still exists. Exact prior merge commit is recorded in earlier logbook entries.
- PR #168 remains open, non-draft, head `0630a3101e4b8b81dce247b73151c3a74489079c`. Its recorded PR-head checks remain green: recovery #50744915825 and release gate #50744915957, plus isolated forecast smoke #50744915834 and live acceptance #50744915840. This is PR-head evidence only; PR #168 is not merged.
- PR #170 remains draft, head `67012dc59d8abbbf64ce32714352b40afc6fcb54`; PR #169 remains open, head `c1f21d02fd418462641a87742cfa098a622ba0e9`; PR #171 remains draft/non-mergeable, head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`; PR #175 is open documentation-only.
- Both workflow files fetched from main still have a push branch filter containing only `research/model-proof-framework-2026-12-16`, not `main`. Shadow workflow blob SHA `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; historical tournament workflow blob SHA `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`. Main-branch push activation remains BLOCKED. No workflow dispatch or trigger write was made.

## New GitHub Actions run and root-cause evidence

- PR #175 head `2b3709a98397c4239198ddee4774382cc465af08` associated workflow runs: recovery `51365686234` (run 1096), isolated forecast smoke `51365686402` (run 561), live production acceptance smoke `51365686256` (run 557), IPO smoke `51365686149` (run 555).
- Recovery run `51365686234`: barrier jobs 1, 2 and 3 completed as jobs but each wrote `passed=false`; final aggregator job `158699430219` correctly failed with b1=false, b2=false, b3=false. Barrier job IDs: `158697150804`, `158697993135`, `158698706333`.
- Barriers 1 and 2 each report 221 passed / 1 failed. Exact failure remains `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`: test expects deployed main SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` to appear literally in workflow expression `github.event_name == 'pull_request' && '8cb3cd113dd94df99a8ac8cf12649f8c6135974d' || github.sha`. Barrier 3 reports compile=0, import=0, tests=1, api=0. This is a repeat of the stale literal-SHA test contract; the final aggregator is not an independent defect. No unchanged rerun was made.
- Barrier 3 diagnostic artifact ID `17676227630`; ZIP SHA-256 `8ceda690f34087e60c21434148bfb446a70599d871a8772dbeef78d7afd8d031`; https://github.com/visvin02-tech/Market-Intel/actions/runs/51365686234/artifacts/17676227630
- Forecast smoke job `158697151582` failed in public-contract validation. Its log shows JSONDecodeError while decoding the response body at request() after an HTTP response; response body/content-type was not recorded, so exact endpoint/body root cause remains NOT DETERMINED. Do not infer service outage from this alone.
- Live acceptance smoke job `158697152013` failed because it waited for expected release SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, while the healthy main service returned release SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. This confirms stale expected-SHA logic in this run.

## Render deployment identities

Latest deployment records fetched from Render:
- Main application `marketintel-v12-o4qc`: LIVE deploy `dep-dckcbg56e07s73fj0r9g`, SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Forecast engine `marketintel-forecast-engine`: LIVE deploy `dep-dce26ogn74is738pe56g`, SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` (pinned exact deployed engine).
- Research endpoint: LIVE deploy `dep-dcidhitbedkc73ego4q0`, SHA `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- No secrets or environment values were read; no deploy was triggered.

## Shadow ledger

- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: latest trading date 2026-12-18; completed_at_utc 2026-12-20T20:18:54Z; 350 events (120 forecasts, 220 gate audits, 10 settlements); 0 new events; 0 gate audits appended; source rights `PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED`; no raw market data persisted.
- `data/shadow/independent_audit.json` blob SHA `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY, 0 hash errors, 0 reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This audit certifies structural integrity only, not accuracy; external human review NOT_PERFORMED.
- `data/shadow/challenger_scorecard.json` blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 48 predeclared comparisons, 0 matured candidate forecasts, 0 eligible outcomes/date clusters; directional accuracy and intervals null / NOT TESTED. Null is not 0%.
- `data/shadow/trigger.txt` remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`. No new trading date was verified; no trigger or settlement was made.

## Public source and rights

- TejHQ terms revision 2026-11-26: https://tejhq.dev/data-terms . Terms state personal research use, prohibit raw-data redistribution, and say TejHQ has no NSE/BSE/NSE Indices licence. Exchange-level rights remain unconfirmed. No paid endpoint or tier used.
- Current docs: https://tejhq.dev/docs . Keyless endpoints are EOD OHLCV, snapshot, actions and status; adjusted-price access requires free key. No authorization was requested.
- Direct GET https://api.tejhq.dev/v1/status was attempted through public web retrieval and returned inaccessible; source trading_date therefore NOT VERIFIED. No inference about missing corporate actions.
- Historical data card: https://huggingface.co/datasets/tejhq/indian-markets ; free parquet ends at the month before last. No raw data downloaded or persisted during this run.

## Acceptance disposition

- PASS: prior PR #168 exact-head CI; shadow ledger structural integrity; current Render deployment identities.
- FAIL: current main recovery run #51365686234; current forecast smoke #51365686402; current live acceptance smoke #51365686256.
- BLOCKED: main-branch workflow activation; TejHQ source trading-date/action freshness.
- NOT TESTED: historical frozen top-50 tournament, Jan–Jun → July strict forward scenario, monthly expanding windows, regime/event coverage, untouched confirmatory holdout, independent historical scorecard recomputation, date-cluster bootstrap/Holm, full portfolio economics, opening-gap forecast accuracy.
- NOT PROVEN: predictive superiority and prospective 126/252-session maturity. External human review NOT PERFORMED.
- Known deployed-engine defect remains: API max horizon 60 sessions and hard-coded test_size=80 yields insufficient test origins for 21/60-session acceptance. Do not weaken sample criteria.
- Next actions: correct stale SHA contract on a changed code branch and rerun exact-head CI; inspect non-JSON forecast response safely (status/content-type/body class only, no secrets) before changing endpoint expectations; review PR #170 before activating main triggers; do not start historical tournament until branch/workflow and data-rights gates are resolved.
- Residual risk: no verified predictive skill. All data-derived work remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0 spend; no restricted data, authorization change, merge, deployment, live execution or investment action. Every decision NO_TRADE.
