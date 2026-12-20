# 2026-12-20 17:41 IST — independent historical-result recheck

## Scope and controls

Re-opened the existing derived-only historical artifact from workflow run 50265988758 (artifact 17213228044) for a separate numerical diagnostic. No raw bars/parquet were downloaded or persisted in this check. No model was retrained, no parameters were tuned, and no holdout was used for candidate selection. This is a re-analysis of an already inspected exploratory holdout, not a new confirmatory test. All use remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; $0; NO_TRADE. No deployment, merge, rights-gate override or authorization request.

## Artifact identity

- Workflow: https://github.com/visvin02-tech/Market-Intel/actions/runs/50265988758
- Artifact ID: 17213228044
- ZIP SHA-256: d6193cb66dc571a54ed1beaf90eac2c122bb00dc593e6a1d7befa104c8e81278
- Derived forecast CSV SHA-256: 93a80788f1fc4e567958c38ba6a19861ac1d2c2f95eb87f1f21e6728934990ea
- Scorecard SHA-256: d7925ee0a9e02c45697329dd9e9e1076420eb7746051e2b6ac880b70539f57ec
- Existing independent audit JSON SHA-256: 80ffe4efb7ace2df130cecf72d0c9ad825d86c5f0e565c7fb1a79b1de3472dcd
- Manifest SHA-256: 8162544dcb703d8733a5e6973aece59e26cf09a79bc151676ecf24542c3b6231
- Dataset: tejhq/indian-markets
- Exact dataset revision: 261894de7299e026e4366ea51e5c622ceedaea62
- Terms revision: 2026-11-26; https://tejhq.dev/data-terms
- Manifest hash recorded in scorecard: 2f83eccfbe7f0c900c401093683837057510b38e9f934887636827bb49559893
- Universe: 50 frozen cohort symbols; evaluation rows are derived forecasts only.
- Existing independent audit: PASS_MECHANICAL_REPRODUCIBILITY; 213,057 rows; 18 metric groups; 18 bootstrap groups; 18 Holm tests; 18 power plans; zero errors. External human review NOT PERFORMED. This mechanical audit is not an accuracy certificate.

## Independent numerical recheck against the 50% zero-return probability baseline

The derived rows were grouped by horizon and independently recomputed. Brier skill is 1 - model Brier / baseline Brier; negative values mean MarketIntel is worse. MAE ratio is model MAE divided by the paired zero-return forecast MAE; values above 1 mean worse.

| Horizon | Rows | Distinct dates | Positive outcome rate | Mean predicted P(up) | AUC | Brier skill vs 50% | Log loss | MAE ratio |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 55,856 | 1,196 | 50.78% | 50.18% | 0.5069 | -0.15% | 0.69393 | 1.0042 |
| 5 | 11,151 | 453 | 52.11% | 50.05% | 0.5025 | -0.66% | 0.69659 | 1.0131 |
| 21 | 2,601 | 56 | 54.86% | 49.37% | 0.4824 | -3.16% | 0.70954 | 1.0303 |
| 63 | 828 | 18 | 57.00% | 48.09% | 0.4663 | -5.67% | 0.72942 | 1.0762 |
| 126 | 407 | 9 | 62.16% | 47.55% | 0.5166 | -4.66% | 0.71924 | 1.0825 |
| 252 | 176 | 7 | 69.89% | 47.40% | 0.4172 | -11.49% | 0.75225 | 1.1958 |

For the 21-session zero-return comparison, the existing date-cluster bootstrap reports benchmark-minus-model Brier improvement of -0.007860, 95% interval [-0.010962, -0.005019], with 56 date clusters. The negative interval indicates the model is worse than the 50% baseline on this already inspected exploratory holdout. This is adverse evidence, not proof that all future candidate variants will fail.

For 63/126/252 sessions, date-cluster counts are 18/9/7 respectively and remain LOW_POWER_NOT_PROVEN. The 1- and 5-session results also do not establish superiority; their Brier skills are negative.

## Interpretation and experiment limits

1. Current evaluated MarketIntel v0.4.0 does not show historical superiority over the 50% zero-return probability baseline on any of the six reported horizons.
2. The 21-session result is statistically adverse in the existing exploratory holdout.
3. The probability level is misaligned with realised positive-return frequencies at longer horizons; this is a calibration/prior-mismatch hypothesis, not a proven causal diagnosis.
4. No ablation or challenger retraining was run here. The artifact intentionally contains derived predictions, not raw feature matrices or ephemeral development forecasts. Re-fitting class-weight, prior-correction, calibration or nonlinear challengers from these outputs would be invalid.
5. The 2022+ holdout has already been inspected and cannot now be relabelled untouched confirmatory data. A genuinely new prospective holdout is required for confirmatory claims.
6. The independent artifact audit's prior PASS confirms mechanical recomputation only. This local recheck did not execute the full repository audit because its pre-holdout development cache is not part of the artifact; no claim of a fresh full audit is made.
7. The current historical collection workflow remains blocked by its configured data-rights gate. No gate was changed or bypassed. No fresh raw dataset was fetched in this check.

## Next experiments, in order

- Use a separately approved personal-research-only execution path only if it is already permitted by the repository's controls and source terms; do not override the current rights gate.
- On a permitted ephemeral dataset, run a predeclared development-only ablation: unweighted logistic, analytically prior-corrected weighted logistic, and a capped nonlinear challenger on identical purged expanding-window folds.
- Fit any probability calibrator only on chronological out-of-fold development predictions; freeze candidate and all parameters before prospective outcomes.
- Use a new forward prospective holdout, paired date-cluster inference and a predeclared family/MDE. Do not use the inspected 2022+ period for confirmatory selection.
- Keep 21/63/126/252 prospective horizons BLOCKED / NOT PROVEN until outcomes mature and sufficient independent date clusters accrue.

## Acceptance

- Existing derived artifact identity: PASS.
- Existing mechanical audit: PASS (prior recorded artifact; not external review).
- Independent horizon metric recheck: completed; adverse/no superiority result.
- Current model historical superiority: NOT PROVEN; observed evidence is worse than the 50% baseline on all six horizon Brier skill point estimates.
- Causal root-cause ablations: NOT TESTED.
- New untouched confirmatory holdout: NOT AVAILABLE.
- Long-horizon prospective proof: NOT MATURED / NOT PROVEN.
- External human review: NOT PERFORMED.
- PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; $0; no rights bypass; no merge/deploy; NO_TRADE.
