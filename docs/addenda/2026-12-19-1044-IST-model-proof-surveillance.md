# MarketIntel model-proof surveillance — 2026-12-19 10:44 IST

**Scope:** exact-head CI, historical rights gate, shadow ledger freshness, Render deployment verification and public-source terms. Research-only; no data collection, settlement, merge, deployment, spend or execution.

## Exact-head GitHub evidence
- PR #155 fetched through GitHub issue endpoint: OPEN, UNMERGED; title “research: implement fail-closed model proof framework”; updated 2026-12-19T04:18:50Z. Research branch: `research/model-proof-framework-2026-12-16`.
- Exact branch commit checked: `b1e22e1b4eba12fc2850c992f56581d978904c49`; main/base: `62c1b52488922173495cfd00c9edd06d38bdc3e2`. Compare: 282 commits ahead, 0 behind. No merge or rebase.
- Seven pull_request workflows on this exact head completed successfully: production acceptance 50442540271; public-source tournament 50442540306; model-proof tests 50442540269; forecast smoke 50442540273; three-barrier recovery 50442540467; IPO route smoke 50442540314; IPO V2 tests 50442540266.
- Production acceptance job 155642168739 passed the read-only step “Verify current Render deployment and fail-closed production routes”. The retrieved log confirms HTTP GET handling uses bounded retries; the route assertions check app SHA, database configured, persistent DB/schema readiness, region/migration/logbook, fail-closed historical response and unauthenticated route rejection. No secrets or environment values were read.
- Model-proof deterministic job 155642143525 passed compile and targeted proof tests. This is software-test evidence, not a new statistical recomputation.
- Three-barrier recovery run had all four jobs PASS.

## Historical tournament and data rights
- Tournament run 50442540306, job 155642209356, completed its environment capture, compile/targeted tests and source-rights check. The actual “Collect official EOD and evaluate strict 2025-2026 holdout” step was SKIPPED because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`.
- Artifact 17290044877, 816 bytes, SHA-256 `d59e2304193a870bdd0960b291f3812172ccb09f51201d339fb60b0ba0ed726d`. Rights-gate evidence only; not a market-data scorecard.
- No restricted/chargeable dataset access, no authorization request, no raw bars/parquet persisted or uploaded.

## Shadow ledger and source freshness
- `data/shadow/latest_run.json` remains source/latest trading date 2026-12-16; 60 forecasts, 160 gate audits, 220 events, zero settlements. Stored audit is VALID with zero errors. It reports `raw_market_data_persisted=false`, source rights `PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED`, trading_authorized=false and exact deployed forecast engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- latest_run blob SHA `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`. Ledger file was inspected (not emitted or modified); stored ledger hash in prior audit is not treated as a fresh audit execution.
- Direct web open of https://api.tejhq.dev/v1/status failed. Search surfaced the TejHQ pipeline documentation describing /v1/status as the trading_date freshness source, but no exact current trading_date was retrievable. Thus freshness/action feed remains BLOCKED; no trigger or settlement; no inference about absence of corporate actions.

## Render live deployment verification
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`: latest listed deploy `dep-dcidhitbedkc73ego4q0`, LIVE, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: latest listed deploy `dep-dce26ogn74is738pe56g`, LIVE, pinned commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main app service `srv-dc7rcbvlk1mc73fk1j1g`: latest listed deploy `dep-dcfrpi6gekts73e5vq40`, LIVE, commit `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`.
- No deployment, configuration, secret or environment change. Public ingress/security review item remains as previously recorded.

## Current source screening
- TejHQ terms page, revision 2026-11-26: https://tejhq.dev/data-terms. It explicitly says TejHQ holds no NSE/BSE/NSE Indices licence; MIT applies to code, not data; personal research/backtesting/paper shadow is allowed; raw data redistribution is prohibited; exchange terms apply independently. Source result: https://tejhq.dev/data-terms.
- TejHQ pipeline README: https://github.com/tejhq/tej-bazaar confirms keyless /v1/status freshness endpoint and daily EOD publishing pipeline; this does not substitute for the unavailable live status response.
- RBI April 2026 Handbook describes DBIE historical time series and source/reporting framework: https://rbi.org.in/Scripts/PublicationsView.aspx?id=24094. RBI DBIE FAQ describes downloadable time-series publications and access without login: https://dbieold.rbi.org.in/DBIE/doc/Frequently%20Asked%20Questions%20-%20DBIE.pdf. No RBI series ingested; series-level release-vintage capture remains required.

## Acceptance
- Exact-head CI: PASS 7/7.
- Historical tournament software tests: PASS; strict market-data holdout: BLOCKED by deferred rights flag.
- Shadow stored ledger integrity: VALID (stored audit); freshness: BLOCKED; settlements: 0.
- Previously recorded 72-group ablation: zero Holm-significant comparisons and zero bootstrap intervals wholly above zero; not recomputed in this run. Statistical superiority remains NOT PROVEN.
- Full portfolio economics and verified sector/index validation: NOT TESTED.
- External human review: NOT PERFORMED; computational audits are not external certification.
- 126/252-session prospective outcomes: NOT MATURED; remain BLOCKED/NOT PROVEN.
- All decisions NO_TRADE. $0. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Next actions
1. Retry exact TejHQ status/action feed on the next review; trigger only for a strictly newer source trading_date than latest_run.
2. Preserve frozen predictions; settle only with complete adjusted-price and corporate-action evidence.
3. Keep strict historical holdout blocked while rights flag is false; no bypass.
4. Continue leakage-safe model experiments and independent metric recomputation; no superiority claim absent predeclared statistical acceptance.
