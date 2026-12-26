# MarketIntel Predictive + Economic Engineering Blueprint

**Status:** Research specification; not production approval  
**Created:** 2026-12-21  
**Budget:** $0; public/free resources only  
**Operating mode:** Research and shadow only; no broker orders, IPO applications or automated execution  
**Decision safety:** NO_TRADE unless every relevant evidence, model, economics and risk gate passes

## 1. Objective and engineering principle

MarketIntel must become a predictive and suggestive decision system. It must estimate distributions of future outcomes, quantify uncertainty, and translate those estimates into a decision only when the estimated economic advantage survives realistic costs and risk constraints.

A successful HTTP response, unit test, historical positive return, high raw accuracy, or complete feature checklist is not evidence of predictive edge. Engineering readiness, statistical predictive validity, economic value and operational readiness are separate acceptance dimensions.

The system must be allowed to say DATA_REQUIRED, RESEARCH_REQUIRED, WAIT, AVOID or NO_TRADE. It must never fabricate probabilities, prices, targets, stops, evidence verification or model confidence to avoid abstaining.

## 2. One external decision contract; specialist internal modules

Expose one stable facade, proposed as `POST /api/v1/analyse`, with read-only `GET /api/v1/status` and `GET /api/v1/validation`. Keep specialist engines internal or separately testable.

Supported asset classes:
- STOCK, ETF and INDEX: market-data, fundamentals, sector/regime, event and risk pipeline.
- IPO: local public-document-first underwriting path using DRHP/RHP, addenda, audited financials, credit rating and regulatory/exchange disclosures. Do not require live price feed for pre-listing fundamental underwriting. Demand/listing setup is a separate time-dependent gate.

The API must not accept caller-supplied booleans such as `verified=true`, arbitrary probabilities, fabricated model metrics or caller-selected evidence authority as proof. It resolves evidence and model state from registered internal sources and immutable records.

Common response fields:
- request_id, instrument, asset_class, horizon, as_of, generated_at
- prediction: direction distribution, expected return distribution, volatility/risk distribution, prediction interval, calibration status, model/version and input hash
- suggestion: BUY / SELL / HOLD / WAIT / AVOID / NO_TRADE, action horizon, conditional entry/exit/risk levels only when justified, sizing ceiling, invalidation conditions
- economics: gross and net expected return, all-in cost estimate, downside, expected shortfall, break-even probability, scenario utility
- evidence: source IDs, authority, timestamps, freshness, independence groups, conflicts, coverage and rights status
- validation: sample size/effective sample size, benchmark skill, confidence interval, calibration and acceptance state
- abstention: exact gate code(s), missing evidence and next condition required

Probabilities and price levels are null/UNRATED until the relevant model is independently calibrated and input data supports them.

## 3. Data and point-in-time integrity

Build a canonical instrument/time-series layer with:
- exchange symbol/security ID mapping, symbol changes, suspensions and delistings;
- timestamp timezone, exchange session, publication time and ingestion time;
- raw versus adjusted price distinction, verified corporate actions and total-return handling;
- OHLCV validation, duplicate/gap detection, stale-source detection and outlier quarantine;
- point-in-time universe membership and survivorship/delisting treatment;
- fundamentals with filing publication timestamp, fiscal period, restatement/version and page-level provenance;
- sector/index membership as-of each date, never current labels backfilled into history;
- immutable source manifest, data hash, terms/licence revision and permitted-use scope.

No automated source may be used merely because it is publicly viewable. Do not bypass NSE/BSE permissions, undocumented endpoints, rate limits or source terms. TejHQ-derived outputs remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED while rights are unconfirmed; do not redistribute or place raw data in the repository/artifacts. If a source is not rights-cleared for the intended deployment, it cannot power the online product.

## 4. Statistical prediction engineering

### 4.1 Forecast targets

Pre-register targets separately by asset class and horizon:
- direction and probability of positive net return;
- forward total return distribution;
- volatility and downside/maximum adverse excursion;
- probability of breaching a risk threshold;
- benchmark-relative return;
- IPO listing outcome and downside/upside scenarios, with explicit outcome definitions.

Do not collapse direction accuracy, return error and trading profitability into one score.

### 4.2 Model families and challenger discipline

Use simple, interpretable baselines before complex models:
- zero/no-change and expanding historical base rate;
- buy-and-hold where appropriate;
- momentum/trend and simple statistical time-series baselines;
- regularised linear/logistic models;
- tree/boosting challengers only where data volume and stability justify them;
- volatility/regime models as risk overlays, not magical directional predictors;
- fundamental valuation/cash-flow model for longer horizons;
- event and catalyst models only when point-in-time event timestamps exist.

Use an ensemble only if out-of-sample combination weights are fitted inside training folds. No model receives a permanent place because it wins one holdout. Preserve champion/challenger lineage, code hash, training window, feature schema and model card.

### 4.3 Leakage-resistant evaluation

