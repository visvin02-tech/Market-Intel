# IPO listing-gain probability model — evidence and validation status
As of: 18 December 2026
Status: RESEARCH ONLY — probability model NOT CALIBRATED — no application decisions

## Why V1 was a gated underwriting scorecard
The original pre-listing module accepted analyst-entered 0–5 factor scores and checked evidence coverage, source diversity, critical gaps and capital eligibility. Its composite score was an underwriting completeness/quality score, not a statistical estimate of a listing outcome. It had no fitted coefficients, point-in-time training matrix, outcome labels, calibration method, chronological holdout, or probability diagnostics. Calling that score a listing-gain probability would be statistically invalid.

## Outcome data acquired and tested
Source: public repository `bebhuvan/ipo-performance-verification`, file `data/verified/ipo_cohort_verified.csv`. The source README reports 1,515 NSE/BSE Main Board and SME IPOs listed 2020-01-01 through 2026-10-06, with listing-day open/close checked against exchange bhavcopies. It reports 463 Main Board and 1,052 SME records. Source methodology excludes REITs, InvITs and follow-ons; the source has documented universe-completeness limitations. We used the public file for this research test only, credited the source, and did not copy the third-party data into MarketIntel. The repository does not declare an explicit data licence in its README, so redistribution or persistent bundling is withheld pending permission/licence confirmation.

Source reference: https://github.com/bebhuvan/ipo-performance-verification
Source README: https://github.com/bebhuvan/ipo-performance-verification/blob/main/README.md

## Target definitions
Two distinct targets are evaluated and must not be conflated:
1. Actionable opening gain: listing-day open > 1.05 × issue price (a 5% gross buffer; costs/taxes are not included).
2. Positive closing return: listing-day close > issue price.
The source dataset supplies both listing open and close. This research baseline uses only board type as a pre-listing predictor. It does not use listing open/close, listing-day returns or post-listing data as features.

## Chronological experiment
Training: 2020-01-01 through 2024-12-31.
Untouched holdout: 2025-01-01 through 2026-10-06.
Model: Beta(1,1)-smoothed historical positive-outcome rate by board type. This is a baseline, not the final model.
Classification cutoff: p >= 0.50.
Metrics: accuracy, Brier score, log loss and 10-bin expected calibration error (ECE). Brier is compared with a constant holdout-prevalence baseline. This baseline is not deployable unless it beats that benchmark and meets ECE <= 0.05.

### Results
| Target | Train n | Train positive rate | Holdout n | Holdout positive rate | Holdout accuracy | Brier | Train-global-prior Brier | Holdout-prevalence Brier | Log loss |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open > +5% | 879 | 64.3% | 633 | 44.5% | 44.5% | 0.2861 | 0.2859 | 0.2858 | 0.7681 |
| Close > 0% | 882 | 81.2% | 633 | 64.0% | 64.0% | 0.2625 | 0.2600 | 0.2600 | 0.7452 |

Board-specific training priors:
- Open > +5%: Main Board 63.7%; SME 64.4%.
- Close > 0%: Main Board 75.7%; SME 83.4%.

The model predicts above 50% for both boards, so it predicts every holdout IPO as positive. Its accuracy therefore equals the holdout positive rate, not a demonstrated edge. Its Brier score is also worse than the deployable training-global-prior comparator for both targets (0.2859 vs 0.2861 for open > +5%; 0.2600 vs 0.2625 for close > 0%). It is slightly worse than the holdout-prevalence comparator as well. The training positive rate also materially overstates the holdout rate. This is direct evidence of regime shift and poor transportability.

## Actual classification error benchmark
At the 0.50 classification cutoff, both board-specific baseline probabilities are above 0.50. Therefore the model predicts every holdout IPO as positive.

| Target | TP | FP | TN | FN | Precision | Recall | Specificity | Balanced accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open > +5% | 282 | 351 | 0 | 0 | 44.55% | 100% | 0% | 50% |
| Close > 0% | 405 | 228 | 0 | 0 | 63.98% | 100% | 0% | 50% |

Thus the apparent accuracy is not skill: the model has zero ability to identify negative outcomes. The open target generates 351 false positives; the close target generates 228 false positives. F1 is 61.64% and 78.03% respectively, but those figures conceal zero specificity, so balanced accuracy and the confusion matrix are essential. Ten-bin ECE is approximately 0.1966 for open > +5% and 0.1697 for close > 0%, far above the 0.05 calibration gate.

Benchmark correction: the holdout-prevalence Brier (0.2858 / 0.2600) is a hindsight-only oracle because it uses the future holdout outcome rate. It must not be presented as a deployable comparator. The correct pre-decision benchmark is the training-global prior: 0.2859 for open > +5% and 0.2600 for close > 0%. The board-only model is marginally worse than these training priors (Brier skill approximately -0.066% and -0.969%). The earlier report compared against the hindsight oracle too prominently; this section corrects that interpretation.

