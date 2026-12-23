# Model-proof surveillance — 2026-12-23 20:41 IST

## Verified repository and deployment state
- Main HEAD: b474c81c533ee3ff9cbb84ad2e57ff66f454f35b.
- PR #155 is closed and merged; head 68a65bb20c65750968db17ce7167c6ce9492a539.
- PR #168 open/non-draft head 0630a3101e4b8b81dce247b73151c3a74489079c; #169 open/non-draft head c1f21d02fd418462641a87742cfa098a622ba0e9 (forecast-engine deploy base); #170 draft head 67012dc59d8abbbf64ce32714352b40afc6fcb54; #171 draft head 4c59c94715e1b5981806d35b65bbd9084b0e6bfe (GitHub reports mergeable=false). PR #174 remains draft/open.
- Render latest live deploys: main 934af443d0e3ccb8f1d91471351f53c76b9bcfa5; forecast engine 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636; research endpoint 1205f3dc69629eb9095812a8f9da2e5f853024ce. No deploy initiated.

## CI correction to prior diagnosis
- Recovery run https://github.com/visvin02-tech/Market-Intel/actions/runs/51352440540: all three barrier jobs completed SUCCESS. Only final aggregator job failed. This corrects earlier summaries that described each barrier as failing.
- Production acceptance smoke run https://github.com/visvin02-tech/Market-Intel/actions/runs/51352440666 failed. Stale-SHA assertion remains unresolved; PR #171 is draft/non-mergeable. Exact-head corrected CI has not been demonstrated.
- Source refresh run https://github.com/visvin02-tech/Market-Intel/actions/runs/51362857630 completed success, but Refresh configured market/news adapters was SKIPPED. Do not count it as ingestion.

## Workflow activation and shadow state
- Both model-proof workflow definitions exist and are active, but their push filters still point only to research/model-proof-framework-2026-12-16. PR #170 remains draft. Main-branch activation is not proven.
- latest_run.json: latest trading date 2026-12-18; 350 events (120 forecasts, 220 gate audits, 10 settlements); 0 new events; 0 gate audits appended; engine pinned to 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636.
- Independent ledger audit PASS_LEDGER_INTEGRITY; zero hash errors and zero reconstruction mismatches; ledger SHA-256 c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f. This does not certify accuracy.
- Challenger scorecard: 48 predeclared comparisons; zero matured candidate forecasts; zero eligible directional observations; accuracy and confidence intervals null; bootstrap not tested; candidate acceptance not proven.

## Current public-source and rights check
- TejHQ terms updated 2026-11-26: https://tejhq.dev/data-terms. Personal-use only; no NSE/BSE/NSE Indices licence; exchange rights unconfirmed; raw redistribution prohibited. Free Hugging Face history runs through end of month before last. Latest-close bulk download is paid and excluded.
- Direct status endpoint https://api.tejhq.dev/v1/status could not be opened in this run. Current trading date and action-feed completeness remain unverified. No trigger update or settlement.
- TejHQ docs confirm EOD data only, no intraday opening feed. Historical opening-gap research requires verified open/previous close and a forecast frozen before the open. Opening accuracy remains BLOCKED/NOT TESTED.

## Acceptance
- PASS: PR #155 merged; three Render deploy identities live; shadow ledger integrity.
- FAIL/OPEN: production acceptance smoke and final recovery aggregator; stale-SHA correction not proven.
- BLOCKED: main workflow activation; source freshness/status and action-feed completeness.
- NOT TESTED: historical top-50 tournament, monthly strict-forward scenarios, regime matrix, bootstrap/Holm inference, portfolio economics and opening-gap accuracy.
- NOT PROVEN: prospective predictive skill and 126/252-session maturity.
- NOT PERFORMED: external human review.
- All results PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No raw data retained, spend, authorization request, merge/deploy or execution. Every decision NO_TRADE.

## Next actions
1. Repair PR #171 mergeability and run exact-head tests without weakening production SHA/ancestry safety.
2. Review PR #170 after workflow scope and rights gates are validated; do not activate on main without approval.
3. Retry documented TejHQ status endpoint within keyless rate limits; trigger at most once per new trading date.
4. Run historical tournament only if acquisition is rights-compliant and raw files remain ephemeral; publish derived scorecard and independent audit only.
5. Keep long horizons and opening accuracy blocked until outcomes mature and valid pre-event forecasts exist.