- Chronological expanding or rolling walk-forward evaluation.
- Purge overlapping target windows and apply an embargo appropriate to the horizon.
- Fit scalers, feature selection, imputation, calibration and hyperparameters inside training/inner-validation folds only.
- Freeze one untouched confirmatory period before final scoring.
- Keep universe membership, corporate actions and fundamentals point-in-time.
- Pair all benchmarks on identical forecast origins and eligible coverage.
- Use date-cluster or block bootstrap intervals; correct predeclared multiple comparisons (e.g. Holm).
- Report per-symbol, per-horizon, per-month, sector and regime slices, with all abstentions, exclusions and missing cells visible.
- Run deterministic replay and independent metric recomputation without importing the production model/evaluator.

### 4.4 Required metrics

Classification: directional accuracy %, balanced accuracy, per-class precision/recall, MCC, ROC-AUC when defined, Brier score, log loss, calibration curve/ECE and confidence intervals.

Regression: MAE, RMSE, MASE, median absolute error, prediction-interval coverage and interval width.

Skill: paired difference versus each baseline, confidence interval, effective sample size and multiple-testing-adjusted inference.

Never call a return forecast "accuracy %" without a predeclared error band. Always show numerator/denominator, coverage, abstentions, sample power and the same metrics for baselines.

Calibration must be tested globally and by horizon/regime. If calibration degrades, model confidence is downgraded and recommendation thresholds tighten or abstain.

## 5. Financial economics and recommendation engine

A prediction becomes a suggestion only after the economic decision layer evaluates it.

For each candidate action, calculate:
- expected gross return and full return distribution;
- brokerage (if any), exchange transaction charges, STT, GST, stamp duty, SEBI charges, spread, slippage and market impact as applicable to instrument, venue and holding period;
- funding/carry, liquidity constraints and opportunity cost;
- expected net return and break-even probability;
- downside quantiles, expected shortfall/CVaR, gap risk and drawdown contribution;
- turnover, capacity and concentration impact.

Cost assumptions must be versioned, instrument-specific and stress-tested. Do not hard-code one flat basis-point deduction as a universal cost model. If the exact applicable charge cannot be established, use a conservative disclosed range or abstain.

Decision rule:
1. Validate evidence and input freshness.
2. Require model acceptance for this asset class/horizon/regime.
3. Calculate calibrated outcome distribution and uncertainty.
4. Calculate net expected utility after realistic costs.
5. Apply portfolio, liquidity, drawdown and concentration limits.
6. Compare action against WAIT/HOLD/alternative opportunity.
7. Recommend only if the lower confidence bound of incremental net utility clears the pre-registered hurdle and tail risk is within limits; otherwise WAIT/NO_TRADE.

Position sizing must be risk-budget based, volatility scaled and capped. Fractional Kelly may be researched as an upper-bound diagnostic only; apply conservative caps and never use raw Kelly sizing from uncalibrated probabilities. Stops and targets must be conditional on verified market data and tested execution assumptions, not arbitrary chart labels.

## 6. Regime, scenario and stress engineering

Build explicit regime labels from point-in-time data, with labels determined without future information:
- rising, falling, sideways and high-volatility markets;
- volatility expansion/contraction;
- liquidity deterioration and gaps;
- sector rotation and index divergence;
- event/earnings windows;
- macro shock and correlation breakdown;
- missing, delayed, conflicting and corrupted feeds.

Evaluate model skill and economic performance separately within each supported regime. If the regime classifier is uncertain or out of distribution, reduce confidence or abstain. Stress scenarios should include severe but plausible price gaps, spread widening, slippage spikes, halts, limit moves, stale data and unavailable upstream services.

## 7. Portfolio-level economics

Single-trade expectancy is not enough. Build a chronological portfolio simulator with:
- capital and cash constraints;
- maximum position, sector and correlated exposure;
- overlapping signals and capital competition;
- turnover, slippage, fees and taxes;
- liquidity/participation caps and partial fills;
- drawdown stops, daily/weekly loss limits and gap risk;
- benchmark portfolios and cash alternative.

Report CAGR/total return, volatility, Sharpe/Sortino with caveats, maximum drawdown, Calmar, turnover, exposure, hit rate, profit factor, tail loss and capacity. Compare against buy-and-hold and appropriate investable benchmarks. Avoid relying on Sharpe alone or assuming independent daily returns.

## 8. IPO underwriting and listing economics

Keep pre-listing issuer quality separate from listing-trade setup.

Issuer underwriting from local public documents:
- business model, addressable market and competitive position;
- audited revenue, EBITDA, PAT, cash conversion, working capital, debt and cash flow;
- quality and consistency of earnings, auditor qualifications and restatements;
- promoter, related parties, litigation, governance and concentration;
- use of proceeds, OFS versus fresh issue, dilution and post-issue capital;
- valuation against comparable listed peers and downside valuation;
- customer/supplier concentration, raw-material/currency exposure and cyclicality.

Listing decision:
- issue price and valuation, subscription/QIB demand only when verified, anchor and allocation data where officially available;
- unofficial GMP is sentiment context only, never a verified probability or valuation input;
- listing liquidity, lock-ins, free float, market regime and downside scenarios.

