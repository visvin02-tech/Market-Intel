# 2026-12-24 07:42 IST — MODEL-PROOF surveillance

## Repository and PR state

Repository: visvin02-tech/Market-Intel; default branch main. PR #155 is CLOSED/MERGED at head 68a65bb20c65750968db17ce7167c6ce9492a539, merge commit 731d98fdc8abfc8931c1b5adb33c666826143126. This is historical governance state; no new merge was performed.

PR #170 remains OPEN, DRAFT, mergeable, head 67012dc59d8abbbf64ce32714352b40afc6fcb54. It adds main to the push branch filters of both shadow and historical tournament workflows. The actual workflow files on main still list only research/model-proof-framework-2026-12-16. Main-branch push activation therefore remains BLOCKED. No workflow dispatch, merge, or trigger update was performed.

PR #180 remains OPEN, DRAFT, unmerged, exact head f896017cd07908c72d65212ac94428538fd7e341. Exact-head runs:
- Three-barrier recovery #51450468428: all three barriers and final aggregator PASS; job IDs 158990341495, 158990907558, 158991349075, 158991895284.
- Live production acceptance #51450468491: PASS; job 158996665440.
- IPO route smoke #51450468489: PASS.
- Isolated forecast-service smoke #51450468333: CANCELLED, jobs list empty. It is not a PASS.
PR #180 changes only the expected PR-event deployment SHA from 8cb3cd113dd94df99a8ac8cf12649f8c6135974d to 934af443d0e3ccb8f1d91471351f53c76b9bcfa5; main-push expectation remains github.sha.

PR #181 remains OPEN/DRAFT and unmerged at head 2b0fcba03ba1efbaae71ac58c1bba013666d208b. This addendum is appended to that documentation branch; no merge or deployment.

## Render deployment identity

Read-only Render deployment listings:
- Main application service srv-dc7rcbvlk1mc73fk1j1g: LIVE deployment dep-dckcbg56e07s73fj0r9g, SHA 934af443d0e3ccb8f1d91471351f53c76b9bcfa5.
- Forecast engine service srv-dcai65p7lnhs73bkr7ng: LIVE deployment dep-dce26ogn74is738pe56g, exact pinned SHA 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636.
- Research endpoint service srv-dcidcj7lot8c73adfa8g: LIVE deployment dep-dcidhitbedkc73ego4q0, SHA 1205f3dc69629eb9095812a8f9da2e5f853024ce.
No secrets or environment values inspected. No deploy, service setting, database, or network change.

## Main-branch workflow files

- .github/workflows/model-shadow-validation.yml blob SHA c6b884c724d925b1f1fd7d61c485e54c66908e1c: push branches only research/model-proof-framework-2026-12-16.
- .github/workflows/model-proof-historical-tournament.yml blob SHA 21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4: push branches only research/model-proof-framework-2026-12-16.
Both retain workflow_dispatch. Main activation remains blocked pending approval and merge of the branch-filter correction; no dispatch was attempted.

## Shadow and challenger evidence

- data/shadow/latest_run.json blob SHA aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e; completed 2026-12-20T20:18:54Z; latest trading date 2026-12-18; pinned engine 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636; source TejHQ keyless EOD API; raw_market_data_persisted=false.
- Ledger: 350 events, 120 frozen forecasts, 220 gate audits, 10 settlements; 0 new events and 0 gate audits in the latest recorded run.
- data/shadow/independent_audit.json blob SHA 8344710f20407a649c412d50df4c778adeada987: PASS_LEDGER_INTEGRITY; 0 errors; 0 input reconstruction mismatches; ledger SHA-256 c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f. Audit explicitly does not certify predictive accuracy; external human review NOT_PERFORMED.
- data/shadow/challenger_scorecard.json blob SHA 579bdfa624cecb070b95f1cb8b6fd1e4b2af4263: 0 matured candidate settlements, 48 predeclared comparisons, unique forecast origins 0. Directional accuracy is null/NOT TESTED, not 0%. Bootstrap date clusters 0; confidence intervals NOT TESTED; candidate acceptance NOT PROVEN. Candidate probability abstentions and forecasts are retained in the scorecard and must not be silently discarded.
- No matured prospective accuracy percentage, ROC-AUC, calibration estimate, or confidence interval is supportable from zero eligible outcomes.

## Data source and rights

Fresh public TejHQ terms page retrieved 2026-12-24; it states last updated 2026-11-26. URL: https://tejhq.dev/data-terms. TejHQ says its code MIT licence does not cover data, it holds no NSE/BSE/NSE Indices licence, personal research is permitted, raw-data publication/redistribution is prohibited, and exchange terms apply independently. Treat all outputs PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

Fresh API docs: https://tejhq.dev/docs. Keyless endpoints include OHLCV, snapshot, actions and status. Adjusted-price access requires a free key; latest-close bulk downloads are Retail/Pro paid features. No key was requested, no paid endpoint accessed, no restricted source used.

Direct https://api.tejhq.dev/v1/status lookup remains inaccessible in this run. Search-indexed third-party status claims are not accepted as authoritative source trading_date evidence. The repository's latest recorded date is 2026-12-18. No trigger update, forecast run, settlement, or corporate-action absence inference was made. Opening-gap scoring NOT TESTED: no verified source open/previous-close and no eligible pre-open frozen forecast set retrieved.

## Acceptance and next actions

PASS: PR #180 exact-head recovery barriers and final aggregator; PR #180 live production acceptance; main, forecast and research Render deployment identities; shadow ledger structural integrity.

BLOCKED: main push activation for both model-proof workflows; fresh TejHQ status/action-feed confirmation; isolated forecast-service smoke is CANCELLED, not passed.

NOT TESTED: historical top-50 tournament and strict monthly scenario matrix; January–June to July forward test; opening-gap accuracy; sector/index strata without verified source labels; full chronological portfolio economics; date-cluster bootstrap and Holm inference on matured candidate outcomes.

NOT PROVEN: predictive superiority and prospective candidate accuracy. 126/252-session outcomes that do not mature remain NOT PROVEN.

Engine defect remains: deployed API max horizon 60 sessions and hard-coded test_size=80 yields too few validation origins for 21/60-session folds. Do not weaken sample criteria; a separate research patch is required and must not be deployed without approval.

External human review: NOT PERFORMED. Independent computational audits are not human certification.

No merge, deploy, workflow dispatch, trigger update, rights/authorization change, raw data persistence, spending, trade, broker order or IPO application. Every decision remains NO_TRADE.
