# Correction — 2026-12-17 01:45 IST candidate diagnostic aggregation

This correction supplements, and does not rewrite, the 01:45 IST addendum and logbook entry. The initial aggregation divided 252-session metric sums by all 10 audit events even though one event had no valid metric. Recomputed finite-value denominators directly from all 220 JSONL rows:

| Horizon | Valid Brier-skill values | Mean Brier skill | Valid ROC-AUC values | Mean ROC-AUC | Valid OOS counts | Mean OOS |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 10 | -0.04801 | 10 | 0.48903 | 10 | 320 |
| 5 | 10 | -0.10872 | 10 | 0.49004 | 10 | 64 |
| 21 | 10 | -0.14268 | 10 | 0.47498 | 10 | 20 |
| 60 | 10 | -0.06034 | 10 | 0.50085 | 10 | 20 |
| 126 | 10 | -0.04155 | 10 | 0.54371 | 10 | 20 |
| 252 | 9 | -0.06750 | 9 | 0.35667 | 9 | 10 |

The earlier 252-session values (-0.06075 Brier skill and 0.321 AUC) are superseded by the corrected finite-case means above. One 252-session audit has missing metrics and remains excluded from those means, not imputed as zero. This does not change the acceptance decision: all nine valid 252-session results are low-power, the horizon is not supported by the deployed API, and no predictive edge is established.
