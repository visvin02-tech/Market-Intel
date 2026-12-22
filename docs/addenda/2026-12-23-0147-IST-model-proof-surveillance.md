# MarketIntel MODEL-PROOF surveillance — 2026-12-23 01:47 IST

## Repository and workflows
- Main ref inspected: `d8a4d43d20b173d5eeb8d9e8e255453ef1df88b1` (previously recorded main HEAD; workflow run below is newer evidence).
- PR #155 remains merged per repository history. PR #168 and #169 remain open; PR #170 and #171 remain open drafts; PR #172 is documentation-only draft. Current issue snapshots were retrieved from GitHub.
- Main push workflow run #1064, run ID `51133713558`, completed FAILURE: https://github.com/visvin02-tech/Market-Intel/actions/runs/51133713558
- Jobs 1/2/3 completed SUCCESS; final consolidation job `157913680316` failed.
- Job logs show all three barriers ran the full suite and each reported 221 passed, 1 failed. The same failure is `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`: assertion expects live app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` literally inside the dynamic event-aware expression `github.event_name == 'pull_request' && '8cb3cd113dd94df99a8ac8cf12649f8c6135974d' || github.sha`. This is the stale test contract described in PR #171, not a new application failure.
- Each of barriers 1 and 2 had no `barrier-results/` artifact because the full suite failed before result files were written. Barrier 3 diagnostics artifact ID `17578974974`, ZIP SHA-256 `aa5d178e53f4cc8b033bb96e4558484abbbfbf87e864e54bb16be2750c2c26ef`. No unchanged rerun, merge, or deployment performed.
- Current main workflow files still restrict push triggers to `research/model-proof-framework-2026-12-16`; PR #170 proposes adding main. Main shadow workflow blob SHA `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; historical workflow blob SHA `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`.

## Render
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng` remains LIVE on `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deploy `dep-dce26ogn74is738pe56g`.
- Main application service `srv-dc7rcbvlk1mc73fk1j1g` remains LIVE on `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, deploy `dep-dckcbg56e07s73fj0r9g`.
- No secrets or environment values read; no deployment initiated.

## Prospective shadow and data
- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; latest recorded source trading date 2026-12-18; completed 2026-12-20T20:18:54Z; 350 events (120 forecasts, 220 gate audits, 10 settlements), zero new events, zero gate audits appended, raw data persistence false, trading_authorized false, engine pin exact.
- Ledger file blob SHA `dd3786362f78a7274f60100dbd9699ed85fcafa1` (content inspected; raw bars were not exposed in this addendum). Prior ledger structural audit reports 350 events and zero errors; this run did not independently rerun that script because no local checkout/runtime execution was available.
- Direct TejHQ status URL https://api.tejhq.dev/v1/status was attempted through web open and returned an access error. Search results from 2026-12-23 describe keyless OHLCV/snapshot/actions/status and free-key adjusted/delivery/symbol endpoints, but do not provide today's actual `trading_date`. Therefore source freshness/action feed remains BLOCKED / NOT VERIFIED; no trigger, settlement, or corporate-action inference was made.
- TejHQ docs: https://tejhq.dev/docs ; terms: https://tejhq.dev/data-terms. Personal research only; exchange-level reuse rights remain unconfirmed. No paid endpoint or credentials used.

## Acceptance
- PASS: exact Render deployment identities inspected; repository workflow files inspected; PR issue metadata inspected; three recovery barrier jobs completed successfully.
- FAIL: full-suite validation in all three barriers due to the single stale production SHA assertion; final consolidation failed.
- BLOCKED: main-branch activation of shadow/historical push workflows; current TejHQ trading-date/action freshness.
- NOT TESTED: fresh shadow settlements, historical tournament, scenario matrix, strict Jan–Jun→July test, untouched confirmatory holdout, date-cluster bootstrap/Holm inference, full cost-aware portfolio simulation.
- NOT PROVEN: predictive superiority and prospective 126/252-session outcomes.
- External human review: NOT PERFORMED. Computational audits are not human certification.
- All results PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; $0; NO_TRADE. No rights-gate change, merge, deployment, or investment execution.

## Next actions
1. Review PR #171 exact-head checks; do not merge without approval.
2. Review PR #170 exact-head checks and workflow-dispatch proof; do not merge without approval.
3. Preserve the closed data-rights gate and deployed engine SHA.
4. Retry source status on next scheduled run; trigger at most once only after a newer trading date is actually verified.
