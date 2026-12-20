# MarketIntel MODEL-PROOF surveillance — 2026-12-20 09:45 IST

## Scope and controls
Read-only surveillance of PR #155, GitHub Actions, Render deployment records, shadow ledger metadata and public TejHQ documentation. No merge, deployment, credentials, paid access, raw-data download, database/security change, broker order or investment execution. Budget remains $0. All decisions remain NO_TRADE. TejHQ-derived results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## GitHub / CI
PR #155 is OPEN and UNMERGED: https://github.com/visvin02-tech/Market-Intel/pull/155. Branch: research/model-proof-framework-2026-12-16. Exact head for the latest 7 workflow runs is b65039136256705c79df68a83a0b485b717b97d1 (the 08:44 IST append-only logbook commit). Main/base SHA previously recorded as 62c1b52488922173495cfd00c9edd06d38bdc3e2; no new main-branch change was made in this run.
Seven pull_request workflows on exact head b65039136256705c79df68a83a0b485b717b97d1 completed successfully:
- Forecast service smoke 50574606558
- Production acceptance smoke 50574606578
- Historical model tournament 50574606569
- Three-barrier recovery 50574606540
- Model-proof framework tests 50574606567
- IPO pre-listing smoke 50574606563
- IPO Intelligence V2 50574606531
All seven conclusions SUCCESS. Historical tournament run https://github.com/visvin02-tech/Market-Intel/actions/runs/50574606569: job core-eod-holdout completed with dependency install, environment capture, compile/targeted tests and rights check PASS; historical collection/strict 2025–2026 holdout step SKIPPED because MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false. Artifact ID 17345171655, name marketintel-core-eod-holdout-20261214, 816 bytes, SHA-256 8b475741fdbcf1ab02f7908c2838d135f986ed5a0ad3df18feb1f880cb7e14a2. This is a rights-gate artifact, not a scorecard.

## Shadow ledger
Fetched repository data/shadow/latest_run.json: blob SHA 9eea92aa4c0399a0b6378390a1f0d852a0ffd668. It reports source date 2026-12-16, 60 forecasts, 160 gate audits, 220 events, zero settlements, ledger audit VALID, no fetch_errors, raw_market_data_persisted=false, engine commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636 and model code hash ee4264a1408e5ae48f538e8806bc786e3817bd78ff6e6ace808ef1c4a91315f7. Ledger blob SHA remains 3852cd87733eba6c889f1b343d89709bb49e63f7. Trigger blob SHA previously recorded as 7ec4fd2981cb4b8ebe0c358272a8da156a6cc970; no new trigger or settlement was made.
Independent shadow audit source (blob SHA 5ca83121e21d480484832324baf5f2d7e51ef98f) independently recomputes event hashes and checks unique IDs, forecast/gate/settlement relationships, NO_TRADE, rights labels and engine pin. It explicitly does not certify predictive accuracy or constitute external human review. The independent historical audit source (blob SHA c89c1ac86b456b97abe2e3cdae2b978523e720bb) says it recomputes metrics from derived forecast data without importing model_proof.py or the forecast engine; no complete accepted historical scorecard is available to run this audit against in this pass.

## Public source and rights
Fresh web search this run reconfirmed TejHQ data terms updated 2026-11-26: https://tejhq.dev/data-terms. Terms say personal research/backtesting/paper use permitted under TejHQ terms, raw data redistribution prohibited, TejHQ holds no NSE/BSE/NSE Indices licence, and exchange rights remain independently unconfirmed. The MIT licence covers code, not exchange-derived data. README: https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md says public parquet partitions trail to end of month before last; adjusted-price and symbol-history API routes require a free key; no key was requested. HF tree search result https://huggingface.co/datasets/tejhq/indian-markets/tree/main/prices_adjusted shows the 2026 adjusted partition and a visible file revision, but the search page metadata appears stale/inconsistent with the README's rolling update statement. Exact current dataset revision/date therefore remains NOT VERIFIED in this run. Raw data was not downloaded.
Direct web retrieval of https://api.tejhq.dev/v1/status returned an access error. This is a retrieval-route limitation, not proof the API itself is down. Source trading_date and corporate-action feed completeness remain NOT VERIFIED; do not infer no action. No trigger.

## Render
Fresh deployment lists confirm LIVE:
- marketintel-research-endpoint: deploy dep-dcidhitbedkc73ego4q0, commit 1205f3dc69629eb9095812a8f9da2e5f853024ce.
- marketintel-forecast-engine: deploy dep-dce26ogn74is738pe56g, commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636.
- marketintel-v12-o4qc: deploy dep-dcfrpi6gekts73e5vq40, commit 8cb3cd113dd94df99a8ac8cf12649f8c6135974d.
No deployment or configuration changes.

## Acceptance
- Exact-head engineering CI: PASS 7/7 on b650391362b... (workflow IDs above).
- Historical adjusted-price/strict holdout: BLOCKED by rights flag false; no scorecard.
- Predictive superiority: NOT PROVEN.
- Shadow ledger integrity: latest recorded VALID; audit is integrity-only.
- Shadow freshness/action-feed: BLOCKED / NOT VERIFIED; last recorded source date 16 Dec.
- 21/60-session deployed engine validation: prior recorded HTTP 422 / insufficient validation fold evidence; defect remains; no thresholds weakened.
- Full portfolio economics, turnover, drawdown under complete costs: NOT TESTED.
- Sector/index validation: NOT TESTED.
- 126/252-session prospective outcomes: NOT MATURED / NOT PROVEN.
- External human review: NOT PERFORMED.

## Next actions / residual risk
Continue hourly source status and action-feed retrieval attempts; only trigger once per newly verified trading_date. Do not settle without complete price/action evidence. Keep historical collection closed unless rights conditions already permit it; no request for authorization. Keep any candidate engine/fold repair in separate research work and do not deploy. Complete independent historical recomputation only when a lawful, reproducible derived scorecard exists. On 28 Dec report the evidence pack and all remaining blockers honestly.
