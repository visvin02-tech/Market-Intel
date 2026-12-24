# MarketIntel MODEL-PROOF surveillance — 24 December 2026, 20:45 IST

## Run disposition
- Predictive acceptance: NOT PROVEN.
- Classification: PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- Trading: NO_TRADE; trading_authorized=false.
- Spend: $0. No paid service, key, trial, infrastructure change or overage.
- No merge, deployment, secret/configuration change, database mutation, rights change or live execution.

## Repository / PR / workflow
- Main HEAD: 75a361593b37a6400f40691a3ec501681a4f3443 (2026-12-24 13:11:22 UTC).
- PR #155 is CLOSED/MERGED at 731d98fdc8abfc8931c1b5adb33c666826143126. Its merged status is framework delivery only, not predictive acceptance.
- Latest main workflow run inspected: source refresh run 51609677665, head SHA 75a361593b37a6400f40691a3ec501681a4f3443, COMPLETED/SUCCESS. Job 159518572162 succeeded, but its “Refresh configured market/news adapters” step was SKIPPED. Therefore this is not evidence of fresh market-data ingestion.
- Current main shadow and scorecard files retain their previously recorded state; no newer historical tournament or shadow outcome artifact was verified in this run.
- Main-branch shadow/historical workflow activation remains subject to prior branch-filter issue; no workflow trigger was forced.

## Render deploy identities
- Main app service srv-dc7rcbvlk1mc73fk1j1g: latest listed deployment dep-dckcbg56e07s73fj0r9g, LIVE, commit 934af443d0e3ccb8f1d91471351f53c76b9bcfa5.
- Forecast engine service srv-dcai65p7lnhs73bkr7ng: deployment dep-dce26ogn74is738pe56g, LIVE, exact commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636.
- Forecast engine remains pinned to the required deployed SHA. No deploy triggered.

## Shadow ledger and scorecard
- data/shadow/latest_run.json blob SHA aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e: completion 2026-12-20T20:18:54Z; latest trading date 2026-12-18; 350 events (120 forecasts, 220 gate audits, 10 settlements); zero new events and zero new gate audits; raw market data not persisted; 10/10 symbols loaded; rights status PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED.
- data/shadow/challenger_scorecard.json blob SHA 579bdfa624cecb070b95f1cb8b6fd1e4b2af4263: family size 48; zero matured candidate forecasts, zero eligible origins and zero date clusters. Directional accuracy, balanced accuracy, MCC, Brier, calibration and confidence intervals are null / NOT TESTED. No percentage can be reported.
- data/shadow/trigger.txt remains “initial-shadow-run-2026-12-16”. No trigger update: the exact TejHQ status payload/source trading_date could not be retrieved in this run, so a new trading date cannot be verified and duplicate-trigger protection cannot be satisfied.
- Independent shadow audit script exists at blob SHA afa57c54e2b1bd7ef6ad3e852b252494c311ee78; no fresh execution of that script was possible in this run. Prior ledger-integrity PASS is not promoted to a new-run accuracy result.

## TejHQ current public documentation and endpoint check
- Direct GET https://api.tejhq.dev/v1/status was attempted via web retrieval and returned an internal retrieval error. This is a retrieval limitation; it does not establish that TejHQ is down.
- Current TejHQ docs say keyless endpoints include OHLCV, snapshots and actions; adjusted prices, symbol history and delivery require a free key; universe and bulk endpoints are paid. No key was requested or used. Docs: https://tejhq.dev/docs.
- Terms page last updated 2026-11-26 states TejHQ has no NSE/BSE/NSE Indices licence; MIT covers code only, not market data; raw responses cannot be redistributed; derived analysis can be retained. Terms: https://tejhq.dev/data-terms.
- Hugging Face dataset trails by more than a month; it is not suitable for 24 Dec latest-open settlement. Dataset: https://huggingface.co/datasets/tejhq/indian-markets.
- No paid or restricted endpoint, credential, data-rights bypass or external dataset was used.

## 24 December opening-direction check
- Public contemporaneous reporting gives NIFTY 50 prior close 25,526.00 and opening 25,490.45: -35.55 points / -0.14%. Sensex prior close 82,965.33 and opening 82,990.57: +25.24 points / +0.03%. These are index opening observations only, not forecast-accuracy scores.
- Sources: https://www.money9live.com/share-market/nifty-50-opens-lower-sensex-gains-stock-market-opening-24-december-sectoral-index-top-gainers-and-loosers-article-118775.html ; https://www.ndtvprofit.com/markets/stock-market-today-live-sensex-opens-flat-nifty-slips-below-25-500-12506738/
- No exact pre-open frozen MarketIntel prediction with verified timestamp, model hash and input-history hash was paired to these opens. Index opening directional accuracy: NOT TESTED.
- Individual-stock >=2% opening-gap scan: NOT TESTED because paired verified opening and prior-close values, corporate-action checks and matching frozen forecasts were not available in this run. Do not infer stock gaps or score post-open forecasts.

## Historical / scenario acceptance
- Historical tournament: no new completed tournament artifact verified. Historical predictive edge remains NOT PROVEN.
- January–June -> July strict forward test, rolling monthly scenarios, top-50 per-symbol matrix, regime/sector/news/liquidity strata, full baseline pairing, Holm-adjusted date-cluster inference and full portfolio economics: NOT TESTED or BLOCKED pending verified inputs/artifacts.
- 126/252-session prospective outcomes remain BLOCKED until maturity; never backfill.
- External human review: NOT PERFORMED. Computational audit is not external certification.

## Acceptance matrix
- PR #155 framework merge: PASS (framework only).
- Main source-refresh workflow: PASS as workflow; actual adapter refresh step SKIPPED.
- Forecast engine deployed SHA identity: PASS.
- Shadow ledger historical integrity record: PASS (carried evidence; not a fresh execution).
- New prospective forecast maturity / directional accuracy: NOT TESTED (zero matured challenger outcomes).
- Historical predictive superiority: NOT PROVEN.
- Opening-index accuracy: NOT TESTED (no frozen pre-open forecast pairing).
- Individual stock opening gaps: NOT TESTED.
- TejHQ source trading_date / action feed: BLOCKED (status endpoint retrieval unavailable).
- Historical monthly scenario matrix / portfolio economics: NOT TESTED.
- 126/252-session prospective outcomes: BLOCKED pending maturity.
- External human review: NOT PERFORMED.

## Next actions / residual risk
1. Retry exact TejHQ status and action completeness next scheduled check; only update trigger.txt when source trading_date is verified newer than latest_run.
2. Keep workflow trigger unchanged until current main branch filters and exact run state are verified; do not force a run.
3. Reconcile historical runner and scenario artifacts; run only after rights/coverage/adjustment gates are satisfied.
4. Obtain frozen pre-open prediction records and independently verified opening/previous-close data before any opening score.
5. Preserve all abstentions, missing symbols, corporate-action exclusions and low-power cells; keep all decisions NO_TRADE.

This is computational programme surveillance, not external human or regulatory certification.
