# Artifact forensic audit — 2026-12-16

This addendum supplements `MODEL_PROOF_ADDENDUM_2026-12-16_RUN2.md` with a read-only inspection of the recovered archive. It does not authorize use of the underlying exchange data.

## Archive identity

- Artifact ID: `16646300009`
- Workflow run: `49012836046`
- File: `marketintel-historical-tournament-recovered.zip`
- SHA-256: `d65f7099d3cdefb532da647ba371185c1d94a52924aa79bbaf3b6cd9114c5c2c`
- Archive members: 33
- Uncompressed member bytes: 138,233,240

## Internal file hashes

| Member | SHA-256 |
|---|---|
| `coverage.json` | `af8a8d44791c1e7bf0ec10779aef1ba38ee11b00a55d747ca357e0f0d21a5bf1` |
| `collection_failures.json` | `f7f51bd993282275876135eb2b560358ffffc096d4a8c0fe64cf45d0a22e60f1` |
| `model_execution_status.csv` | `f3712806b1750d1c3add67aa68f8f54e7980686d14c4f45d72fab6d28de0e70d` |
| `macro_factors.csv` | `93d98ac45b2f93451794a06030eb886ba1eac6fce5ea320c51d43169d8118b27` |

## Newly confirmed forensic findings

- `coverage.json` status is `COLLECTED_WITH_GAPS`, covering 2024-01-01 to 2026-11-11.
- Equity rows: 1,521,671 across 3,151 symbols.
- Index rows: 95,808; 173 index names.
- Macro CSV has 1,046 date rows but only a `date` column; it contains no usable macro factor values. Thus "macro rows" must not be confused with macro coverage.
- Model execution file contains 22 model entries. The displayed first eight include seven scored implementations and `ARIMA_1_0_0` marked `IMPLEMENTED_NO_VALID_SCORE`; status totals and all remaining entries must be retained rather than silently treating the tournament as complete.
- Collection failures include repeated NIFTY index CSV parsing errors and NSE bhavcopy 404 responses. These are recorded gaps, not observations that may be imputed as successful collection.
- Corporate action and financial-result files exist, but their presence alone does not prove complete publication-time point-in-time coverage or adjusted total-return correctness.

## Consequence

This artifact is useful for diagnosing the previous pipeline and preserving historical evidence, but it is not a valid acceptance dataset. No new model scores were computed from it. The prior look-ahead universe selection, incomplete macro factors, collection failures, and unresolved rights/use scope remain hard blockers.

## Current gate status

- Artifact preservation and byte integrity: PASS.
- Archive structural inspection: PASS.
- Rights to reuse underlying market data for MarketIntel training/backtesting: BLOCKED / NOT ESTABLISHED.
- Complete PIT price/corporate-action panel: NOT PROVEN.
- Corrected historical predictive tournament: NOT PROVEN.
