# 2026-12-18 14:53 IST — Historical tournament unblocking

## Root cause
The earlier blocked run `50255053622` was the `core-eod-holdout` route. Its job `154999438424` passed nine tests but skipped external collection because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`. That route remains blocked; this is correct under the deferred NSE authorization instruction.

## Correct route
The dedicated `.github/workflows/model-proof-historical-tournament.yml` is separate. It uses TejHQ solely for private personal research, pins the deployed forecast engine, resolves/records an immutable dataset revision, keeps raw files in ephemeral runner storage, deletes the raw cache before artifact publication, and retains derived forecasts, scorecards, manifests and computational audit only.

## Change made
Research branch commit: `6b6aaee9cff90d07426500d2efcc8dff7ded7619`.
File: `scripts/run_historical_model_proof.py`.
Blob SHA: `9302be0ba8fb26d45ad549f5ba8ed64c86391da7`.
Added explicit manifest fields: terms revision 2026-11-26; `PERSONAL_RESEARCH_ONLY`; `product_cleared=false`; exchange reuse rights UNCONFIRMED; raw data ephemeral-only/deleted before artifacts. No NSE authorization flag was changed. No merge or deployment.

## Execution status
The push-triggered tournament run was not yet visible when this addendum was written. Execution, scorecard generation and independent acceptance are therefore PENDING, not PASS. Verify workflow run and inspect exact dataset revision, raw-cache cleanup, artifact contents and independent audit before making any historical-proof claim.

## Residual limitations
The source does not establish exchange-level licensing or per-row publication timestamps. The 2022+ evaluation has previously been inspected and remains exploratory, not untouched confirmatory holdout. Sector/index validation and full portfolio economics remain NOT TESTED unless separately supported by verified data.

Status: official NSE/EOD route BLOCKED; TejHQ private-research historical tournament UNBLOCKED AT CODE/POLICY LEVEL, EXECUTION PENDING. $0 spend. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. NO_TRADE.