## Conclusive status
- Outcome dataset acquired: YES (1,515 rows; source-defined universe, not independently re-audited in this run).
- Chronological holdout executed: YES (633 holdout IPOs).
- Leakage controls for the simple baseline: YES (board type only; labels use listing prices).
- Calibrated predictive edge: NOT PROVEN.
- Probability inference for live IPOs: BLOCKED / NO-GO.
- Accuracy headline: 44.5% for the actionable open >5% target and 64.0% for positive close target, but these are not useful predictive accuracies because the model predicts every test IPO positive. Do not present these as model skill.
- Current IPO cohort probabilities: WITHHELD. No honest per-IPO probability can be emitted from this failed baseline.

## Additional rights-permitted feature-data source located
A stronger candidate training source was located during the follow-up search: ipodeck's downloadable Indian IPO CSV. Its download page states that the data may be reused with credit and a link. The schema includes segment, bid open/close dates, issue price and band, lot, issue size, final QIB/NII/retail/total subscription, listing-day open/close, sector, registrar and lead managers. The data-coverage page reports 533 Main Board and 896 SME IPOs, with official exchange bhavcopy listing prices and final subscription data sourced from exchange bid records. Methodology explains how issue and listing prices are selected. Sources:
- https://ipodeck.com/download/
- https://ipodeck.com/data-coverage/
- https://ipodeck.com/methodology/

Important limitation: the download page's indexed snapshot was 1,416 rows as of 11 Dec 2026, while the site overview/data-coverage pages show 1,429 rows updated 16–17 Dec. These versions must be reconciled on download. The site says final-day subscription; it does not establish that historic intraday subscription snapshots are available. Final subscription is known only when bidding closes, so it cannot be treated as a feature for an earlier application cutoff. Use it only for a clearly labelled post-close / pre-listing model unless timestamped daily snapshots are acquired.

The CSV's exact download URL was not exposed by the accessible page response in this run, so the file bytes were not imported or used in the above holdout experiment. No URL was guessed. This is now the preferred next dataset to acquire under its stated reuse permission, with attribution. The 1,515-row GitHub outcomes file remains the source for the completed independent outcome-only diagnostic and is not bundled.

## Why the full model cannot yet be fitted honestly
The 1,515-row outcome file does not contain matched pre-listing predictors. A separate rights-permitted ipodeck dataset has now been located and exposes issue size, final category subscription, sector and listing outcomes, but its CSV bytes were not available for ingestion in this run and it does not establish historic intraday snapshots or the full RHP financial/governance feature set. It can support a post-close/pre-listing model once downloaded and timestamp semantics are checked. For an application-time model, daily subscription snapshots and point-in-time RHP/valuation/market-regime features are still required. A separate public GitHub project reports a richer 720-IPO feature set and another reports a 319-IPO calibrated model, but neither was adopted as a MarketIntel training source: explicit data reuse licence and point-in-time raw data provenance were not established in this run. Reported metrics from third-party projects are not independent validation of MarketIntel.

GMP is excluded from the core model. It is unofficial, has source/timestamp/coverage issues, and the current regulatory environment requires particular caution around dissemination by regulated intermediaries. It may be evaluated as a separately governed experimental feature only after legal/source review and a complete timestamped historical snapshot dataset is acquired.

## Required model V2 design
1. Build a point-in-time feature store. Every value needs source URL, source class, publication/observation timestamp, cutoff timestamp, raw value, transformation, missingness flag and immutable snapshot hash.
2. Use only data available at the decision timestamp (for example, 30 minutes before issue close). No post-close or listing-day values may enter features.
3. Keep targets separate: P(open >= +5%); P(open > issue); P(close > issue); expected listing return; and downside-tail probability.
4. Compare regularised logistic regression, gradient-boosted trees and a simple base-rate benchmark. Use expanding-window walk-forward CV with embargo/gap and a final untouched 2025–26 holdout.
5. Calibrate using Platt or isotonic only inside each training fold. Report ROC-AUC, PR-AUC, Brier, log loss, ECE, calibration slope/intercept, precision/recall, confusion matrix, lift by probability decile and confidence intervals.
6. Test Main Board and SME separately; do not pool InvITs/REITs with operating-company IPOs. Evaluate market-regime drift and missing-data robustness.
7. Pre-register minimum pass criteria: holdout Brier improvement of at least 5% over prevalence baseline; ECE <= 0.05; positive calibration slope; ROC-AUC confidence interval lower bound > 0.55; at least 200 holdout observations per target/segment or explicit insufficient-sample status; stable performance across at least two chronological folds. If criteria fail, return NO PROBABILITY / NO APPLY.
8. Only after this, fit and expose per-IPO probabilities with uncertainty intervals. Probability is not the same as allotment chance or expected rupee return.

## Files added
- `research/ipo_probability_validation.py`: reproducible CSV-based temporal baseline and diagnostics.
- `tests/test_ipo_probability_validation.py`: deterministic tests for smoothing, metrics and fail-closed behavior.

No production route, Render deployment, live application or broker action was changed.
