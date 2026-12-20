# Scenario-based forecasting validation plan and evidence — 2026-12-20 20:45 IST

Status: PROGRAMME EXPANSION RECORDED; SCENARIO BACKTEST NOT YET EXECUTED.
Classification: PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
Decision: NO_TRADE.

## Why the evidence gates remain open

1. Historical predictive superiority: the currently inspected historical sample has negative Brier skill versus the 50% zero-return baseline at all six horizons. A new model must beat paired, chronological baselines on unseen data; passing unit tests cannot establish predictive skill.
2. Challenger superiority: the four candidate probability models have code and test coverage, but the committed challenger scorecard currently reports zero candidate forecasts with matured settlements. Its 48 comparisons are NOT TESTED.
3. Prospective short-horizon validation: the shadow ledger currently has 120 frozen forecasts, 10 settlements, and 220 GATE_AUDIT events. These are ledger events, not 120 matured challenger outcomes. The scorecard must be based only on matched, immutable, matured candidate forecast/settlement pairs.
4. Medium/long horizons: maturity and minimum independent sample requirements are not met; retain BLOCKED/NOT PROVEN.
5. External human acceptance: the independent scripts are computational recomputations, not an external human review. No independent reviewer has performed and documented acceptance.

## Scenario protocol — required, not yet claimed as completed

### A. Chronological rolling-origin scenarios
For every eligible symbol in the frozen point-in-time cohort, run one-symbol-at-a-time and pooled evaluations:
- Train on January–June information only; freeze July predictions before July outcomes; score July after maturity.
- Repeat expanding monthly origins: Jan–Mar to Apr, Jan–Apr to May, Jan–May to Jun, Jan–Jun to Jul, then roll forward.
- Repeat over multiple non-overlapping calendar periods and market regimes, with an untouched confirmatory period.
- Never tune thresholds, features, hyperparameters, calibration, or model family on the evaluation month. Inner tuning is confined to prior training/validation windows. A period used for model selection is not an untouched holdout.

### B. Scenario strata
Evaluate only where verified labels and timestamped source coverage exist:
- rising/bull, falling/bear, sideways/range-bound;
- high/low volatility and gap/shock periods;
- liquidity buckets;
- sector rotation only with verified point-in-time sector membership;
- earnings/news windows only with reliable publication timestamps;
- corporate actions only with verified total-return adjustments;
- missing, stale, or incomplete data as explicit abstention/coverage scenarios.
Unsupported strata must be NOT TESTED with a stated data limitation, not filled with inferred labels.

### C. Paired benchmarks and metrics
Pair all methods on identical forecast origins and information sets:
- zero/no-change and 50% direction baseline;
- expanding historical mean/base rate;
- buy-and-hold where relevant;
- momentum and a simple statistical baseline;
- persistence/majority-direction baseline where appropriate.

For each symbol, horizon, month, and supported regime, report sample count, coverage, abstentions, MAE, RMSE, MASE, directional and balanced accuracy, MCC, Brier, log loss, calibration/reliability, benchmark skill, date-cluster block-bootstrap confidence intervals and Holm-adjusted tests. Show per-symbol and pooled results; do not allow a pooled average to hide losing symbols. Preserve missing forecasts and exclusions in coverage accounting.

### D. Ablations and root-cause loop
Ablate feature groups, lookback lengths, retraining cadence, calibration, class imbalance, volatility scaling, missing-data treatment and cost assumptions using training/validation only. Freeze any selected configuration before confirmatory evaluation. For every failed cell classify the root cause: data coverage/rights, label or adjustment defect, leakage, feature instability, regime shift, calibration, model misspecification, sample power, or trading-cost assumptions. Change only what is justified on training data, then rerun deterministic replay, leakage tests, unit/integration tests and a fresh untouched forward period.

