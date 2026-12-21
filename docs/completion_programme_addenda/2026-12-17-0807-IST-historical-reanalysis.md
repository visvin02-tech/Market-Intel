# Historical model-proof reanalysis — 2026-12-17 08:07 IST

## Scope and safety
- Research-only changes on PR #155 branch `research/model-proof-framework-2026-12-16`.
- No merge, deployment, production configuration, secrets, database, restricted/chargeable data, or trading actions.
- $0 spend. TejHQ-derived results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- Deployed forecast engine remains pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.

## Code inspection findings
- Existing `model_proof.py` implemented MAE/RMSE, directional accuracy, Brier/log-loss/calibration bins, row-level paired circular bootstrap, horizon-purged expanding folds and a directional cost proxy.
- It did not implement Holm family-wise correction, date-cluster bootstrap, Diebold-Mariano HAC, balanced accuracy, MCC or MASE.
- Existing MASE cannot be calculated honestly unless a training-only naive forecast error scale is supplied. The evaluator now leaves MASE NOT_TESTED when that scale is absent.
- Existing cost proxy remains explicitly NOT a portfolio backtest.
- Independent audit remains computational, not external human certification.

## Research-only implementation added
- `model_proof.py`: added Holm step-down adjustment; date-cluster paired circular block bootstrap (resampling dates as clusters); Diebold-Mariano diagnostic with Newey-West HAC after aggregation by forecast date; balanced accuracy; MCC; and optional MASE using a positive row-aligned training-only naive MAE scale.
- `tests/test_model_proof.py`: added deterministic tests for Holm, clustered bootstrap, low cluster count, DM-HAC, metric wiring, MASE scale use and explicit missing-scale status.
- `docs/MODEL_PROOF_PROTOCOL.md`: documented the added tests and limitations.
- These changes do not retroactively change or pass the previous historical tournament. The same frozen data revision must be rerun and the new outputs independently recomputed.

## CI evidence
- Exact PR head before these changes: `f7d3d4599186a1bc71f2b338078890656612860c`.
- The changes triggered GitHub Actions at workflow runs `49960989153` (production acceptance smoke), `49960989225` (public-source tournament), `49960989205` (IPO route smoke), and `49960989307` (three-barrier recovery). At time of this record these runs were pending/queued; no passing result is claimed.
- Latest documentation commit at time of writing: `a1cff9874cbd7c69be08cb2e69569b0fefacf663`. Recheck exact PR head and run conclusions after completion.
- Source tournament's historical artifact remains prior evidence only: run `49829522382`, artifact SHA-256 `fa5fe19acce3cc28412a092330490be872cf0b09fc6707ca386a931cc36974fd`, 213,057 derived rows, 50 frozen cohort / 49 scored, 18 groups. Historical predictive superiority remains FAIL / NOT PROVEN.

## Gates still open
- MASE: NOT TESTED until training-only naive scales are included in each forecast row.
- Date-cluster inference: new implementation awaits CI and frozen-data rerun.
- Holm: new implementation awaits CI and frozen-data rerun.
- DM-HAC: new date-aggregated diagnostic awaits CI and frozen-data rerun; diagnostic only.
- MCC/balanced accuracy: new metrics await CI and frozen-data rerun.
- Untouched holdout: NOT TESTED; existing rights gate skipped external holdout collection.
- Full portfolio simulation: NOT TESTED; requires survivorship-complete point-in-time universe, adjusted total returns, delistings, executable prices, cost/tax assumptions, portfolio construction, turnover and drawdown.
- Sector/index tests: NOT TESTED where verified classifications/index constituents are unavailable.
- Source publication timestamps and exchange-level data rights: BLOCKED / UNCONFIRMED.
- Prospective source-date/action feed: BLOCKED when endpoint/action feed is unavailable; do not infer no corporate actions.
- External human review: NOT PERFORMED.
- Long-horizon prospective outcomes: BLOCKED / NOT PROVEN until actually matured.

## Acceptance rule
Do not alter thresholds, labels, sample floors or source provenance to force a pass. A model may legitimately fail predictive validation. Any final status must distinguish engineering correctness, mechanical reproducibility, statistical predictive skill, data rights and portfolio economics. All decisions remain NO_TRADE.