Output UNDERWRITE / WAIT / AVOID / RESEARCH_REQUIRED with cited page-level evidence and confidence. A pre-open candidate is not an application recommendation. No IPO application submission.

## 9. Production reliability and online readiness

The online system must fail safely when any dependency is degraded:
- source registry, allowlists, HTTPS, DNS/IP validation and bounded timeouts;
- retries with backoff only for transient errors; circuit breakers and bulkheads;
- strict response content-type/schema validation; HTML error pages must not be parsed as JSON;
- idempotent ingestion, deduplication, replay and dead-letter/quarantine path;
- rate limiting, authentication, least privilege and audit logging;
- database migrations, backups/restore drills, connection pooling and same-region latency checks;
- health versus readiness versus liveness endpoints must be distinct;
- model/data version pinning and rollback;
- graceful degradation with clear stale/unavailable status;
- monitoring for data drift, feature drift, calibration drift, performance drift and service latency.

A green health endpoint does not mean model-ready. Readiness must enumerate source, persistence, evidence, calibration, model, economics and risk gates independently.

## 10. Test matrix required before public online release

1. Unit: feature math, costs, tax/fee calculations, probability invariants, sizing and risk.
2. Property-based: chronological ordering, OHLC invariants, probability sums, non-negative costs, bounded sizing and no future timestamps.
3. Data contracts: every source schema, nulls, duplicates, gaps, restatements, symbol changes and corporate actions.
4. Adversarial: stale data, contradictory sources, malformed JSON/HTML, oversized files, poisoned URLs, DNS rebinding, prompt/instruction injection in filings and hostile PDFs.
5. Statistical: leakage tests, walk-forward, purging, embargo, untouched holdout, calibration, bootstrap, multiple testing and baseline pairing.
6. Economic: fee schedules, spread/slippage sensitivity, market impact, low liquidity, gap risk, turnover and portfolio constraints.
7. Integration: SQLite and PostgreSQL, migrations, restart persistence, idempotent replay, auth/OIDC and audit trails.
8. Resilience: upstream 429/500/502/503, timeouts, cold starts, DB outage, queue backlog, rate-limit exhaustion and recovery.
9. End-to-end: source -> features -> forecast -> economics -> risk -> suggestion -> immutable audit event.
10. Shadow: freeze every forecast before outcome, settle only after maturity with corporate-action verification, and never rewrite a prediction.

## 11. Release gates (all independently evidenced)

- G0 Rights: each data source is cleared for the exact intended use and distribution.
- G1 Data: point-in-time completeness, lineage and action adjustments pass.
- G2 Statistical: model beats predeclared baselines on untouched data with adequate power and uncertainty bounds.
- G3 Calibration: probability calibration and interval coverage meet predeclared acceptance tolerances.
- G4 Economics: incremental net utility remains positive after realistic costs and stress tests; portfolio risk limits pass.
- G5 Robustness: performance is not dependent on one symbol, one month or one market regime.
- G6 API/security: schemas, auth, rate limits, hostile input and failure behaviour pass.
- G7 Operations: database durability, backup/restore, monitoring, rollback and latency SLOs pass.
- G8 Shadow: prospective evidence supports the exact deployed model version and decision policy.

Any failed or untested gate means no production recommendation capability for that scope. A scope may be released in research-only mode, but must be labelled accurately. Long horizons remain blocked until outcomes mature.

## 12. Known defects/gaps to fix first

- Existing historical engine uses a deterministic technical score, not calibrated probabilities; caller-supplied OHLCV is not authenticated.
- Existing historical evaluator's overlapping holding periods require purging/embargo and stronger dependence-aware inference.
- Existing forecast proxy's upstream health can fail with 502; response handling must distinguish HTML/non-JSON upstream errors.
- Latest acceptance run showed forecast health 502 from upstream; production acceptance failed at the forecast-engine health route.
- Main-branch deployed service and research branch are different revisions; never describe a research change as deployed.
- Prior research records show historical tournament data collection skipped at the rights gate; predictive superiority remains NOT PROVEN.
- The 21/60-session deployed forecast validation test-size defect remains recorded; do not lower minimum evidence thresholds to force a pass.

## 13. Implementation sequence

Phase A — Contract and safety: define canonical prediction/decision schemas, evidence registry, abstention codes and readiness matrix.

Phase B — Data and reproducibility: point-in-time data contracts, source-rights manifest, canonical identifiers, corporate-action handling and immutable input hashes.

Phase C — Statistical engine: horizon-specific targets, leakage-resistant walk-forward runner, benchmark suite, calibration, uncertainty and independent audit.

Phase D — Economic engine: instrument-specific costs, net utility, risk sizing, tail-risk and portfolio simulator.

Phase E — Specialist intelligence: regime/sector, fundamental valuation, event/catalyst and IPO underwriting modules.

Phase F — Integration: unified API facade, model registry, validation ledger, audit trail and stable output schema.

Phase G — Online qualification: adversarial/resilience tests, database restore, monitoring, rollback and prospective shadow evidence.

No merge, production deployment, spending, restricted data use or trading execution is authorized by this research specification.
