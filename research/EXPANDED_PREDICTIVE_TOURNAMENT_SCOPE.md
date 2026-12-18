# MarketIntel expanded predictive research tournament (pre-registration)

Status: RESEARCH-ONLY / NOT PRODUCTION / NOT A TRADE SIGNAL  
Owner: MarketIntel research programme  
Date: 2026-12-18  
Related implementation: PR #161 walk-forward return regression tournament

## Purpose and decision rule

Test whether any model-feature-target combination has a stable, economically useful out-of-sample edge on Indian equities. A model is not accepted because it wins one backtest, one stock, one regime, or one metric. The tournament must be reproducible, point-in-time valid, cost-aware, compared with simple baselines, and independently reviewed. If data rights, timestamps, sample size, or statistical evidence are inadequate, label the cell NOT TESTABLE and retain NO_TRADE.

## 1. Factor inventory

Every feature must have a precise formula, source, timestamp/availability rule, missingness policy, and leakage test. Feature groups are tested individually and in predeclared combinations; no indiscriminate feature fishing.

| Family | Candidate factors | Required source / caveat |
|---|---|---|
| Price/trend | 1/2/5/10/20/50/100/200-session returns; moving-average distance/crossovers; slope; breakout distance; trend persistence | Point-in-time OHLCV |
| Momentum/reversal | short- and medium-term momentum; 1/5-day reversal; gap reversal; RSI-like bounded momentum | Point-in-time OHLCV |
| Volatility/risk | rolling standard deviation; downside deviation; ATR/range; Parkinson/Garman-Klass where valid OHLC exists; volatility-of-volatility; drawdown | OHLCV; robust warm-up |
| Candle/range | overnight gap; close location value; high-low range; body/wick ratios; close-to-open and close-to-high/low | OHLCV; corporate-action adjusted consistently |
| Volume/liquidity | volume z-score; relative volume; turnover; volume trend; Amihud-style illiquidity only with valid traded value; zero-volume/stale-price flags | OHLCV plus traded value where licensed |
| Relative strength | stock return less broad-index return; sector-relative return; beta/correlation; residual momentum | Licensed, timestamped index/sector series; sample proxy is not an official index |
| Breadth/market state | advance-decline; % above moving averages; new highs/lows; index trend; cross-sectional dispersion; volatility breadth | Complete point-in-time universe, not survivorship-biased sample |
| Calendar/seasonality | weekday/month-end/expiry effects; holiday proximity; listing age | Exchange calendar and point-in-time listing universe |
| Fundamentals/quality | valuation, growth, profitability, leverage, cash conversion, accruals, earnings revisions, quality and balance-sheet risk | Timestamped filings / vendor rights; publication lag enforced |
| Macro/rates/FX/commodities | rates, yield curve, INR, crude, gold, inflation, liquidity, global risk proxies | Public/licensed sources with release timestamps and vintage data |
| Events/corporate actions | results, guidance, dividends, splits, bonus, rights, buybacks, pledges, governance and material disclosures | Exchange/company filings; event timestamp; no look-ahead |
| Sentiment/flows | FII/DII, delivery, options positioning, news tone, analyst revisions | Only lawful, timestamped, independently verifiable sources; no scraped/paywalled feeds |

Initial executable data scope is limited to the pinned TejHQ personal-research dataset and the pinned deployed OHLCV feature engine. Families requiring unavailable or uncleared sources must be marked NOT_TESTABLE, not proxied silently.

## 2. Model families to evaluate

### Already implemented in PR #161
- OLS, Ridge, Lasso, Elastic Net, Huber
- Random Forest, Extra Trees, Histogram Gradient Boosting
- Baselines: zero return, expanding mean, momentum-conditioned mean
- Targets: forward 1/5/21-session returns
- Features: deployed technical feature set; technical plus sample-derived market context

### Next candidate families (only when dependencies, data and sample size permit)
- Linear/statistical: robust regression variants, quantile regression, Bayesian/ridge shrinkage, PCA + linear model
- Classification/probability: logistic regression, calibrated logistic, Linear/Quadratic Discriminant Analysis, Gaussian Naive Bayes, SVM, k-nearest neighbours, Random Forest classifier, Extra Trees classifier, HistGradientBoosting classifier, shallow MLP
- Nonlinear/boosting: Gradient Boosting, HistGradientBoosting, XGBoost/LightGBM/CatBoost only as optional free open-source dependencies and only if the CI environment can pin and reproduce them
- Time-series: AR/ARIMA, exponential smoothing/ETS, autoregressive volatility/GARCH-family, state-space/Kalman, VAR only where multivariate sample size is adequate
- Regime-aware: predeclared volatility/trend state rules, hidden Markov/regime-switching only with adequate observations and stable estimation
- Ensembles: equal-weight, rank aggregation, probability averaging, and validation-only stacking; stacking meta-model must be trained strictly inside each training fold

Do not use deep sequence models (LSTM/GRU/Transformer) by default on a small daily sample. They are eligible only if the effective point-in-time sample is large enough, baselines are beaten in nested walk-forward tests, and compute/reproducibility remain free. Complexity is not evidence of edge.

