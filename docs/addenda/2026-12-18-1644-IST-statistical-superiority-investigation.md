# 2026-12-18 16:44 IST — Statistical-superiority investigation and challenger protocol

## Scope and safety

Research-only diagnostic of historical tournament run 41. No model code, deployed service, credentials, secrets, data rights, trading controls or production configuration changed. No merge or deployment. All source use remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; TejHQ exchange-level rights remain unconfirmed. $0 spend. Every decision remains NO_TRADE.

## Evidence base

- Historical workflow run 50265988758, job 155036013822: SUCCESS.
- Research tournament commit: 6b6aaee9cff90d07426500d2efcc8dff7ded7619.
- Exact deployed forecast engine commit: 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636.
- Exact TejHQ dataset revision: 261894de7299e026e4366ea51e5c622ceedaea62.
- Manifest hash: 2f83eccfbe7f0c900c401093683837057510b38e9f934887636827bb49559893.
- Derived-only artifact: https://github.com/visvin02-tech/Market-Intel/actions/runs/50265988758/artifacts/17213228044
- ZIP SHA-256: d6193cb66dc571a54ed1beaf90eac2c122bb00dc593e6a1d7befa104c8e81278.
- PR #155 is OPEN / UNMERGED. At this review its head SHA was f8556e02d8a33aa7fc8f5155524d742bef0c062f; base/main SHA 62c1b52488922173495cfd00c9edd06d38bdc3e2.

## 1. Corrected metric interpretation

The prior 16:41 addendum/logbook incorrectly described the power plan and MASE as missing. Reinspection of the exact run-41 artifact shows:
- All 18 horizon × benchmark development power plans are present and independently recomputed by the audit from ephemeral pre-holdout development forecasts. Their status is PLANNING_ONLY; they are not absent, but they are not a passing observed-power gate.
- MASE values and the training-only naive-MAE scale are present. MASE is a normalized regression error, not proof of beating the holdout zero-return baseline. The correct paired holdout MAE comparison below is adverse at every horizon.
This entry corrects interpretation without rewriting earlier append-only records.

## 2. Reproducible failure diagnostics

The exact deployed forecast API at 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636 uses nine price/volume features:
ret_1, ret_5, ret_20, ma_20_gap, ma_50_gap, rsi_14, volatility_20, volume_z_20, atr_proxy.
Its LogisticRegression uses class_weight="balanced". The historical tournament's fit_model uses the same class weighting.

Derived holdout diagnostics (one row per unique symbol/horizon/origin):
| Horizon | Actual positive-return frequency | Mean predicted probability | ROC-AUC | Model MAE / zero-return MAE |
|---:|---:|---:|---:|---:|
| 1 | 50.78% | 50.18% | 0.507 | 1.004 |
| 5 | 52.11% | 50.05% | 0.502 | 1.013 |
| 21 | 54.86% | 49.37% | 0.482 | 1.030 |
| 63 | 57.00% | 48.09% | 0.466 | 1.076 |
| 126 | 62.16% | 47.55% | 0.517 | 1.083 |
| 252 | 69.89% | 47.40% | 0.417 | 1.196 |

Interpretation:
- The classifier has almost no rank discrimination at 1/5 sessions and below-random ranking at 21/63/252 in this exploratory holdout; 126 is only modestly above 0.5 and has very few independent dates.
- There is a pronounced horizon-dependent probability-level mismatch: at 21–252 sessions, average predicted probability remains below 50% while observed positive-return frequency rises to 55–70%.
- The regression head's holdout MAE is 0.4%, 1.3%, 3.0%, 7.6%, 8.3%, and 19.6% worse than the zero-return MAE at 1/5/21/63/126/252 sessions respectively. MASE below 1 does not reverse this paired test-baseline comparison.
- This is consistent with both calibration/prior mismatch and weak discrimination. It does not prove class_weight="balanced" is the sole cause; controlled ablation is required.

### Paired Brier evidence versus zero-return

