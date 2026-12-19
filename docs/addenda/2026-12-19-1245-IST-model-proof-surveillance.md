# 2026-12-19 12:45 IST — hourly model-proof surveillance

## Verified repository and CI state
- PR #155 research branch exists and remains OPEN / UNMERGED per latest programme record. Last verified pull-request head: `65bc60199e4d38e2c12de7177fdd311537ec5803`; main `62c1b52488922173495cfd00c9edd06d38bdc3e2`. The current branch ref was found; a direct PR metadata endpoint was not available through the connected GitHub actions in this run, so do not represent the head as freshly re-fetched.
- Fresh GitHub Actions query for exact head `65bc60199e4d38e2c12de7177fdd311537ec5803`: four PASS (model-proof 50447753842, IPO V2 50447753824, three-barrier 50447753853, tournament tests/rights gate 50447753885) and three FAIL (production acceptance 50447753935, forecast smoke 50447753880, IPO prelisting smoke 50447753816).
- Retrieved all three failed job logs. Production job 155658658883 fails at `/api/forecast-engine/health`: HTTP 503, `FORECAST_ENGINE_UNREACHABLE`, detail “The read operation timed out”. Forecast job 155658658606 fails decoding an empty/non-JSON response in `request('/health')`. IPO job 155658658725 fails decoding an empty/non-JSON body in `get(path)`. These are separate availability and response-parser issues. No retry of unchanged failures, code patch, or weakening of assertions.
- Corrective research change remains: parse status/content-type/body independently, handle empty/non-JSON payloads without masking HTTP failures, retain original health/schema/readiness/409 assertions. Investigate proxy timeout separately.

## Render
- Services discovered: research endpoint `srv-dcidcj7lot8c73adfa8g`, forecast engine `srv-dcai65p7lnhs73bkr7ng`, main app `srv-dc7rcbvlk1mc73fk1j1g`.
- Latest listed deployments: research endpoint LIVE at `1205f3dc69629eb9095812a8f9da2e5f853024ce` (deploy `dep-dcidhitbedkc73ego4q0`); forecast engine LIVE at required pinned SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` (deploy `dep-dce26ogn74is738pe56g`); main app LIVE at `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` (deploy `dep-dcfrpi6gekts73e5vq40`). No secrets or environment values read; no deployment or configuration change.
- Previously observed public ingress `0.0.0.0/0` remains a security review item; no change made.

## Shadow ledger and status
- Fetched current `latest_run.json`: trading date 2026-12-16; 60 forecasts, 160 gate audits, 220 events, zero settlements; stored ledger audit VALID with zero errors; raw market data persisted=false; source rights status PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED. Blob SHA `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`.
- Ledger file blob SHA `3852cd87733eba6c889f1b343d89709bb49e63f7`. It contains frozen forecasts and supplemental audits; no ledger update occurred, so independent audit script was not rerun. The 252-session AXISBANK candidate remains 10 OOS observations / two folds, AUC 0.04, Brier 0.379142 vs 0.278839 baseline, regression MAE 0.348667 vs zero-baseline 0.291201; LOW_POWER_NOT_PROVEN / FAIL_OR_INCONCLUSIVE. Official deployed gate reports NOT_SUPPORTED_BY_DEPLOYED_ENGINE.
- Attempted fresh public status lookup at https://api.tejhq.dev/v1/status; web open returned Internal Error / inaccessible. Therefore no current trading_date or action feed was confirmed; no trigger, settlement, or inference about absence of corporate actions.

## Historical validation and source rights
- Exact-head tournament run 50447753885 passed software tests and the rights gate, but historical EOD collection and strict holdout were skipped because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`. No bypass.
- Fresh public search reconfirmed TejHQ terms revision 2026-11-26: personal research/backtesting allowed; raw redistribution prohibited; TejHQ has no NSE/BSE/NSE Indices licence and cannot grant exchange rights. Source: https://tejhq.dev/data-terms. Code MIT licence does not license exchange data.
- RBI DBIE is documented as offering reusable downloadable historical time series; RBI Handbook of Statistics 2025-26 release dated 31 July 2026 and April 2026 DBIE handbook are public. Source: https://data.rbi.org.in ; https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=24094 ; https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=63268. No macro series ingested; point-in-time release/vintage metadata and series-specific conditions must be recorded first.
- Statistical superiority remains NOT PROVEN. Strict confirmatory holdout BLOCKED. Full portfolio economics and sector/index validation NOT TESTED. External human review NOT PERFORMED. Long-horizon prospective outcomes NOT MATURED. Independent scorecard audit was not freshly run in this cycle.

## Controls and next actions
- $0 spend; no credentials or additional NSE authorization requested; no restricted/chargeable data access; no live trading, broker orders or IPO applications.
- All outputs PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. Every decision NO_TRADE.
- Next: make a research-only parser correction after fetching current workflow source at exact head; preserve semantic assertions; diagnose forecast proxy timeout independently; rerun only affected bounded tests after a real code change. Retry TejHQ status/action feed next cycle. Continue preserving immutable forecasts and rights gate.
- Outcome PARTIAL. No 100% completion claim.
