# MarketIntel MODEL-PROOF hourly audit — 2026-12-26 11:47 IST

Scope: private personal research only. $0 spend. No additional NSE authorization, no restricted/chargeable endpoint, no raw-data redistribution/persistence, no merge/deployment, no live execution. Every decision remains NO_TRADE.

## GitHub / CI

- Repository: https://github.com/visvin02-tech/Market-Intel
- Main HEAD used by latest recovery workflow: 65d850b993fe8773819cdcf2e95645659f280313.
- Recovery workflow: https://github.com/visvin02-tech/Market-Intel/actions/runs/51901623629 — completed FAILURE.
- Barrier 1 job 160466194456: 221 passed, 1 failed. Barrier 2 job 160466522847: 221 passed, 1 failed. Both fail the stale release-SHA assertion in tests/test_production_smoke_sha.py: deployed main SHA 934af443d0e3ccb8f1d91471351f53c76b9bcfa5 is not a literal substring of the event-aware workflow expression containing the old PR SHA 8cb3cd113dd94df99a8ac8cf12649f8c6135974d.
- Barrier 3 job 160466846152: compile=0, import=0, tests=1, api=0; 222 tests collected, 221 passed, 1 failed on the same assertion.
- Aggregator 160467149561 failed because all three barriers emitted passed=false.
- Artifact marketintel-barrier-3-diagnostics-51901623629, ID 17893953002, 7,066 bytes, SHA-256 4fa1a4405612be18fe05a1a7369be488fefb813197b18740a0c36b577e8648b5. Downloaded and inspected: compile/import/API logs empty with zero exit; final test log contains the single stale-SHA assertion failure. Barrier 1/2 artifacts were not uploaded because no barrier-results files were produced.
- PR #170 exact changed paths verified: .github/workflows/model-proof-historical-tournament.yml and .github/workflows/model-shadow-validation.yml. Its patch adds main to each push-branch filter. Main versions still include only research/model-proof-framework-2026-12-16. The fix branch is fix/model-proof-workflows-main-branch-2026-12-21; exact PR head SHA not independently exposed by the connected read endpoint this run. PR remains open; not merged.
- PR #171 patch for tests/test_production_smoke_sha.py checks the event-aware expression shape and deployed SHA format rather than requiring the deployed main SHA inside the PR-pinned expression. PR #180 patch changes the old pinned PR SHA to 934af443d0e3ccb8f1d91471351f53c76b9bcfa5. Both remain unmerged.
- No unchanged retry, workflow dispatch, merge or deployment.

## Render deployment identities

- Main app: deploy dep-dckcbg56e07s73fj0r9g, LIVE, commit 934af443d0e3ccb8f1d91471351f53c76b9bcfa5.
- Forecast engine: deploy dep-dce26ogn74is738pe56g, LIVE, exact pinned commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636.
- Research endpoint: deploy dep-dcidhitbedkc73ego4q0, LIVE, commit 1205f3dc69629eb9095812a8f9da2e5f853024ce.
- Read-only deploy lists only; no secrets or environment values read.

## Shadow and accuracy evidence

- data/shadow/latest_run.json blob SHA aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e; completed 2026-12-20T20:18:54.038604Z; latest trading date 2026-12-18; 10/10 symbols; 350 events; zero new events; raw_market_data_persisted=false; trading_authorized=false.
- Ledger blob SHA b0acedac7f0824c503040211e39ae280da1e946a; 350 events = 120 forecasts + 220 gate audits + 10 settlements.
- Stored independent ledger audit blob SHA 8344710f20407a649c412d50df4c778adeada987; status PASS_LEDGER_INTEGRITY, zero errors, zero reconstruction mismatches; ledger SHA-256 c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f. Carried-forward audit, not rerun this cycle; does not certify predictive accuracy.
- Challenger scorecard blob SHA 579bdfa624cecb070b95f1cb8b6fd1e4b2af4263; 0 matured candidate forecasts / 48 predeclared comparisons. Candidate directional accuracy and Brier skill unavailable; bootstrap NOT TESTED; Holm acceptance NOT PROVEN.
- Previously computed one-session diagnostic: 60.0% (6/10), PRELIMINARY / LOW POWER, one date cluster, equal to majority-down baseline. No new matured settlement or accuracy gain.

## Data rights and historical tournament

- TejHQ terms: https://tejhq.dev/data-terms (revision 2026-11-26). API docs: https://tejhq.dev/docs. Dataset card: https://huggingface.co/datasets/tejhq/indian-markets
- Fresh search/direct open of https://api.tejhq.dev/v1/status did not return JSON. Source freshness BLOCKED; no date/action absence inferred and no trigger written.
- TejHQ terms permit personal use, prohibit raw redistribution, and state TejHQ has no exchange licence; exchange-level reuse remains unconfirmed. Keyless OHLCV/snapshot/actions/status are described; adjusted-price and symbol-history endpoints require a free key. No key requested or used.
- Script scripts/run_historical_model_proof.py blob SHA 9302be0ba8fb26d45ad549f5ba8ed64c86391da7 labels the run PERSONAL_RESEARCH_ONLY, product_cleared=false, exchange rights UNCONFIRMED, and blocks product use. This is not a ban on this user's personal research under the stated TejHQ terms. Workflow deletes raw cache before derived-only artifact publication.
- Historical workflow .github/workflows/model-proof-historical-tournament.yml blob SHA 21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4; manual dispatch is configured. Its optional dataset revision input should be set to an exact 40-character Hugging Face commit for reproducibility. The connected GitHub actions available in this run did not expose workflow dispatch, so no tournament was started. No raw data downloaded.
- Historical script marks historical holdout previously inspected / exploratory, sector and official index tests NOT TESTED, and portfolio simulation NOT TESTED. No historical skill acceptance.

## Coverage / remaining gates

- Monthly top-50 walk-forward scenarios: NOT TESTED.
- Bull/bear/sideways/shock/sector/earnings/liquidity strata: NOT TESTED where reliable labels are unavailable.
- Opening-gap accuracy: NOT TESTED; Saturday 26 Dec has no regular session. Monday 28 Dec must use only pre-open frozen forecasts and verified open/previous close data.
- 21/60/126/252-session prospective maturity: BLOCKED / NOT PROVEN until genuinely matured eligible settlements.
- External human review: NOT PERFORMED. Computational audit is not external certification.

## Acceptance and next action

PASS: current Render deployment identities. PASS (carried forward only): stored shadow-ledger structural audit. FAIL: main recovery CI. BLOCKED: TejHQ status freshness. NOT TESTED: new shadow run, historical tournament dispatch, monthly scenarios, opening-gap accuracy, full portfolio economics. NOT PROVEN: predictive superiority and long-horizon maturity.

Next: correct stale SHA test on isolated branch and require exact-head checks; keep PR #170 unmerged until verified; use a supported workflow dispatch with exact HF revision when available; recheck status/action feed next cycle; preserve append-only ledger and no raw-data artifact policy.

Residual risk: no fresh data since 18 Dec; no prospective candidate maturity; historical holdout is not untouched; exchange-level reuse rights unconfirmed; sector/index/portfolio evidence incomplete; no independent human review.

All results PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. Every decision NO_TRADE.