Positive loss improvement means MarketIntel is better (benchmark Brier minus model Brier):
- 1 session: -0.000371; 95% date-cluster CI [-0.000648, -0.000103]; Holm-adjusted p=0.16996. Adverse point estimate/interval, but not significant after the declared 18-test correction.
- 5 sessions: -0.001545; CI [-0.003511, 0.000366]; Holm p=1.0. Adverse point estimate, inconclusive interval.
- 21 sessions: -0.007860; CI [-0.010962, -0.005019]; Holm p=0.004499. Statistically worse than zero-return on this exploratory, previously inspected holdout.
- 63/126/252: LOW_POWER_NOT_PROVEN; only 18/9/7 date clusters respectively.

No horizon has demonstrated superiority.

## 3. Root-cause hypotheses to test — not yet proven

H1 — Probability-prior distortion from balanced class weights (highest priority).
Balanced class weights alter the effective class prior used by logistic fitting. This can materially distort probability levels. Test unweighted LogisticRegression and analytically prior-corrected weighted probabilities against the identical frozen folds. Do not assume this fixes ranking.

H2 — Insufficient feature information.
The deployed model uses only nine single-security OHLCV-derived technical features. It has no verified market/sector breadth, cross-sectional relative-strength panel, point-in-time macro/flows, fundamentals or event features. Add only source-permitted features with availability timestamps and strict backward as-of joins. Sector/index claims remain NOT TESTED until verified source data exists.

H3 — Horizon-specific base rates and non-stationarity.
Positive-return frequency varies by horizon and regime. Evaluate per-horizon models, rolling/expanding training windows and drift monitoring; do not pool horizons or apply one global calibration curve.

H4 — Model family underfit / wrong inductive bias.
Compare a small predeclared challenger set: (a) unweighted logistic regression, (b) prior-corrected balanced logistic, (c) regularized nonlinear spline/GAM or shallow HistGradientBoosting, and (d) a simple training-only empirical prior/momentum baseline. Keep model count small and correct the full test family for multiplicity.

H5 — Calibration procedure leakage.
Fit Platt/beta calibration only on chronological out-of-fold predictions generated strictly before each forecast origin. Isotonic is considered only if development sample size supports it. Never fit a calibrator on the 2022+ inspected holdout or on prospective outcomes being scored.

## 4. Controlled experiment design

Phase A — Reproduce and instrument (no model changes):
1. Pin the exact engine commit, dataset revision, frozen cohort, source hashes and target definitions.
2. Independently regenerate current metrics and paired comparisons.
3. Add reliability decomposition (calibration/reliability, resolution, uncertainty), calibration intercept/slope, AUC, Brier, log loss, balanced accuracy and MCC.
4. Check feature cutoff, label maturity, adjusted-price/action exclusions, target non-overlap and symbol continuity. Do not interpret a positive-return class imbalance as model signal.

Phase B — Development-only challenger tournament:
1. Use only chronological pre-holdout development data for candidate selection and calibration. Keep all transformations, imputation, scaling, feature selection and tuning fold-local.
2. Use nested expanding-window walk-forward folds with horizon purge/embargo; panel folds must hold out complete dates across all securities to avoid same-date leakage.
3. Test the small challenger set in H1–H5. Keep the original 2022+ result sealed from candidate selection; because it has already been inspected, it remains exploratory even if it is rerun.
4. Use identical eligible symbol/origin/target rows for all candidates and benchmarks. Report paired Brier/log-loss and MAE/RMSE/MASE; never compare models on different coverage.
5. Freeze one candidate, its features, calibration, thresholds, target, primary horizon, baseline family, MDE and analysis code hash before opening any genuinely untouched confirmatory observations.

