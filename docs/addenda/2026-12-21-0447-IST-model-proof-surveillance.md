# 2026-12-21 04:47 IST — scheduled MODEL-PROOF surveillance

## Repository, workflow and deployment verification

- Research branch PR #155 head confirmed from the latest branch logbook at `d6d3ab3cd728c2c53d41e5985e0092f0bfa5136c`; main/base recorded as `62c1b52488922173495cfd00c9edd06d38bdc3e2`. PR remains open and unmerged; no merge or deployment.
- Latest prospective shadow workflow inspected: run 50674816327, job 156366819608, all 11 execution steps completed successfully. Steps included pinned engine source retrieval, append-only tests, challenger/scorer tests, frozen shadow runner, matured-only scorecard, independent ledger audit and derived-only artifact publication.
- Workflow artifact 17385731970 SHA-256: `3b66182e37b393db25a5f4677b52a7296013eedd669cdfca1ab48b29f2ca0b96`. The run was on scorer-fix commit `9c2532ffbfdce5b71602a0d325f7964b74593c43`. No newer push workflow run was found for the last recorded PR head.
- Historical tournament run 50642670113: bounded test step passed; the external collection step was SKIPPED by the unchanged source-rights approval gate. This is not a completed historical holdout.
- Render forecast-engine service `srv-dcai65p7lnhs73bkr7ng` is active/not suspended. Latest LIVE deployment `dep-dce26ogn74is738pe56g` remains at exact deployed SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, service plan Free, Singapore. No secret/environment values were accessed.

## Shadow ledger and accuracy

- Ledger blob SHA: `b0acedac7f0824c503040211e39ae280da1e946a`; 350 events = 120 forecasts, 220 gate audits, 10 settlements. Latest-run blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; source trading date 2026-12-18; zero new events and zero new gate audits; recorded independent structural audit VALID with zero errors; raw data persisted=false.
- 60 forecast events contain candidate probabilities across horizons 1, 5, 21, 60, 126, 252. All 10 matured settlements are horizon 1 and none match a candidate forecast ID. Matched matured candidate forecasts = 0.
- Scorecard blob SHA: `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`; 48 predeclared candidate comparisons remain `NOT_TESTED_NO_MATURED_CANDIDATE_FORECASTS`; all eligible counts are 0; directional accuracy, balanced accuracy, MCC, Brier skill and confidence intervals are N/A. Candidate probability abstention counts are preserved. Do not interpret Holm placeholder values as inferential evidence when there are no matched observations.
- Accuracy conclusion: challenger directional accuracy is N/A, not 0%. No pooled or symbol-level challenger superiority claim is supported. Historical superiority remains NOT PROVEN; the separate AXISBANK 252-session 1/10 diagnostic remains adverse and LOW_POWER, not a certified prospective settlement.

## Current source and rights research

- Fresh public search on 2026-12-21 confirms NSE's Data for Research page, updated 2026-11-04, says access is for approved research projects and limits data to academic and non-commercial use; a Data Seeking Request Form is required. This route is not an established no-authorization path for this private personal project. No request was made.
- NSE's separate Raw Data for Research portal describes selecting a dataset/year and preparing EOD CSV files, but the public page does not by itself establish a zero-cost entitlement, full historical coverage, adjustment semantics, PIT universe, action completeness or unrestricted private use. Treat as UNVERIFIED; no download performed.
- NSE's 2025 research-data list classifies some first-basket reports as freely available or available at cost for voluminous datasets. NSE's 2026 pricing page continues to list chargeable EOD/historical products. Do not assume the complete tournament dataset is free.
- TejHQ docs say the latest-close bulk parquet feature is for paid Retail/Pro; adjusted-price endpoints require a free API key; the public Hugging Face copy is delayed to the end of the month before last. No key requested and no paid route used. TejHQ terms last updated 2026-11-26; all TejHQ-derived outputs remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; exchange-level rights remain independently unconfirmed.
- Direct `https://api.tejhq.dev/v1/status` was inaccessible to the web retrieval tool on this run. Repository latest date remains 2026-12-18. No trigger file was changed and no new shadow run was started; do not infer a new trading date or absence of corporate actions.

## Acceptance register

- PASS: scorer/shadow workflow execution and tests; structural ledger audit as recorded; exact Render deployed commit verification.
- NOT PROVEN: challenger accuracy; historical predictive superiority; long-horizon prospective outcomes; adequate deployed 21/60-session validation folds.
- BLOCKED: rights-compliant complete adjusted PIT historical dataset and fresh TejHQ source status.
- NOT TESTED: full January–June to July and monthly walk-forward scenario matrix; complete sector/event scenario strata; full chronological portfolio economics.
- NOT PERFORMED: external independent human review. Computational audit is not human certification.
- All results: PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; $0 spend; no authorization bypass; no live execution; NO_TRADE.

## Next actions

1. Continue polling source status; trigger only once if a strictly newer trading date is actually returned.
2. Preserve immutable forecast IDs; score only exact-ID matured settlements with complete action/price verification.
3. Continue inspecting the NSE raw-data portal's dataset choices and terms without downloading or using chargeable/restricted data; require explicit zero-cost and permitted-use evidence before collection.
4. Complete per-symbol/horizon/month/scenario coverage and independent recomputation only when eligible data/outcomes exist.
5. Keep the 21/60-session test-fold defect visible; do not weaken minimum sample rules.
6. Do not merge PR #155 or deploy research code without explicit approval.

Sources checked this run:
- https://api.tejhq.dev/v1/status (retrieval inaccessible)
- https://tejhq.dev/docs
- https://tejhq.dev/data-terms
- https://huggingface.co/datasets/tejhq/indian-markets
- https://data.nseindia.com/raw-data
- https://www.nse.in/static/research/initiatives-data-for-research
- https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Data%20list%20under%20NSE%20Data%20Sharing%20Policy%20for%20Research%20and%20Analysis_20250728.pdf
- https://www.nse.in/static/nse-data-and-analytics/data-information-vending
- https://www.sebi.gov.in/legal/circulars/dec-2024/policy-for-sharing-data-for-the-purpose-of-research-analysis_90088.html
