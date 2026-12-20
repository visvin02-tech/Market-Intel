# MarketIntel model-proof surveillance — 2026-12-21 00:42 IST

## Scope and safety
- Research/shadow only; every decision remains NO_TRADE.
- Spend: $0. No credentials, paid data, paid services, restricted endpoints, rights-gate changes, merges, or production deployments.
- TejHQ-derived evidence remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No raw market bars were persisted or redistributed.

## Verified repository and shadow state
- Repository: visvin02-tech/Market-Intel; research branch: research/model-proof-framework-2026-12-16.
- Latest workflow artifact inspected: run 50642670113, artifact marketintel-core-eod-holdout-20261214, digest sha256:dbf3ed90ce71a180fe22486062bed9900083c0abe50a82165aa1dc4d62e5d0ba. Artifact metadata identifies head SHA ae9a162c19a873fa36a163ca7cf06700d1ea35ed.
- Historical workflow job core-eod-holdout completed; source-rights approval check passed, but external EOD collection step was SKIPPED. Therefore no strict 2025–2026 holdout result was produced.
- Shadow ledger blob SHA: b0acedac7f0824c503040211e39ae280da1e946a; 350 JSONL events: 120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT.
- Latest run metadata blob SHA: fc2aefd00bcd3d57342e504faf45212f41b46501; last recorded trading date 2026-12-18; 60 new events appended; 10 symbols loaded/requested; raw_market_data_persisted=false; rights status PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED.
- Challenger scorecard blob SHA: df5c7340456d4af84aebcf594d08349082f2f6b4. It records 60 candidate forecasts, zero matched matured candidate settlements, 48 comparisons, all NOT_TESTED_NO_MATURED_CANDIDATE_FORECASTS. Directional accuracy is N/A, not 0%.
- Independent ledger audit recorded VALID with 350 events and zero errors in latest_run.json. This is structural integrity only, not predictive accuracy certification.
- Recomputed ledger relationship check: 60 FORECAST events with candidate probabilities; none has a SETTLEMENT with the same forecast_id. Do not attach the 10 legacy settlements to these forecasts.

## Public-source and rights screening
- TejHQ status endpoint https://api.tejhq.dev/v1/status was not retrievable in this run. No newer trading date was verified; no trigger was written. Retain 2026-12-18 as latest recorded date and retry on the next run.
- TejHQ terms page (https://tejhq.dev/data-terms, last updated 2026-11-26) says raw data may not be redistributed, exchange-level rights are not granted by TejHQ, and the data is provided without warranty.
- NSE Data for Research page (https://www.nse.in/static/research/initiatives-data-for-research), updated 2026-11-04, says research access is for approved academic/policy research projects and requires a request form. This is not an automatic free-data route for this private personal project; no application or authorization was sought.
- NSE Data Sharing Policy list (https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Data%20list%20under%20NSE%20Data%20Sharing%20Policy%20for%20Research%20and%20Analysis_20250728.pdf) identifies daily security-wise OHLC/price-volume and historical reports in the first basket. NSE security-wise archive (https://www.nseindia.in/report-detail/eq_security) exposes a CSV download interface. These observations do not establish a reusable, complete, adjusted, point-in-time 2010–2026 top-50 dataset with corporate actions and timestamps. No data was collected from these pages.
- TejHQ README (https://huggingface.co/datasets/tejhq/indian-markets) says adjusted prices and symbol history require a free API key; free bulk dataset is delayed and the data licence is distinct from the MIT pipeline code. No key was requested or used.

## Deployment
- Render forecast engine service srv-dcai65p7lnhs73bkr7ng: latest deployment dep-dce26ogn74is738pe56g is LIVE on commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636 (2026-12-11 16:24:32Z). Service remains free plan, Singapore region, public ingress 0.0.0.0/0. No configuration changed. Public ingress/authentication remains a security review item; no security changes made.
- No research code was deployed or merged.

## Acceptance
- Bounded historical workflow tests: PASS.
- Historical data collection/strict holdout: BLOCKED/SKIPPED by source-rights approval gate.
- Shadow ledger structural integrity: PASS (latest recorded independent audit).
- Challenger directional accuracy: NOT TESTED; no matured matching candidate settlements.
- Historical predictive superiority: NOT PROVEN.
- Scenario matrix and complete portfolio economics: NOT TESTED.
- External human review: NOT PERFORMED. Computational audit is not human certification.

## Next actions
1. Retry TejHQ status and action feed; trigger only if a newer source trading date is verifiably returned.
2. Preserve exact forecast IDs and settle only after complete price/action coverage.
3. Add explicit directional-accuracy/coverage/abstention fields to zero-sample scorecard cells and implement per-symbol reporting before any matured score is claimed.
4. Continue investigating genuinely free, rights-compliant historical inputs; do not treat the NSE research application route as blanket access.
5. Keep long horizons BLOCKED/NOT PROVEN until matured; preserve NO_TRADE.
