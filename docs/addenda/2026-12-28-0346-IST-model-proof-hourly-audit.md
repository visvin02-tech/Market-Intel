# MarketIntel MODEL-PROOF hourly audit — 2026-12-28 03:46 IST

**Run time:** 2026-12-27 22:16:07 UTC / 2026-12-28 03:46:07 IST  
**Repository:** https://github.com/visvin02-tech/Market-Intel  
**Classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED  
**Decision:** NO_TRADE

## Safety
$0 spend. No paid services, restricted data, authorization requests, raw bars, secrets, DB writes, merge, deployment, trigger update, broker order or investment execution.

## Engineering and workflow evidence
- PR #155: CLOSED/MERGED on 2026-12-21; research branch remains.
- PR #186: OPEN, stale production smoke expected SHA correction.
- PR #187: OPEN, main push-filter correction for model-proof workflows.
- Recovery run [52173054109](https://github.com/visvin02-tech/Market-Intel/actions/runs/52173054109), main head `3b2311ad6fe03d27cb9a8752dddfc7d8d018f91f`: three barrier jobs succeeded, final aggregator failed.
- Artifact [18001755387](https://github.com/visvin02-tech/Market-Intel/actions/runs/52173054109): 7,065 bytes, digest SHA-256 `23d937fa74e39d72213f8713ca0b1c4177ea0534fba91bbab2c71d3741213b54`. Downloaded ZIP SHA-256 matches. Test log SHA-256 `582da7b9669ef1e89eb96457c9e2d10a9665b69382ef3a0d93a7d45b43cef699`.
- Result: 221 passed, 1 failed. Sole failure: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`. It asserts stale expected SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`; live main app SHA is `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. Compile/import/API checks passed. Root cause deterministic, not transient.
- Render forecast service remains LIVE at deployed commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; main service remains LIVE at `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. Both Free/not suspended. No environment values or secrets read.

## Shadow and source
- latest_run completed `2026-12-20T20:18:54.038604Z`; source date `2026-12-18`.
- Ledger: 350 events = 120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT; recorded structural status VALID, zero errors; 0 new events; raw data persisted=false; 10/10 symbols loaded.
- model code hash `e3cc61fac8c25cf5aefafe627fac4264a184f936838271a4c87a6ebda64816d4`; latest_run blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; ledger blob SHA `b0acedac7f0824c503040211e39ae280da1e946a`; trigger blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`.
- TejHQ status endpoint could not be retrieved through current route. Current trading date and action feed BLOCKED/UNKNOWN; no trigger update and no inference about corporate actions. Current terms revision 2026-11-26: [terms](https://tejhq.dev/data-terms), [API docs](https://tejhq.dev/docs), [dataset README](https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md). Exchange reuse rights remain unconfirmed.
- Historical run [49109386656](https://github.com/visvin02-tech/Market-Intel/actions/runs/49109386656) completed both jobs successfully, but its artifact listing is now empty; no fresh independent recomputation can be claimed from it.

## Accuracy and acceptance
- Prospective matured eligible denominator: 0; directional accuracy N/A, not 0%.
- Previously recorded 252-session diagnostic: 1/10 = 10%, PRELIMINARY / LOW POWER; not confirmatory.
- PASS: Render deployment identity, shadow metadata agreement, recorded ledger structural status, recovery artifact retrieval and root-cause diagnosis.
- FAIL: recovery acceptance (221/222 tests).
- BLOCKED: TejHQ freshness/actions; rights-cleared historical holdout; new shadow trigger/settlement.
- NOT TESTED: opening-gap check (pre-open), complete scenario matrix, fresh independent scorecard recomputation, date-cluster bootstrap/Holm acceptance, full cost-aware portfolio simulation, external human review.
- NOT PROVEN: predictive superiority, 100% accuracy, confirmatory accuracy, 126/252-session maturity.

## Next action and residual risk
Review PR #186/#187 exact-head checks; repair the stale SHA only on the isolated PR branch. Retry TejHQ status/actions next run; update trigger only after a newer trading date is verified. Long horizons remain blocked until actual settlement. External human review has not been performed. Every decision remains NO_TRADE.
