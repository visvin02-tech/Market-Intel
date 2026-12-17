# 2026-12-17 08:07 IST — workflow outcomes and remaining statistical acceptance gaps

## Exact repository/deployment state
- PR #155 exact head at inspection: `8ca0df532af4295a4eaf50df12064ffc5db79978`; OPEN, unmerged.
- Main SHA: `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Forecast Render deployment remains pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- No deployment, merge, secret, database or production configuration change.

## Workflow results
- Three-barrier workflow `49960989307`: Barrier 1 passed 177 tests (2 deprecation warnings), artifact ID `17073532865`, artifact SHA-256 `b3042af903b528e9b0928992164884075c91c51381aff841a1d586edd9815b6e`. Barrier 2 passed. Barrier 3 was still in progress at last inspection.
- The successful test job ran at head `d448b4cbd2ca90bcbed64d9bc7735ce2fa9c9676`; it predates the last date-aggregated DM-HAC edit and the final explicit test assertion. Latest exact-head CI is therefore pending/unverified.
- Public-source holdout run `49960989225` completed, but explicitly wrote `BLOCKED_DATA_RIGHTS_REVIEW`; `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`; no external data collection was attempted. Artifact ID `17073659800`, ZIP SHA-256 `b5901551fea420cc9b2858e5c92df24792969f256aa5addd59452638ee8ebe33`. This is a fail-closed blocked result, not a holdout pass.

## Additional statistical engineering
- Added Holm step-down family-wise correction.
- Added paired date-cluster circular block bootstrap, preserving same-date cross-sectional dependence.
- Added date-aggregated Diebold-Mariano/Newey-West HAC diagnostic to avoid treating multiple symbols on one date as independent observations.
- Added balanced accuracy and MCC.
- Added MASE only when a valid training-only naive MAE scale is supplied; otherwise the output explicitly says NOT_TESTED.
- Added unit tests for these methods. The earlier 177-test run validates the prior revision; final exact-head CI remains required.

## What cannot honestly be marked complete
1. New statistical metrics have not yet been run against the frozen historical artifact and independently recomputed.
2. The independent historical audit still needs separate recomputation of Holm, date-cluster bootstrap, DM-HAC, MASE, balanced accuracy and MCC.
3. Boolean `point_in_time_verified` / `universe_frozen` flags are assertions, not proof. The upstream pipeline needs timestamped source manifests, immutable universe membership snapshots, feature lineage and reproducible cutoff checks.
4. Untouched holdout is blocked by the explicit source-rights gate. No NSE authorization is requested or bypassed. Do not replace this with a different unverified source.
5. Full portfolio simulation, delisted-symbol continuity, adjusted total-return settlement, verified sectors/index, source event publication timestamps and external human review remain NOT TESTED / BLOCKED.
6. Prospective long-horizon outcomes remain BLOCKED / NOT PROVEN until matured.

## Decision
The historical tournament is mechanically reproducible but its current model did not outperform the reported simple benchmarks. New tests improve the proof harness; they do not alter historical results or manufacture a pass. Preserve the old result and rerun only after exact-head CI is green. Research-only, $0 spend, PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED, NO_TRADE.