Phase C — Confirmatory proof:
1. Use only forecasts frozen before outcomes and a genuinely untouched forward period. The 2022+ holdout is not untouched. The new prospective ledger is the clean forward route.
2. Primary statistical endpoint should be chosen before the new holdout based on intended use, not selected after seeing candidate results. If multiple horizons/models remain co-primary, preserve a complete predeclared family and Holm or valid max-T correction.
3. Require positive paired Brier skill with date-block bootstrap 95% CI lower bound above zero, multiplicity-adjusted p<0.05, and the predeclared practical MDE; log loss must not materially deteriorate. Calibration and discrimination diagnostics must be reported separately.
4. Use contiguous date-block resampling, with block length justified from serial dependence and horizon. Resample whole dates across all symbols to preserve common market shocks. For long horizons, do not claim power from many securities sharing only a few dates.
5. Statistical forecast skill is separate from net trading economics. A separate portfolio simulation must model position sizing, turnover, capacity, liquidity, spread, slippage, taxes, corporate actions, drawdown and risk-adjusted returns. No orders are permitted.

## 5. Power reality and 28 Dec deadline

The current pre-holdout power plan uses alpha 0.05, 80% power, 18 planned tests and a 1% relative Brier-loss MDE. The most demanding benchmark-specific required date clusters by horizon are:
| Horizon | Required date clusters (max of 3 baselines) | Observed holdout date clusters |
|---:|---:|---:|
| 1 | 289 | 1,196 |
| 5 | 11,833 | 453 |
| 21 | 52,701 | 56 |
| 63 | 58,114 | 18 |
| 126 | 105,153 | 9 |
| 252 | 137,566 | 7 |

The observed 2022+ holdout has already been inspected and cannot be relabelled confirmatory. These counts demonstrate that the current 1% MDE / 18-test family is not realistically powered at 5–252 sessions from the available date history. Do not lower the MDE after seeing results or count securities as independent date clusters.

A larger practical MDE (e.g. 2.5% or 5% relative Brier reduction) may reduce required sample size, but must be justified by use-case utility and frozen before a fresh holdout. Show 1%, 2.5%, 5% sensitivity in development; do not retroactively choose whichever threshold makes the existing result pass.

By 28 Dec, engineering and protocol improvements can be completed and short-horizon shadow data can begin to mature. The few prospective dates available by then cannot satisfy the current power plan. 21/63/126/252-session prospective results necessarily remain BLOCKED / NOT PROVEN unless their full outcomes mature, which is not expected by the deadline.

## 6. Next bounded implementation sequence

1. Add a research-only ablation harness that evaluates unweighted logistic and prior-corrected balanced logistic on identical pre-holdout folds; test exact class-prior correction algebraically and with synthetic cases.
2. Add chronological Platt calibration using out-of-fold development predictions only; prohibit random splits and any 2022+ holdout access during fitting.
3. Add a small, capped nonlinear challenger and panel-context feature experiment using only TejHQ private personal research data; no new paid or restricted sources.
4. Add a date-level paired metrics report with Brier decomposition, calibration slope/intercept, AUC, MAE/RMSE/MASE, cluster bootstrap and full multiplicity family.
5. Run independent recomputation and hash all candidate predictions, training windows, source manifests and experiment configuration.
6. Preserve the current deployed model and official gate unchanged. Candidate research outputs do not change API output, trading status or production.

## Acceptance

- Existing historical tournament and mechanical audit: PASS for execution/reproducibility only.
- Current model statistical superiority: NOT PROVEN; 21-session Brier performance is significantly worse than zero-return on exploratory holdout.
- Class-weight/prior mismatch: HIGH-PRIORITY HYPOTHESIS; causal ablation NOT YET RUN.
- Calibration, nonlinear challenger, additional PIT features: NOT TESTED.
- Current power plans: PRESENT / INDEPENDENTLY RECOMPUTED / PLANNING_ONLY; observed power is insufficient for most horizons.
- MASE: PRESENT / TRAINING-SCALE NORMALIZED; holdout MAE remains worse than zero-return baseline at all horizons.
- Untouched confirmatory holdout: BLOCKED because 2022+ has already been inspected.
- Prospective 1/5-session proof by 28 Dec: NOT PROVEN / insufficient new dates for current MDE; long horizons remain NOT MATURED.
- Sector/index and full portfolio economics: NOT TESTED.
- External human review: NOT PERFORMED.
- PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; $0; no merge/deploy/trade; NO_TRADE.