## 3. Targets and horizons

Test separately:
- Direction: positive/negative return and, separately, return exceeding a predeclared cost/risk threshold
- Magnitude: forward arithmetic/log return
- Risk: realized volatility, downside volatility, drawdown/tail-loss proxy
- Cross-sectional ranking: next-period relative return/rank, only with a complete point-in-time universe

Horizons: 1, 2, 5, 10, 21 and 63 sessions where the data history supports them. Overlapping labels require purging/embargo or non-overlapping forecast origins. Do not compare horizons as if observations were independent.

## 4. Regime and robustness slices

Predeclare and report (with minimum sample thresholds):
- Market trend: rising, falling, range-bound
- Volatility: low, medium, high using training-only rolling quantiles
- Liquidity: liquid/less-liquid using point-in-time traded value
- Stock size and sector, only with valid point-in-time classifications
- Event/non-event windows; earnings and corporate-action windows
- Calendar periods and rolling subperiods
- Bull/bear/sideways regimes defined without future data

Regime boundaries must be estimated on training data only. Report all eligible slices, including failures; never select only favourable slices.

## 5. Validation and statistical controls

1. Freeze cohort, source revision, feature formulas, targets, model grids, and test families before scoring.
2. Chronological nested walk-forward evaluation; expanding training windows; fold-local preprocessing, feature selection, calibration and tuning.
3. Purge overlapping target windows and apply embargo where needed. No random train/test split for time series.
4. Keep a genuinely untouched final holdout. The already inspected 2022+ sample is exploratory and cannot be relabelled as untouched.
5. Compare every candidate with naive, zero-return, expanding mean, momentum, and relevant market/index baselines.
6. Report MAE, RMSE, out-of-sample R-squared, directional accuracy, balanced accuracy, Brier score, log loss, calibration, rank IC/Spearman IC, and coverage as appropriate to target type.
7. Use paired date-cluster/block bootstrap confidence intervals; test the paired loss difference against zero; correct the full declared hypothesis family (Holm or a justified FDR method). Report effect sizes and confidence intervals, not p-values alone.
8. Account for multiple testing, hyperparameter search and model selection. Any model selected on validation data must be re-evaluated on the untouched holdout once.
9. Run ablations and negative controls: shuffled labels, lagged/random features, time-shifted features, no-signal synthetic data, and leakage probes. A pipeline that appears profitable on negative controls fails.
10. Independently reproduce the selected scorecard from immutable inputs and code hashes.

## 6. Economic and portfolio validation

For eligible signals, simulate only after predictive tests pass:
- Brokerage, STT, exchange charges, GST, stamp duty, SEBI charges, slippage, spread and market impact assumptions; show sensitivity bands and source each assumption.
- Turnover, capacity/liquidity constraints, position sizing, exposure limits, concentration, sector neutrality where relevant.
- CAGR, volatility, Sharpe/Sortino, max drawdown, Calmar, hit rate, payoff ratio, tail loss, turnover and benchmark-relative returns.
- Long-only and realistic cash/no-position treatment; no look-ahead fills; next tradable price assumptions.
- Compare against buy-and-hold, index, equal-weight and simple rule baselines.
- Walk-forward paper/shadow tracking after historical validation; log every eligible signal, rejected signal, timestamp, price availability and subsequent outcome.

## 7. Data-rights and integrity gates

- No paid data/API, subscription, paid trial or paid model endpoint.
- TejHQ data: private personal research/backtesting/shadow only; exchange rights are unconfirmed. Do not redistribute raw bars, include them in public artifacts, or use them for a multi-user/commercial product. Publish derived metrics only.
- No automated scraping of NSE/BSE websites or bypassing access controls/terms. No NSE credentials are assumed.
- No source is considered point-in-time merely because a historical row has a date. Verify when the data was actually published/available.
- Corporate actions, survivorship, delistings, symbol changes, missing sessions, stale prices and timezone handling must be audited.
- Fundamentals, macro, sector/index, news and flow families stay NOT_TESTABLE until a lawful source, historical vintages and publication timestamps are established.

## 8. Acceptance gates

A candidate can advance only if all are true:
- Data and point-in-time gates pass.
- Positive net-of-cost effect versus relevant baselines on untouched data.
- Confidence interval and multiplicity-adjusted inference support a non-zero improvement.
- Results are not concentrated in one stock, sector, short period or one regime.
- Negative controls pass; no material leakage or survivorship issue.
- Independent rerun reproduces the result.
- Prospective shadow evidence is consistent with historical evidence.

Otherwise label FAILED, INCONCLUSIVE or NOT_TESTABLE, and preserve NO_TRADE. Passing historical tests is not permission for live execution.

## Current status

The eight-model regression tournament in PR #161 is the first executable expansion, not the full scope above. Its Actions run is in progress. No results are claimed yet. The existing classifier ablation showed no predictive superiority; it remains a negative result and must not be overwritten by later exploratory wins.