### E. Trading economics
Forecast accuracy and trading economics remain separate. Portfolio simulation must be chronological, include constraints, turnover, fees, slippage, applicable taxes, drawdown, volatility and risk-adjusted returns, and compare buy-and-hold. Per-forecast cost sensitivity is not a full portfolio backtest.

## Current verified engineering evidence

- CI recovery workflow: https://github.com/visvin02-tech/Market-Intel/actions/runs/50642095456
- Commit under test: 6b74c4436df1d5c57b527e29fe4fbdf0b9cb8d4e
- Barrier 1: 214 passed; exit 0.
- Barrier 2: compile=0, import=0, focused=0, full=0; 214 passed.
- Barrier 3: compile=0, import=0, tests=0, API=0.
- Final aggregator: success. This resolves the previously observed missing scikit-learn dependency in all three recovery environments; it is an engineering CI result, not a predictive-accuracy result.
- Barrier 3 diagnostics artifact SHA-256: 5e21e9dbe45e86af0d6f25886c5339b7af166d95e615c20e8105663d1134d1e1.
- Barrier 1 artifact SHA-256: eb402bd2ffbf7204923be8e28dd1099ff61faaee678404af7bbf4cdc797033da.
- Barrier 2 artifact SHA-256: f4b904653e29e767b402a45213829161271fc0c5ee4c4ba7a3e2cb67fd8c818c.
- Latest shadow latest_run.json: 2026-12-20T12:23:02.783588Z; 10 symbols, 120 forecasts, 220 gate audits, 10 settlements, 350 ledger events; ledger audit VALID; raw_market_data_persisted=false; source rights PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED.
- Challenger scorecard: candidate_forecasts_with_matured_settlements=0; predeclared family size=48; all comparisons NOT_TESTED_NO_MATURED_CANDIDATE_FORECASTS.
- TejHQ historical tournament collection remains gated because MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false. Do not flip this flag, request authorization, or bypass controls. A rights-compliant alternative source or a separately approved personal-research workflow is required before data collection.
- Deployed forecast engine remains pinned to 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636. No merge or deployment is authorized.
- All results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; no raw bars or parquet may be persisted or redistributed.

## Acceptance register

| Gate | Status | Next evidence required |
|---|---|---|
| CI recovery dependency repair | PASS | Keep exact-head CI green |
| Historical scenario matrix | NOT TESTED | Rights-compliant adjusted data and reproducible rolling-origin runs |
| Historical predictive superiority | NOT PROVEN | Untouched holdout, paired baselines, sufficient power and corrected inference |
| Challenger superiority | NOT TESTED | Matured candidate pairs, predeclared power plan and fresh confirmatory holdout |
| Prospective 1/5-session validation | PENDING / LOW POWER | Matured immutable settlements and adequate independent date clusters |
| 21/60-session validation | BLOCKED / NOT PROVEN | Matured outcomes and sufficient independent origins |
| 126/252-session validation | NOT MATURED | Continue shadow observation until maturity and adequate power |
| Regime/sector/index validation | PARTIAL / NOT TESTED | Verified timestamps, sector membership and official index data |
| Portfolio economics | NOT TESTED | Full chronological portfolio simulation with realistic costs and constraints |
| External human acceptance | NOT PERFORMED | Actual independent review and signed evidence |
| Data-rights/product clearance | NOT CLEARED | Independent exchange-level rights confirmation; never infer from public visibility |

## Residual risks and next actions

- The current scorecard implementation has no matured candidate forecast pairs; do not describe its candidate model as improved.
- The historical workflow's rights gate prevents the requested multi-stock scenario tournament from running on the current source. Do not bypass the gate.
- The deployed API's hard-coded test size remains a known defect for 21/60-session validation; propose and test a separate research-only fix, preserving minimum sample requirements.
- Continue the hourly programme through 28 December 2026. On that date, publish the actual evidence pack and leave all immature or unsupported gates BLOCKED/NOT PROVEN.
- No merge, deployment, spend, credential access, live trading, broker order, or IPO application.
