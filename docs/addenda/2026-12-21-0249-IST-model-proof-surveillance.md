# 2026-12-21 02:49 IST — scheduled MODEL-PROOF surveillance

## Verified repository and CI state

- PR #155 remains OPEN, mergeable, UNMERGED. Exact current head: `d6d3ab3cd728c2c53d41e5985e0092f0bfa5136c`; base/main: `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Corrected prospective shadow workflow 50674816327 ran on scorer-fix commit `9c2532ffbfdce5b71602a0d325f7964b74593c43`. Job 156366819608 and all steps completed SUCCESS, including append-only ledger tests, leakage-aware challenger/scorer tests, frozen shadow runner, scorecard generation, independent ledger audit and derived-only artifact publication. Artifact 17385731970 SHA-256 `3b66182e37b393db25a5f4677b52a7296013eedd669cdfca1ab48b29f2ca0b96`.
- Current `data/shadow/latest_run.json` blob `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: completed 2026-12-20T20:18:54Z; source date 2026-12-18; 350 ledger events (120 forecasts, 220 gate audits, 10 settlements); zero errors; 0 new events and 0 gate audits appended. Pinned engine `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; model code hash `e3cc61fac8c25cf5aefafe627fac4264a184f936838271a4c87a6ebda64816d4`; raw market data persisted=false.
- Current scorecard blob `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 0 matched matured challenger forecasts; predeclared family 48; candidate directional accuracy and confidence intervals N/A; all comparisons NOT_TESTED. The scorecard code now has explicit zero-sample and positive-sample direction diagnostics; the full scorer workflow step passed in 50674816327. No accuracy claim or model promotion.
- Current Render forecast-engine service `srv-dcai65p7lnhs73bkr7ng` is not suspended; latest LIVE deploy `dep-dce26ogn74is738pe56g` runs exactly `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. Research branch remains separate and undeployed.
- New PR-head workflow runs observed at 50674980581, 50674980610 and related run IDs returned conclusion `action_required` with no jobs exposed; no test result inferred from those runs.

## Data freshness and rights

- TejHQ public documentation still shows last ingest 2026-12-18, published 2026-12-19 01:53 IST. Direct `https://api.tejhq.dev/v1/status` retrieval failed in this run (web endpoint inaccessible; runtime DNS lookup transiently failed). Latest recorded date remains 2026-12-18; no trigger update or new collection was made.
- Current TejHQ docs distinguish keyless raw OHLCV/actions/status from adjusted-price endpoint requiring a free API key; bulk latest-close parquet requires Retail/Pro. No key, credentials or paid access requested. Free Hugging Face history ends at the month before last. Source terms updated 2026-11-26 continue to restrict TejHQ data to personal use, prohibit raw redistribution, and state no NSE/BSE exchange licence; all outputs remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- NSE's public research-data list identifies daily security-wise OHLC/turnover reports and historical reports in its first basket. The NSE Data for Research programme is separate and restricted to approved academic/non-commercial research projects. Neither establishes free, complete, adjusted, PIT-universe 2010–2026 data for this private tournament. No authorization requested; no chargeable data accessed.
- Sources: https://tejhq.dev/docs ; https://tejhq.dev/data-terms ; https://huggingface.co/datasets/tejhq/indian-markets ; https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Data%20list%20under%20NSE%20Data%20Sharing%20Policy%20for%20Research%20and%20Analysis_20250728.pdf ; https://betanseapi.nseindia.com/static/research/initiatives-data-for-research

## Acceptance

- PASS: corrected shadow workflow tests and run steps; current structural ledger audit recorded VALID; exact Render deployed SHA verified.
- NOT PROVEN: challenger accuracy (0 matured matches), historical predictive superiority, 21/60-session deployed fold adequacy.
- BLOCKED: rights-compliant full historical holdout and fresh source status/date check.
- NOT TESTED: full scenario matrix, sector/index scenario labels, full portfolio economics, mature 126/252-session prospective outcomes.
- NOT PERFORMED: independent external human review. Computational audit is not human certification.

No frozen forecasts or settlement identities were modified. No raw market data was committed. No merge, deployment, rights-gate override, credentials request, spending or investment execution. All decisions remain NO_TRADE.
