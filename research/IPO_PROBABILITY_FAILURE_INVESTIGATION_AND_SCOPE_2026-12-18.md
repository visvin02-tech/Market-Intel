# Expanded IPO probability model failure investigation and resolution plan
Date: 18 December 2026
Status: Research-only; no production deployment or IPO applications.

## 1. What is the actual error?

The board-only model is not a discriminative classifier. At the 0.50 cutoff both Main Board and SME fitted probabilities exceed 0.50, so every holdout IPO is predicted positive.

| Target | TP | FP | TN | FN | Precision | Recall | Specificity | Balanced accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Listing open > issue by 5% | 282 | 351 | 0 | 0 | 44.55% | 100% | 0% | 50% |
| Listing close > issue | 405 | 228 | 0 | 0 | 63.98% | 100% | 0% | 50% |

The raw accuracy is exactly the holdout positive rate. The model does not identify a single negative outcome. It should not be described as 44.5% or 64% predictive accuracy.

Brier:
- Open > +5%: 0.286136 vs training-global-prior 0.285948 (Brier skill -0.066%).
- Close > 0%: 0.262549 vs training-global-prior 0.260030 (Brier skill -0.969%).

The holdout-prevalence comparator uses future labels and is hindsight-only. It is diagnostic, not a deployable benchmark. Use training prior and market/segment baselines fitted only on the training period.

## 2. Confirmed structural break: SME listing-price controls

NSE circular NSE/SME/62757 introduced a +90% cap on NSE Emerge SME IPO special pre-open prices effective 4 July 2024. NSE circular NSE/CMTR/69388 dated 30 July 2025 introduced a -20% floor, effective 4 August 2025. These rules change the distribution of opening returns and truncate the target, so a model trained across old and new regimes without regime features will misstate the tail and expected gain. The +90% cap and -20% floor are exchange/platform-specific; do not apply them blindly to BSE SME or Main Board.
Official sources:
- https://nsearchives.nseindia.com/content/circulars/CMTR69388.pdf
- The 2025 official circular explicitly identifies the earlier circular as NSE/SME/62757 dated 4 July 2024; the exact 2024 archive URL is not asserted here.
- https://www.business-standard.com/markets/ipo/sme-ipo-opening-price-to-be-capped-at-90-in-pre-open-on-listing-day-nse-124070400429_1.html

## 3. Other error hypotheses and resolution experiments

### A. Target-definition mismatch
Current binary targets mix theoretical positive close with an actionable listing gain. Define separately:
- T1: listing open net of estimated costs > 0.
- T2: listing open gross return >= +5% (sensitivity at 0%, 2%, 5%, 10%).
- T3: listing close net return > 0.
- T4: listing close >= +5%.
- T5: continuous opening and closing return (robust regression/quantile estimates).
- T6: downside event, e.g. open or close <= -5%, and expected shortfall.
Never use the word accuracy without target, cutoff, horizon, denominator and confusion matrix.

### B. Prediction-time leakage
Create two distinct models and prediction clocks:
1. APPLY-TIME model: only information available when an investor must decide to apply. Do not use final subscription if it is known only at issue close.
2. CLOSE-TO-LISTING model: may use final QIB/NII/retail/total subscription, but only after the official bid-close timestamp. This is a different product and must be labelled accordingly.
3. LISTING-PREOPEN model: only if exchange pre-open indicative price/quantity data can be captured with legal rights and exact timestamp; never backfill it from actual listing open.

### C. Universe mismatch and duplicate/error risk
Three sources currently have different populations:
- Exchange-verified research cohort: 1,515 IPOs from 2020 to 6 Oct 2026 (463 Main Board, 1,052 SME), with its own documented exclusions and open data issues.
- ipodeck download page: 1,416 records as of 11 Dec (524 Mainboard, 892 SME).
- ipodeck coverage/overview: 1,429 records (533 Mainboard, 896 SME), updated 16–17 Dec.
Do not append or merge by company name. Reconcile by ISIN, exchange security ID/scrip code, normalized issuer, offer close date, listing date and issue price. Explain every unmatched row, duplicate, renamed issuer, withdrawn issue, no-trade case and REIT/InvIT/FPO treatment. ipodeck states its CSV may be reused with credit/link; credit ipodeck and preserve its source URL and retrieval timestamp. The exchange-verified GitHub source has no explicit reuse licence in its README; use for validation only pending permission and do not bundle/redistribute.

### D. Segment and exchange heterogeneity
Build separate Main Board, NSE Emerge SME and BSE SME evaluations. Do not assume identical auction rules, liquidity, price caps, investor categories, tick size, market-maker obligations or post-listing behavior. A pooled model may be tested only with segment/exchange interactions and segment-specific calibration.

### E. Feature starvation and timing
ipodeck's public dataset reports issue terms, final QIB/NII/retail/total subscription, sector, registrar, lead managers and listing outcomes. Its methodology says subscriptions are final at bidding close. It does not establish historic daily/intraday subscription snapshots. This supports a CLOSE-TO-LISTING model, not an APPLY-TIME model, until earlier snapshots are independently acquired.
Add from RHP/prospectus (point-in-time): revenue/profit/CFO trends, margins, debt, working capital, customer/supplier concentration, promoter holding and OFS/fresh split, valuation at issue, peer multiples, use of proceeds, litigation and auditor qualifications.
Add from public free sources if stable and rights-permitted: index returns/volatility, sector return, volatility regime, market breadth, issue calendar crowding, benchmark IPO pipeline. Each feature must have a timestamp before prediction cutoff.

