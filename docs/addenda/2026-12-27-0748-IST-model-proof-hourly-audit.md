# MarketIntel MODEL-PROOF hourly audit — 2026-12-27 07:48 IST

## Verified engineering changes since 06:46 IST
- GitHub connector inspected the exact current main workflow files. Both `.github/workflows/model-shadow-validation.yml` and `.github/workflows/model-proof-historical-tournament.yml` still have push branch filters limited to `research/model-proof-framework-2026-12-16`; `main` is absent. Manual `workflow_dispatch` exists. No workflow was dispatched and no trigger file was changed.
- PR #186 head `da232c342f72bdd32cafc7d2782e27ca191b9664`: recovery run `52036636965` / run number 1204 completed SUCCESS with all three barriers and final aggregator successful. Its live production acceptance smoke `52036636967` succeeded. The separate forecast service smoke `52036636962` failed due JSONDecodeError on a non-JSON /health response; this was subsequently addressed on the other proposal branch.
- PR #187 head `0c05dc78559a98a9f754cbdd6abb116d4c1069cf`: forecast service smoke `52036657616` succeeded, but production acceptance smoke `52036657663` failed because it continued to expect release SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` while the live application reported `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. Recovery run `52036657632` final aggregator failed because Barrier 2's embedded test failed on the same stale SHA expectation. Barrier 1 and Barrier 3 jobs completed successfully; Barrier 2 job wrapper completed but its validation output was failure.
- Current main push recovery run `52036785838` / run number 1209: Barriers 1, 2 and 3 all completed successfully; final aggregator failed. This is not acceptance PASS.
- No PR was merged, no deployment triggered, and no code was written to production.

## Render deployment identity
- Main application service `srv-dc7rcbvlk1mc73fk1j1g`: latest live deploy `dep-dckcbg56e07s73fj0r9g`, commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, finished 2026-12-21T06:23:50.362998Z.
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: live deploy `dep-dce26ogn74is738pe56g`, exact pinned commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, finished 2026-12-11T16:24:32.126518Z.
- Both services remain on free plan and not suspended. No secrets/environment values were read.

## Fresh stored shadow and candidate scorecard inspection
- `data/shadow/latest_run.json` still records completed_at_utc `2026-12-20T20:18:54.038604Z`, latest_trading_date `2026-12-18`, 350 events (120 forecasts, 220 gate audits, 10 settlements), zero new events, raw_market_data_persisted=false, source rights PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED, trading_authorized=false.
- `data/shadow/independent_audit.json` fetched from main: status PASS_LEDGER_INTEGRITY; events 350; errors 0; input reconstruction mismatches 0; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. It explicitly says predictive accuracy NOT_CERTIFIED_BY_THIS_AUDIT and external human review NOT_PERFORMED. This is stored audit evidence; no new audit script run occurred in this check.
- `data/shadow/challenger_scorecard.json`: status NOT_PROVEN_NO_MATURED_CANDIDATE_FORECASTS; matured candidate settlements 0; eligible forecasts 0; unique forecast origins 0; maturity coverage 0%; directional accuracy null (NOT CALCULABLE, not 0%). Predeclared family size 48. All per-candidate bootstrap results NOT_TESTED_NO_MATURED_FORECASTS; Holm adjusted p defaults 1.0 and is not evidence of a completed test.
- The ledger contains historical GATE_AUDIT diagnostics, including a 126-session AXISBANK gate audit with 20 OOS predictions over four folds (five each), gate decision FAIL_OR_INCONCLUSIVE and LOW_POWER_NOT_PROVEN. This is not prospective settlement and does not establish independent historical predictive acceptance. 252-session candidate sample remains underpowered.
- Latest source date and action-feed state remain unverified: direct status URL open failed in web retrieval. Public TejHQ docs confirm /v1/status is keyless freshness endpoint and data is EOD, but this is not a successful status payload. No corporate-action absence inferred; no trigger/settlement performed.

## Public data-rights check
- TejHQ data terms search result dated current as of 2026-11-26: https://tejhq.dev/data-terms. It documents keyless status/OHLCV/snapshot/actions and states data is supplied without warranty; pipeline/API code licence does not confer exchange data rights. Treat outputs PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- TejHQ API documentation: https://tejhq.dev/docs; keyless endpoints are limited to OHLCV, snapshot, actions and status. Adjusted endpoint requires a free key; no key was requested or used. No paid endpoint accessed.

## Acceptance status
- PASS: Render deployment identities; PR #186 branch recovery barriers and final aggregator; PR #186 live production acceptance smoke; PR #187 isolated forecast service smoke; stored ledger integrity audit (stored evidence only); logbook and this addendum creation.
- FAIL: PR #187 production acceptance smoke and recovery Barrier 2 validation due stale expected app SHA; main run 1209 final aggregator.
- BLOCKED: main push-trigger coverage for shadow/historical workflows; TejHQ status/action feed freshness; current source trading date.
- NOT TESTED: fresh independent shadow audit execution; historical tournament; top-50 monthly scenario matrix; date-cluster bootstrap and Holm inference on matured forecasts; opening-gap scoring (Sunday); full portfolio simulation; independent predictive recomputation; external human review.
- NOT PROVEN: predictive superiority, 100% accuracy, and all unmatured 21/60/126/252-session prospective outcomes.

## Next actions and residual risk
1. Reconcile PR #186 and PR #187 on a common current base in a reviewed proposal; do not merge automatically. PR #186's green recovery/production checks are branch-specific, not proof that main is fixed.
2. Re-run bounded CI only after the corrected combined branch exists; preserve fail-closed production contract and verify exact deployment identity.
3. Resolve main workflow trigger branch coverage by review; do not change trigger file until a verified newer TejHQ trading_date exists.
4. Retry status and action endpoints on next scheduled check; no raw data persistence.
5. Run historical tournament only through the existing personal-research gate, retain derived artifacts only, and independently recompute. If data/rights gate blocks, preserve exact blocker.
6. Keep every decision NO_TRADE; no merge, deployment, spending, credential/authorization request, rights bypass, broker action or raw-data publication.

All results: PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0 spend. External human review NOT PERFORMED. Computational ledger audit is not human certification.
