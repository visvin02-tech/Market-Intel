# Model-proof surveillance addendum — 2026-12-18 11:41 IST

**Scope:** hourly exact-head verification, workflow diagnosis, shadow/source freshness check and public source-rights review. $0 spend. No credentials, authorization, protected exchange data, merge, deploy, migration, trade, IPO application or execution.

## Repository and deployment identity
- PR #155 remains OPEN/UNMERGED; head `8d99ee0860d883ee5c78f7fcb8e03ae1c5bc09bf`; base/main `62c1b52488922173495cfd00c9edd06d38bdc3e2`. Research branch: `research/model-proof-framework-2026-12-16`.
- Exact-head pull-request Actions on 18 Dec: model-proof tests `50230420066` PASS; three-barrier CI `50230420163` PASS (all three barriers and final aggregation); forecast smoke `50230420097` PASS; production acceptance smoke `50230420112` PASS; IPO pre-listing smoke `50230420043` PASS; IPO V2 `50230420126` PASS. These establish software/route contracts only.
- The wrapper tournament `50230420061` reports SUCCESS, but its EOD/holdout collection step was SKIPPED. Job log confirms `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`; warning says external collection skipped. Artifact `17197192009`, 816 bytes, SHA-256 `cc916c043c578866c0687e2d490e73c43aeeb7a0ecf1fe322e13d4c55bc5715b`, is a rights-gate receipt only. It is not a scorecard or holdout.
- Dedicated `model-proof-historical-tournament.yml` exists on PR #155 and pins engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, but no run for this workflow/head was returned in Actions. This connected GitHub integration exposes job reruns but no workflow-dispatch action; no source-changing commit was manufactured to trigger it. No historical tournament result is claimed.
- Render service `srv-dcai65p7lnhs73bkr7ng` latest LIVE deploy `dep-dce26ogn74is738pe56g`, commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. Service remains free plan in Singapore, auto-deploy branch `marketintel-forecast-engine-deploy`. No environment values/secrets read; no deployment/config changes.

## Shadow ledger and source freshness
- Ledger `data/shadow/shadow_predictions.jsonl` blob SHA `3852cd87733eba6c889f1b343d89709bb49e63f7`; latest-run file unchanged from prior audit: `2026-12-16T15:12:55.178067Z`, trading date `2026-12-16`, 220 events (60 forecasts, 160 gate audits), zero settlements.
- Independent ledger audit file reports `PASS_LEDGER_INTEGRITY`, zero errors, zero reconstruction mismatches, ledger SHA-256 `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`. This is integrity only, not accuracy certification or human review.
- Trigger remains `initial-shadow-run-2026-12-16`; no new trigger pushed.
- Fresh TejHQ status endpoint lookup at `https://api.tejhq.dev/v1/status` was inaccessible through the available web fetch; current search confirmed documentation but did not return a live `trading_date`. Therefore newer session not verified, no shadow run initiated and no settlement attempted. Endpoint failure is not evidence that no corporate action occurred.

## Historical and statistical evidence
- The wrapper's success must not be misread: the 816-byte receipt and skipped external collection prove the rights guard is functioning, not that data or forecasts were tested.
- No current-head historical scorecard, derived forecast table, source revision manifest or independent recomputation artifact was found in the research branch. Historical holdout remains BLOCKED/NOT TESTED.
- The code's own previous supplemental gate audit for AXISBANK/252-session showed 10 OOS forecasts across 2 folds, LOW_POWER_NOT_PROVEN; return-regression R2 -0.418 and MAE 0.349 versus zero-baseline MAE 0.291; 3-trade simplified strategy compounded -80.2% versus same-origin buy-and-hold -27.9%, zero win rate after assumed costs. These are diagnostic observations only, tiny sample, source/action authentication unverified and not a complete portfolio backtest. They are evidence against a success claim, not a valid tournament acceptance.
- Deployed API's 21/60-session fold sample-size defect remains open; no threshold weakened and no production patch deployed.

## Fresh public source review
- TejHQ terms page updated 2026-11-26: https://tejhq.dev/data-terms . It explicitly permits free personal private research/backtesting and local retention under its own terms, prohibits raw redistribution, and states it holds no NSE/BSE/NSE Indices licence. Exchange-level rights therefore remain unconfirmed. Treat any permitted run as PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- Current dataset README: https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md . It describes raw prices, actions, adjusted prices, symbol history, derived metrics and point-in-time universe; parquet history trails the API by more than one month. A moving `main` is not a pinned revision. Exact dataset commit, terms revision, source file hashes and coverage must be captured at run time.
- API docs: https://tejhq.dev/docs ; keyless endpoints include OHLCV, snapshots, actions and status. Adjusted prices/symbol history require free-key sign-in; no key requested or used. Retail/Pro-only data excluded.
- NSE policy search result: https://nsearchives.nseindia.com/web/sites/default/files/inline-files/NSE_Data_Sharing%26Usage_Policy.pdf . Public search excerpt states permitted use must be set out in relevant agreements and redistribution is restricted. No NSE data requested or accessed.
- No Yahoo scraping, Aswin dataset, paid feed or restricted endpoint used. RBI/OGD/FRED integration not attempted because a dataset-specific licence and release-time audit have not been established.

## Acceptance matrix
| Gate | Status | Evidence |
|---|---|---|
| Exact-head deterministic framework tests | PASS | Run 50230420066 |
| Three-barrier CI | PASS | Run 50230420163 |
| Route/production smoke checks | PASS | Runs 50230420097, 50230420112, 50230420043 |
| Wrapper workflow | PASS as wrapper only | Run 50230420061 |
| Historical EOD/holdout collection | BLOCKED / NOT TESTED | Collection skipped; rights false; receipt 17197192009 |
| Dedicated historical tournament | NOT RUN | No matching workflow run; no dispatch action exposed |
| Shadow ledger integrity | PASS (integrity only) | 220 events; independent SHA above |
| Fresh prospective update | BLOCKED | Status endpoint inaccessible; trigger unchanged |
| Predictive superiority | NOT PROVEN | No accepted scorecard; diagnostic sample underpowered |
| Full portfolio economics | NOT TESTED | Simplified proxy is not a complete simulation |
| 126/252 prospective outcomes | NOT MATURED / NOT PROVEN | Zero settlements |
| External human review | NOT PERFORMED | Computational audit only |
| Engine horizon defect | OPEN | 21/60 folds too small under existing test_size=80 |
| Production/transactions | UNCHANGED / NO_TRADE | Live SHA remains pinned |

## Next actions
1. Retry TejHQ status on the next scheduled pass; trigger at most once only after a verified newer trading date.
2. Execute the dedicated historical workflow only through an authorized workflow-dispatch route, at a pinned TejHQ dataset commit; keep raw parquet ephemeral and derived-only outputs in artifacts.
3. Do not change the NSE authorization flag. The private TejHQ personal-use scope does not resolve independent exchange rights.
4. Preserve strict minimum sample and maturity gates; retain LOW_POWER_NOT_PROVEN where applicable.
5. Prepare a separate research-only patch for the deployed horizon fold defect; do not merge/deploy.

**Outcome:** PARTIAL. Engineering CI PASS; shadow integrity PASS; historical tournament and holdout BLOCKED/NOT TESTED; prospective freshness BLOCKED; predictive superiority NOT PROVEN; long-horizon maturity NOT PROVEN. $0 spend, PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED, all decisions NO_TRADE.