### F. GMP / sentiment
Do not assume GMP is a clean feature. Run three nested ablations: fundamentals only; fundamentals + official subscription; fundamentals + subscription + GMP. GMP is excluded unless dated observations, source independence, coverage, rights and manipulation risk are validated. Compare its incremental out-of-time Brier/AUC and subgroup robustness. No standalone GMP trigger.

### G. Model class and calibration
Fit and compare:
- prevalence / segment / year-regime baseline;
- regularised logistic regression;
- Generalized Additive Model or monotonic spline model for interpretable non-linear effects;
- HistGradientBoosting / XGBoost or LightGBM only if free dependencies and data support it;
- calibrated ensemble only if out-of-time performance improves.
Use Platt or isotonic calibration within training folds only. Calibrator must never see the final holdout.

### H. Validation protocol
- Expanding-window walk-forward folds; no random split.
- Embargo based on issue close/listing chronology; same issuer/duplicate offerings kept in one fold.
- Final untouched 2025–26 holdout; separately report 2025 and 2026, and post-rule cohorts.
- Compare against training-period prevalence, segment prior and simple logistic benchmark.
- Metrics: ROC-AUC, PR-AUC, Brier, log loss, ECE, calibration slope/intercept, confusion matrix, precision, recall, specificity, balanced accuracy, F1, lift by probability decile, decision utility after costs, expected shortfall.
- Bootstrap confidence intervals by IPO and by listing date cluster.
- Test probability calibration and utility separately; a ranking model can have high AUC but poor calibration.
- Run feature ablations, missingness stress, outlier winsorization sensitivity, leave-one-sector/lead-manager-out, market-regime splits and SME-rule sensitivity.

## 4. Pre-registered acceptance gates
Do not loosen thresholds after seeing holdout results. Proposed gates:
- At least 5% relative Brier improvement vs the best deployable training-only baseline.
- ECE <= 0.05 and positive calibration slope; report calibration intercept.
- ROC-AUC lower 95% confidence bound > 0.55, plus PR-AUC better than prevalence.
- Positive net utility after costs and a realistic allotment model; no strategy claim based only on gross listing return.
- At least 200 holdout observations per target/segment or report insufficient sample and do not serve that segment.
- No severe performance collapse in either 2025 or 2026 and no reliance on one market regime.
- A probability is issued only with its model version, as-of timestamp, segment, cutoff, confidence interval and calibration status. Otherwise return NO PROBABILITY.

## 5. Work packages and deliverables

P0 — Data contract and cohort reconciliation:
- Acquire ipodeck CSV from its published download control; verify the downloaded bytes, schema, row count, version and attribution.
- Resolve 1,416 vs 1,429 ipodeck count difference and reconcile against 1,515 cohort.
- Build canonical IPO key and source-level audit table. Never silently deduplicate.

P1 — Historical feature store:
- Create immutable point-in-time snapshots and feature availability timestamps.
- Separate APPLY-TIME and CLOSE-TO-LISTING feature views.
- Parse public RHP/prospectus and anchor allocation docs into structured, source-linked financial features. Human review for low-confidence extraction.

P2 — Baselines and model experiments:
- Establish prevalence, segment, year and regime baselines.
- Fit logistic/GAM/tree candidates; calibration nested inside CV.
- Run ablations and feature attribution; check stability.

P3 — Error and risk analysis:
- Inspect all false positives/false negatives, especially high-confidence errors.
- Examine segment, issue size, sector, lead manager, year, SME rule, market regime and subscription buckets.
- Quantify missing-data and source disagreement effects.

P4 — Prospective shadow:
- Capture each current/future IPO at fixed timestamps (application open, day 1, day 2, final close, pre-listing if lawful).
- Freeze probability before outcome; never overwrite.
- After listing, match official exchange open/close, compute calibration and utility.
- Keep prospective shadow separate from historical backtest.

P5 — Release gate:
- Independent reproducibility, model card, dataset licence/source register, tests, drift monitor, kill switch.
- Research branch only until explicit user approval for merge/deploy.

## 7. External research that expands the solution space
A 2024 Indian IPO study (arXiv:2412.16174) assembled separate Main Board and SME cohorts, used pre-listing subscription up to the penultimate bidding day, market/macro features, issuer financials and RHP/DRHP text, and compared GLM, random forest, neural network, XGBoost, GBM and ensembles. It reports that numeric/categorical models performed better than text-embedding variants for several opening/closing direction tasks; the reported best opening AUCs were 0.903 Main Board and 0.698 SME, while best closing AUCs were 0.804 Main Board and 0.736 SME. These are study results, not MarketIntel results and not a probability-calibration proof. The study's 2023 holdout predates the later SME price-control regime and therefore cannot validate current generalisation. It does provide a testable blueprint: separate segment models, penultimate-day demand, prospectus-derived factors, macro/market context and numeric-vs-text ablation.
Source: https://arxiv.org/abs/2412.16174

The study also reinforces the need for an explicit cutoff: it uses penultimate-day subscription because subscription figures are declared after each market close and the final-day snapshot would not be available to someone deciding before the final day. MarketIntel should reproduce this as a distinct APPLICATION-TIME (penultimate-day) experiment rather than accidentally using final subscription.

## 8. Immediate conclusion
The baseline's actual classification failure is 351 false positives for the +5% opening target and 228 for positive closing return, with zero true negatives. The model is not useful for decisioning. A confirmed source of regime shift is the NSE SME pre-open price-control change; target timing, dataset population mismatch and subscription timing are further material risks. The solution is not to tune a 0.5 threshold. It is to build two point-in-time models, reconcile the data, model structural regimes, and prove out-of-time probability calibration and net decision utility.
