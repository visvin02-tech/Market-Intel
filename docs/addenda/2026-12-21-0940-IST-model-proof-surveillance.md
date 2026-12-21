# 2026-12-21 09:40 IST — MODEL-PROOF surveillance

## Verified repository and workflow state
- Research branch exists: `research/model-proof-framework-2026-12-16`. PR #155 remains the active research-only change; no merge or deployment authorized.
- Exact-head workflow set associated with research commit `d5a00cbc4194475347a426379dc379ea24987309`: model-proof 50700084953 PASS; challenger 50700084836 PASS; recovery 50700084771 PASS; public-source tournament wrapper 50700084749 SUCCESS; isolated forecast smoke 50700084765 FAIL; production acceptance smoke 50700085062 FAIL. Tournament's data collection/strict holdout step was skipped at the existing rights gate. The two smoke failures remain previously diagnosed; no unchanged rerun.
- Current Render deploys independently confirmed: forecast engine `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` LIVE (deploy `dep-dce26ogn74is738pe56g`); research endpoint `1205f3dc69629eb9095812a8f9da2e5f853024ce` LIVE; main app `8cb3cd113dd94df99a9ac8cf12649f8c6135974d` LIVE. No secrets or environment values read.

## Shadow ledger
- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: latest trading date 2026-12-18; 350 events (120 forecasts, 220 gate audits, 10 settlements); zero new events; structural audit VALID with zero errors.
- Ledger structural hash from the recorded independent audit: `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`.
- Candidate scorecard remains zero exact-ID matured candidate outcomes and 48 comparisons NOT TESTED. Candidate directional accuracy is N/A, not 0%. Do not transfer legacy settlements to candidate IDs.
- TejHQ direct status endpoint retrieval failed in this run. The repository source date is not newer than the latest recorded date; no trigger was changed. Corporate-action absence is not inferred.

## Data-rights screening
- TejHQ terms revision 2026-11-26: personal use only; exchange-level rights unconfirmed. No raw bars copied into repository/artifacts.
- NSE Data for Research is restricted to approved academic/non-commercial projects; no request made. NSE Raw Data for Research portal offers EOD CSV, but its presence does not establish permission for automated shadow/backtest use. NSE data-sharing policy routes researcher requests through EPR and may apply approved pricing. References: https://www.nse.in/static/research/initiatives-data-for-research ; https://data.nseindia.com/raw-data ; https://www.nseindia.in/static/market-data/nse-data-policy
- NSE Index Historical Data terms dated 2026-12-07 describe free downloads but prohibit automated requests that degrade the service and require compliance with upstream exchange publication terms: https://index.nsehistoricaldata.co.in/terms. Not adopted as an automated feed.
- TejHQ docs: https://tejhq.dev/data-terms ; https://tejhq.dev/docs . Free adjusted endpoint requires a free key; no key requested. Paid bulk endpoints excluded.

## Acceptance
- PASS: bounded engineering tests and structural ledger audit as recorded above.
- BLOCKED: complete rights-compliant historical adjusted point-in-time dataset and independently verified exchange rights.
- NOT PROVEN: historical superiority, challenger accuracy, prospective predictive reliability.
- NOT TESTED: full monthly/scenario matrix, sector/index validation, full portfolio economics, date-cluster bootstrap/Holm-confirmatory family on a valid holdout.
- NOT PROVEN: 126/252-session prospective maturity.
- NOT PERFORMED: external independent human review. Computational audit is not human certification.
- Known deployed API defect remains: hard-coded test_size=80 yields inadequate 21/60-session test origins. Separate research patch only; do not weaken minimum samples or deploy.

## Controls and next action
$0 spend; no NSE authorization request; no restricted/chargeable data; no merge, deployment, DB/secret/security change, live trade or IPO application. Every decision NO_TRADE. All TejHQ-derived outputs PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
Next: retry source status on the next hourly run; preserve forecast IDs; settle only complete, matured outcomes with verified action handling; continue scenario engineering only where lawful source coverage exists; retain open gates in the 2026-12-28 acceptance pack.
