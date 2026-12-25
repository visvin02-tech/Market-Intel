# MarketIntel MODEL-PROOF hourly audit — 26 December 2026, 02:47 IST

## Repository and pull requests
- Main branch HEAD at inspection: `414192602f40a6127473f72b08213808ff1d8f5a`.
- PR #155 remains closed/merged; historical merged head `68a65bb20c65750968db17ce7167c6ce9492a539`, merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`.
- PR #171 remains OPEN/DRAFT, exact head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`; no merge or deployment.
- PR #171 three-barrier recovery run `50962099202` completed SUCCESS; all three barrier jobs and final aggregator succeeded. This is a PR-branch CI milestone only, not main-branch acceptance.
- PR #171 live production acceptance run `50962099184` FAILED. Job `157331343594` observed HTTP 200 and a healthy API, but the smoke test expected stale release SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` while the live API consistently reported `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. The five-minute bounded wait expired. This is a release-identity expectation mismatch, not an API outage. Do not merge or deploy.
- Main recovery run `51842119200` FAILED at aggregator job `160276011418`: it received b1=false, b2=false, b3=false. The barrier jobs' job-level SUCCESS is not test success; their validation outputs were false and no barrier-results artifacts were found. No unchanged retry.
- Main recent source-refresh run `51845731599` completed SUCCESS; no evidence here that it refreshed the shadow source date.

## Render deployment verification
Fresh Render deploy-list reads (no secrets or environment values):
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: live deploy `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main app service `srv-dc7rcbvlk1mc73fk1j1g`: live deploy `dep-dckcbg56e07s73fj0r9g`, exact commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`: live deploy `dep-dcidhitbedkc73ego4q0`, exact commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- No deploy was triggered.

## Shadow ledger and predictive evidence
- `data/shadow/latest_run.json` Git blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; completed `2026-12-20T20:18:54.038604Z`; latest source trading date `2026-12-18`; 10/10 symbols; zero new events; deployed engine pin `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; raw data persisted=false.
- `data/shadow/shadow_predictions.jsonl` Git blob SHA `b0acedac7f0824c503040211e39ae280da1e946a`. Existing independent audit `data/shadow/independent_audit.json` blob SHA `8344710f20407a649c412d50df4c778adeada987`: 350 events (120 forecasts, 220 gate audits, 10 settlements), zero errors, zero reconstruction mismatches, ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`, PASS_LEDGER_INTEGRITY. This is structural integrity only, not accuracy certification; audit file is carried forward, not newly recomputed in this run.
- Challenger scorecard blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: zero matured candidate forecasts; 48 predeclared comparisons; all candidate accuracy, bootstrap and paired benchmark results remain not tested.
- Prior one-session diagnostic remains 60.0% (6/10), one target-date cluster, PRELIMINARY/LOW POWER; not a new result and not predictive superiority.
- No new settlements or GATE_AUDIT events verified.

## Data source and rights
- Direct web retrieval of `https://api.tejhq.dev/v1/status` failed on this run. Latest repository source date remains 18 Dec 2026; no newer trading date inferred and no trigger updated. Corporate-action absence was not inferred.
- TejHQ terms `https://tejhq.dev/data-terms`, revision 2026-11-26, were freshly read. They state no NSE/BSE/NSE Indices licence; TejHQ cannot grant exchange rights; personal-use research/backtesting/paper shadow is within TejHQ terms; raw data redistribution and product/business use are not permitted under self-serve terms. Exchange-level rights remain independently unconfirmed. Results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- Historical workflow `.github/workflows/model-proof-historical-tournament.yml` blob SHA `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4` was inspected. It pins the forecast engine but contains no explicit pre-download exchange-rights approval guard. The tournament was not dispatched; no raw data was downloaded. Historical collection remains BLOCKED until a default-deny guard is separately reviewed and rights conditions are demonstrably satisfied.
- No paid/restricted data, new credentials, authorization request, or rights flag change.

## Acceptance snapshot
| Gate | Status | Evidence |
|---|---|---|
| PR #171 three-barrier CI | PASS on draft PR branch only | run 50962099202 |
| PR #171 live release identity | FAIL | run 50962099184; stale expected SHA vs healthy deployed SHA |
| Main three-barrier recovery | FAIL | run 51842119200; aggregator received false/false/false |
| Render deploy pins | PASS | current deploy list exact commits above |
| Shadow ledger integrity | PASS (last stored independent audit; not rerun) | 350 events; SHA-256 above |
| One-session directional accuracy | PRELIMINARY / LOW POWER | 6/10 = 60.0%; one date cluster |
| Candidate paired superiority | NOT PROVEN | 0 matured / 48 comparisons |
| Historical tournament | BLOCKED | no fail-closed pre-download rights guard |
| Monthly top-50 scenario matrix | NOT TESTED | no accepted PIT rights-cleared price source |
| Opening-gap accuracy | NOT TESTED | no verified current opens/previous closes and no eligible pre-open match |
| 21/60/126/252-session maturity | BLOCKED / NOT PROVEN | not matured / diagnostic horizons beyond deployed API where applicable |
| External human review | NOT PERFORMED | computational checks are not human certification |

## Next actions and residual risk
1. Keep PR #171 draft and unmerged; separately reconcile the live release SHA expectation and require exact-head checks before any merge consideration.
2. Diagnose why main barrier validation outputs are false; use artifacts/logs rather than relying on green job-level conclusions.
3. Keep historical collection closed until a default-deny rights guard is implemented and tested; do not change authorization.
4. Retry TejHQ status/action feed next hourly check; update trigger only once if a newer trading date is positively verified.
5. Continue immutable settlement only with complete price and action data; no backfills or rewrites.
6. Keep scenario, opening-gap and long-horizon claims NOT TESTED / NOT PROVEN until actual evidence exists.

No merge, deployment, paid service, restricted-data access, raw-data persistence, authorization request or investment execution. Every decision remains NO_TRADE.
