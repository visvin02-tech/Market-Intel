# MarketIntel model-proof surveillance — 2026-12-19 09:48 IST

**Scope:** exact-head CI, rights-gated historical tournament, shadow freshness, Render deployment and current public-source terms. Research-only; no data collection, settlement, merge, deployment, spend or execution.

## Exact-head CI
- PR #155 is OPEN / UNMERGED. Base `main` SHA `62c1b52488922173495cfd00c9edd06d38bdc3e2`; head SHA `0998c11def2822f56e1004f008750d91befa0c9a`.
- Seven pull-request workflows completed successfully on this exact head:
  - Model-proof tests: run 50430712015
  - Forecast service smoke: 50430712057
  - Three-barrier recovery: 50430711959
  - Public-source India market tournament: 50430712004
  - IPO Intelligence V2: 50430711993
  - IPO pre-listing route smoke: 50430711978
  - Production acceptance smoke: 50430711996
- Production acceptance job 155603207185 passed its read-only live deployment and fail-closed route step. This is route/contract evidence, not forecasting skill evidence.
- No new patch or retry was required in this review. Earlier smoke parser failures are not treated as proof of a permanent fix solely from later successful runs.

## Historical tournament / data rights
- Tournament run 50430712004 and job 155603207147 completed successfully at the software-test and rights-gate level.
- Step “Collect official EOD and evaluate strict 2025-2026 holdout” was SKIPPED because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED` remains false.
- Artifact 17286191116, 816 bytes; SHA-256 `5211d8a8c2e287f83da78bc274956d213f30a44b9ff494d6d41b2686aa9cf712`. This is a rights-gate artifact, not a scorecard or market observation.
- No authorization requested, no restricted/chargeable source accessed, and no raw market data collected or persisted.

## Shadow ledger
- `latest_run.json` remains dated 2026-12-16; blob SHA `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`.
- 60 frozen forecasts, 160 gate audits, 220 events, zero settlements; stored status RECORDED, raw_market_data_persisted=false, rights status PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED.
- Stored independent audit: PASS_LEDGER_INTEGRITY; zero errors, zero reconstruction mismatches; ledger SHA-256 `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`. This audit checks ledger structure only; predictive accuracy NOT certified. It was inspected, not freshly executed.
- TejHQ status URL https://api.tejhq.dev/v1/status was inaccessible in this run. No newer trading date or action-feed status confirmed; trigger remains `initial-shadow-run-2026-12-16`; no new trigger, forecast or settlement. Do not infer absence of corporate actions.

## Render deployment inspection
- Research endpoint: latest observed LIVE deploy commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`, deploy `dep-dcidhitbedkc73ego4q0`.
- Forecast engine: LIVE commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deploy `dep-dce26ogn74is738pe56g` — exact pinned engine preserved.
- Main application: LIVE commit `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, deploy `dep-dcfrpi6gekts73e5vq40`.
- Services are on free plans. Public ingress `0.0.0.0/0` remains a security-review item. No secrets or environment values read; no configuration changed.

## Current public-source screening
- TejHQ terms page, updated 2026-11-26: https://tejhq.dev/data-terms. It says TejHQ holds no NSE/BSE/NSE Indices licence; MIT covers code, not market data; personal research/backtesting/paper shadow is allowed; raw data redistribution is prohibited; exchange terms apply independently. Treat all results PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- NSE data sharing policy: https://nseindia.in/static/market-data/nse-data-policy and policy PDF https://nsearchives.nseindia.com/s3fs-public/inline-files/NSE_Data_Sharing_and_Usage_Policy_0.pdf. The policy describes subscriber agreements and limits on redistribution/index creation; it does not resolve rights for this TejHQ-derived dataset.
- RBI DBIE FAQ: https://dbieold.rbi.org.in/DBIE/doc/Frequently%20Asked%20Questions%20-%20DBIE.pdf says research use is allowed with courtesy to DBIE/RBI. RBI April 2026 handbook https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=24094 describes DBIE time-series availability. Before any macro feature ingestion, preserve series-level source, release timestamp/vintage and applicable reuse notes. No series ingested in this review.
- SEC EDGAR remains suitable only for public US issuer filings, not Indian equity prices. No SEC data ingested.

## Acceptance status
- Exact-head CI: PASS (7/7 workflow runs above).
- Historical tournament tests: PASS; strict historical data collection/holdout: BLOCKED by deferred rights flag.
- Shadow ledger stored integrity: PASS (stored audit only); shadow freshness: BLOCKED; settlements: 0.
- Independent 72-group ablation result previously recorded: zero Holm-significant comparisons and zero bootstrap intervals wholly above zero; not recomputed in this review. Statistical superiority remains NOT PROVEN.
- 126/252-session prospective outcomes: NOT MATURED; long-horizon acceptance BLOCKED / NOT PROVEN.
- Full portfolio economics and verified sector/index tests: NOT TESTED.
- External human review: NOT PERFORMED. Computational audit is not external certification.
- Deployed API horizon/test-size defect remains open as recorded; do not weaken minimum sample criteria.
- Every decision remains NO_TRADE. $0 spend. No merge, deployment, credential request, rights bypass, broker order, IPO application or investment execution.

## Next actions
1. Retry TejHQ status/action-feed read on next review; trigger only if a strictly newer trading date is verified.
2. Preserve frozen forecasts; settle only when complete adjusted price and corporate-action evidence exists.
3. Continue rights-compliant alternatives research; do not run the strict holdout without permission/rights gate.
4. Investigate model skill only with independent, leakage-safe experiments; do not promote any current candidate.
