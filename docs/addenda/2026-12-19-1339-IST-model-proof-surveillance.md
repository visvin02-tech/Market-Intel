# 2026-12-19 13:39 IST — hourly model-proof evidence review

## Repository and CI
- PR #155: OPEN, UNMERGED; head `54e4cc8c8d4d238f01df14dfbcca67fd60ed9ffa`; base/main `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Exact-head pull_request workflows: 5 PASS / 2 FAIL. Runs: production acceptance 50458864725 (FAIL); historical tournament 50458864674 (success with collection skipped); model-proof tests 50458864646 (success); forecast smoke 50458864719 (FAIL); three-barrier 50458864643 (success); IPO route 50458864642 (success); IPO V2 50458864685 (success).
- Production job 155693564420 failed on /api/forecast-engine/health: HTTP 502 FORECAST_ENGINE_UPSTREAM_ERROR, upstream 502 with Render HTML body; this is upstream forecast-service unavailability, not the prior generic JSON parser issue alone.
- Forecast job 155693564280 failed in request(): json.loads on an empty/non-JSON response, JSONDecodeError at line 1 column 1. Fix must preserve status/content-type/body diagnostics and all semantic assertions. No code patch or blind rerun performed.
- Tournament job 155693564476 passed tests and rights check; external collection/strict holdout step was SKIPPED because MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false. Artifact 17298445770, 816 bytes, SHA-256 13791ffb2eb7765aa4e6659a1382473fa746c826926e96a48e1ad9f8ac91626d. This is a gate artifact, not a backtest result.

## Live deployment identity
- Render latest listed deployments: research endpoint commit 1205f3dc69629eb9095812a8f9da2e5f853024ce; forecast engine 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636; main app 8cb3cd113dd94df99a8ac8cf12649f8c6135974d. Forecast engine remains pinned to required deployed SHA. No secrets/environment values accessed; no deployment/config changes.

## Shadow ledger and new diagnostic
- `latest_run.json` remains dated 2026-12-16: 60 forecasts, 160 gate audits, 220 events, zero settlements; stored ledger audit VALID; raw_market_data_persisted=false; source rights PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED. Blob SHA 9eea92aa4c0399a0b6378390a1f0d852a0ffd668.
- Ledger tail includes 252-session AXISBANK GATE_AUDIT with reconstructed input hash matching original source hash. Official deployed engine reports NOT_SUPPORTED_BY_DEPLOYED_ENGINE. Candidate metrics: 10 OOS forecasts, 2 folds, ROC-AUC 0.04, Brier 0.34565 (n=9), return MAE 0.34867 vs zero-baseline MAE 0.29120, R² -0.4179. Simplified strategy: 3 trades, compounded -80.22%, max drawdown -80.22%, vs same-origin buy-and-hold -27.87%, win rate after cost 0%. LOW_POWER_NOT_PROVEN; input source/corporate-action adjustment not independently authenticated; simplified simulation excludes impact, taxes, liquidity, borrow and portfolio constraints. Research diagnostic only; no trading.
- TejHQ status URL could not be retrieved via this run's web access (open returned inaccessible). Latest recorded date remains 16 Dec; no trigger or settlement. No action-feed failure interpreted as no corporate action.
- Independent audit scripts inspected: `independent_shadow_ledger_audit.py` recomputes event hashes/append-only relationships only; `independent_model_proof_audit.py` recomputes metrics/chronology without importing model_proof.py or forecast engine. Neither is an external human review. Scripts were not executed in this run.

## Source rights and macro alternative
- TejHQ data terms page reports revision 2026-11-26: personal research/backtesting/private dashboards allowed; raw-data redistribution prohibited; MIT covers code only; TejHQ holds no NSE/BSE/NSE Indices licence, leaving exchange-level rights unconfirmed. https://tejhq.dev/data-terms
- RBI April 2026 Handbook confirms extended historical series downloadable via DBIE, with frequency and methodological notes; exact series release vintage/revision metadata must be captured before use. https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=24094 ; DBIE https://data.rbi.org.in
- No data ingested and no credentials requested.

## Acceptance and next actions
- Engineering CI: 5/7 PASS; 2 failures above. Historical framework tests pass; historical strict holdout BLOCKED by explicit rights gate; shadow freshness BLOCKED; sector/index and full portfolio economics NOT TESTED; statistical superiority NOT PROVEN; external human review NOT PERFORMED; 126/252 prospective outcomes NOT MATURED.
- Next: diagnose forecast service 502 at service logs/health without secrets; fix JSON-safe HTTP diagnostics in research-only smoke workflows after locating their authoritative source; bounded rerun only after code change. Retry TejHQ status/action feed next cycle. Do not merge/deploy, request authorization, spend, bypass rights, or trade.
- Classification: PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0. Every decision NO_TRADE.
