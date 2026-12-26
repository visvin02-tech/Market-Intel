# MarketIntel MODEL-PROOF hourly addendum — 2026-12-26 13:40 IST

## Evidence snapshot
- Main workflow run: https://github.com/visvin02-tech/Market-Intel/actions/runs/51908371822
- Run ID 51908371822; head commit `0037ce2b29823e21d59435e08246dae5fce464c8`; created 2026-12-26 06:19:50Z; completed 06:22:31Z; conclusion FAILURE.
- PR #155: https://github.com/visvin02-tech/Market-Intel/pull/155 — merged 2026-12-21 06:22:17Z at `731d98fdc8abfc8931c1b5adb33c666826143126`. This merge is an observed repository fact, not an action taken in this run. It conflicts with the standing instruction not to merge without explicit approval; investigate authorization/audit trail before further integration.
- Latest run jobs: three barrier jobs concluded success; final status aggregator failed. Do not interpret barrier job status as test pass; earlier per-step output indicates test failure in recovery diagnostics.
- Main logbook blob SHA: `c6d396fc05b5d21cf2e81354d44cbf4d33ffdc00`.
- Shadow latest_run blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; source date 2026-12-18; forecast-engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Shadow ledger blob SHA: `b0acedac7f0824c503040211e39ae280da1e946a`; ledger audit in latest_run: 350 events (120 forecasts, 220 gate audits, 10 settlements), 0 structural errors. Stored/carry-forward status only; no fresh audit executed in this run.
- Challenger scorecard blob SHA: `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`; 0 matured candidate forecasts; directional accuracy, bootstrap and Holm inference unavailable.
- Shadow workflow file blob SHA: `c6b884c724d925b1f1fd7d61c485e54c66908e1c`. Its push filter still names only research branch; manual dispatch is configured.
- Historical workflow file blob SHA: `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`. Its push filter still names only research branch; manual dispatch configured. No run dispatched.
- TejHQ status endpoint lookup: https://api.tejhq.dev/v1/status — inaccessible in this run; no inference about trading date or corporate actions; no trigger update.
- No SHA-256 digest of the raw JSONL was calculated; Git blob identifiers above are not represented as SHA-256 hashes.

## Gate status
- PASS: repository files and workflow definitions retrieved; stored ledger audit metadata structurally valid.
- FAIL: main recovery workflow final aggregator.
- BLOCKED: fresh source status; no new shadow trigger; historical tournament not dispatched; PR #155 merge authorization discrepancy unresolved.
- NOT TESTED: opening-gap validation (Saturday); monthly scenario matrix; full portfolio economics; fresh independent recomputation; Render live deployment identity in this run.
- NOT PROVEN: candidate superiority and long-horizon prospective outcomes.
- External human review: NOT PERFORMED.
- All research remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. Every decision remains NO_TRADE.

## Next actions and residual risks
1. Inspect PR #155 merge authorization/audit trail; do not merge further PRs.
2. Fix the stale SHA smoke test only on an isolated branch, preserve its mismatch rejection, and require exact-head CI.
3. Recheck TejHQ status next run; trigger at most once if a newer trading date is verified.
4. Run the independent shadow audit on a new ledger update; do not score corporate-action windows without verified total-return adjustment.
5. Obtain exact dataset revision and supported dispatch before historical personal-research tournament; never bypass rights gate.
6. Keep opening-gap test separate and only use pre-open frozen forecasts.
