# MarketIntel Model-Proof Surveillance — 2026-12-18 02:46 IST

Scope: read-only surveillance and append-only research documentation. All work remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No spend, credentials, restricted dataset access, merge, deployment, trading or investment execution.

## Repository and workflow evidence

- PR #155: OPEN, UNMERGED; base `main` at `62c1b52488922173495cfd00c9edd06d38bdc3e2`; head branch `research/model-proof-framework-2026-12-16`, exact head SHA `457c3f3f0caa0a655961a2b8f87337779d2eb876`. PR URL: https://github.com/visvin02-tech/Market-Intel/pull/155.
- Research CI at that head: model-proof framework tests run 50147278123 SUCCESS; public-source tournament workflow 50147277863 SUCCESS; isolated forecast smoke 50147277927 SUCCESS; recovery checks 50147278025 SUCCESS; IPO route smoke 50147277819 SUCCESS; production acceptance smoke 50147277788 SUCCESS. These are engineering/integration checks, not proof of predictive skill.
- Historical tournament run 50135428706: workflow SUCCESS, but job step “Collect official EOD and evaluate strict 2025-2026 holdout” was SKIPPED after the source-rights approval check. Therefore the 2025–2026 holdout is BLOCKED / NOT TESTED, not passed. Evidence: https://github.com/visvin02-tech/Market-Intel/actions/runs/50135428706.
- Earlier historical tournament 50040612285 remains the mechanical reproducibility result: 213,057 observations, 18 metric groups independently recomputed, zero audit errors. This does not establish predictive superiority.
- Earlier predictive ablation 50042946568 remains independently unaccepted: 72 groups recomputed and 73 audit errors. Previously diagnosed causes remain bootstrap field-name mismatch and overlapping target windows. No unchanged rerun was initiated.

## Render deployment

Read-only Render deploy listing confirms:
- Forecast engine LIVE deploy `dep-dce26ogn74is738pe56g`, commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main application LIVE deploy `dep-dcfrpi6gekts73e5vq40`, commit `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`.
No deploy, configuration change or secret inspection was performed.

## Prospective shadow and source freshness

- Repository `data/shadow/latest_run.json` remains dated 2026-12-16 and records 60 forecasts, 160 gate audits, 220 events, zero settlements, ledger audit VALID, raw_market_data_persisted=false and trading_authorized=false.
- The JSONL ledger preview confirms forecast records use the exact deployed engine commit and explicit NO_TRADE / SHADOW_ONLY_NOT_AUTHORIZED_FOR_TRADING states. The recorded ledger audit is a hash/append-only integrity check, not an accuracy certification.
- Direct lookup of https://api.tejhq.dev/v1/status was attempted via web open and returned an inaccessible-endpoint error. A targeted public search returned API documentation, not a live status payload. Thus no current trading_date or complete action-feed state is verified. No trigger was written and no settlement was fabricated.
- Source refresh workflow 50151981779 reported SUCCESS, but its job log shows MARKETINTEL_API_TOKEN missing and the adapter refresh step SKIPPED. This is a successful no-op, not fresh source ingestion. No secret was read or changed. Evidence: https://github.com/visvin02-tech/Market-Intel/actions/runs/50151981779.

## Data rights and source notes

TejHQ data terms page currently identifies revision 2026-11-26. It states personal research/backtesting/paper trading are allowed, raw-data redistribution is prohibited, TejHQ has no NSE/BSE/NSE Indices licence, and the MIT licence covers code rather than market data. Adjusted-price and symbol-history endpoints require a free key; no key was requested or used. Exchange-level reuse rights remain independently unconfirmed.
- Terms: https://tejhq.dev/data-terms
- API documentation: https://tejhq.dev/docs
- Dataset card: https://huggingface.co/datasets/tejhq/indian-markets

The dataset card states the parquet mirror trails the API by more than a month and raw OHLCV/actions/status are keyless while adjusted prices and symbol history require a free key. Do not use raw close as a substitute for verified adjusted total returns. Do not infer that publicly viewable data is unrestrictedly reusable.

## Acceptance matrix at this check

- PASS: PR engineering tests at exact head; historical tournament computational reproducibility from run 50040612285; Render deployed SHA verified; previously recorded shadow-ledger integrity.
- BLOCKED: 2025–2026 strict EOD holdout due to explicit source-rights gate; current source trading date/action-feed completeness due to inaccessible live status payload; source adapter refresh due to missing configured token (not changed).
- FAIL / NOT ACCEPTED: predictive ablation independent audit (73 errors); target-window overlap and bootstrap schema correction remain required.
- NOT PROVEN: predictive superiority; long-horizon prospective outcomes not matured.
- NOT TESTED / INCOMPLETE: complete portfolio simulation with turnover, drawdown and risk-adjusted metrics; verified sector/index comparisons; external human review (NOT PERFORMED).

## Next actions

1. Fix bootstrap schema compatibility and enforce non-overlapping target intervals in research-only code; add regression tests before bounded rerun.
2. Keep 2025–2026 external EOD holdout blocked unless rights gate is independently satisfied; do not bypass it.
3. Retry the documented keyless status endpoint on the next cycle; trigger at most once only after a newer source trading_date is actually verified.
4. Preserve all unsettled 21/60/126/252-session outcomes as NOT PROVEN until fully matured and corporate-action-adjusted.
5. Continue exact-SHA deployment checks and append-only evidence records.

Every decision remains NO_TRADE. No paid resource, additional NSE authorization, restricted data, raw-data publication, merge, deployment, secret change, broker order or IPO application was used.
