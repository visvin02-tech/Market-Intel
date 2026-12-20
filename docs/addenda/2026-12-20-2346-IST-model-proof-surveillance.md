# MarketIntel model-proof surveillance — 2026-12-20 23:46 IST

Classification: PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. Decisions remain NO_TRADE. Spend: $0.

## Verified repository state
- Research branch: research/model-proof-framework-2026-12-16.
- Previously observed research head: ae9a162c19a873fa36a163ca7cf06700d1ea35ed; this run verified the branch exists and fetched its current tracked artifacts. PR #155 remains the designated unmerged research PR; no merge or deployment performed.
- Shadow latest_run.json blob SHA: fc2aefd00bcd3d57342e504faf45212f41b46501.
- Shadow ledger blob SHA: b0acedac7f0824c503040211e39ae280da1e946a.
- Challenger scorecard blob SHA: df5c7340456d4af84aebcf594d08349082f2f6b4.
- latest_run.json records completed_at_utc 2026-12-20T12:23:02.783588Z; latest_trading_date 2026-12-18; 120 forecasts, 220 gate audits, 10 settlements, 350 total events; ledger audit VALID; 60 new events appended; raw_market_data_persisted=false; trading_authorized=false.
- Candidate scorecard has 48 predeclared comparisons; candidate_forecasts_with_matured_settlements=0. All 48 comparisons are NOT_TESTED_NO_MATURED_CANDIDATE_FORECASTS, n=0, date_clusters=0, Holm-adjusted p=1.0. Accuracy percentages are N/A, not 0%.
- Do not attach old settlements to new candidate forecasts; preserve exact forecast_id matching.

## Workflow evidence
- PR-head workflow run 50642670113, Public-source India market model tournament: completed success; job core-eod-holdout completed success; artifact id 17372314749, digest sha256:dbf3ed90ce71a180fe22486062bed9900083c0abe50a82165aa1dc4d62e5d0ba, head SHA ae9a162c19a873fa36a163ca7cf06700d1ea35ed. The wrapper's success is not evidence of a completed rights-gated historical tournament; prior workflow evidence records actual data collection skipped because MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false.
- Workflow run 50642095456: all three recovery barriers and final status job completed success.
- PR-head bounded workflows 50642670127, 50642670114, 50642670253, 50642670163, 50642670125, 50642670171 and 50642670140 completed success per commit workflow listing.
- Research branch remains separate from production.

## Live Render
- marketintel-forecast-engine service srv-dcai65p7lnhs73bkr7ng is on Render free plan, not suspended.
- Latest live deployment dep-dce26ogn74is738pe56g is status live and commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636. No secrets or environment values read. No deployment initiated.
- Existing public IP allowlist configuration was observed but not changed.

## Data status and rights
- Direct status endpoint https://api.tejhq.dev/v1/status was not accessible through this run's web retrieval; no newer trading_date is verified and no trigger was pushed.
- TejHQ terms page updated 2026-11-26: https://tejhq.dev/data-terms. It explicitly limits free use to personal research/paper shadow, says TejHQ has no NSE/BSE/NSE Indices licence, and prohibits raw-data redistribution. All use remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- TejHQ documentation says free Hugging Face parquet is cut off at the end of the month before last; adjusted-price API needs a free key; current bulk parquet endpoint requires paid Retail/Pro access. No paid access used.
- New public source-screening leads: SEBI circular dated 2022-02-25 https://nsearchives.nseindia.com/web/sites/default/files/inline-files/SEBI_Circular_25022022_1.pdf; SEBI research-data policy circular dated 2024-12-20 https://www.sebi.gov.in/web/?file=https%3A%2F%2Fwww.sebi.gov.in%2Fsebi_data%2Fattachdocs%2Fdec-2024%2F1734693561713.pdf; NSE research-data list dated 2025-07-28 https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Data%20list%20under%20NSE%20Data%20Sharing%20Policy%20for%20Research%20and%20Analysis_20250728.pdf; BSE information products tariff https://www.bseindia.com/downloads1/Information_Products_Pricing_Sheet.pdf. These are leads for identifying explicitly free, downloadable, research-eligible datasets; they do not automatically establish a full adjusted daily equity history or blanket reuse rights. No restricted dataset accessed and no authorization requested.

## Acceptance and next action
- Engineering bounded checks: PASS.
- Shadow ledger structural audit: PASS as recorded by latest_run.json; not an accuracy certificate.
- Candidate directional accuracy: NOT TESTED; 0 matched matured candidates / 48 comparisons.
- Historical predictive superiority and untouched confirmatory holdout: NOT PROVEN/BLOCKED by rights-gated data collection.
- Full scenario matrix, portfolio economics, and independent external human review: NOT TESTED / NOT PERFORMED.
- Existing deployed API test_size=80 defect for 21/60-session validation folds remains; do not weaken minimum criteria.
- Next: recheck status endpoint and ledger next run; only trigger once for a verified new source trading date. Investigate SEBI/NSE research-data basket for clearly free eligible datasets and terms. Improve scorecard zero-sample accuracy schema and settlement lifecycle without rewriting forecasts or attaching unrelated outcomes. Keep research changes unmerged and undeployed.
