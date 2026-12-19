# 2026-12-20 00:42 IST — MarketIntel model-proof surveillance

## Verified repository and CI state
- Repository: https://github.com/visvin02-tech/Market-Intel
- PR #155 remains OPEN / UNMERGED on `research/model-proof-framework-2026-12-16`. Exact current head: `78b4be7cf5ef567a82b02b45e80337e41cfcbd15`. Base/main SHA: `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Exact-head pull_request workflow runs all completed successfully: IPO Intelligence V2 `50522638031`; isolated forecast smoke `50522637987`; live production acceptance smoke `50522637936`; model-proof framework `50522638030`; IPO pre-listing smoke `50522637964`; public-source India market tournament `50522638000`; three-barrier recovery `50522638011`. Result: 7/7 workflow runs SUCCESS on this exact head. This is engineering/route CI evidence, not predictive model acceptance.
- Historical tournament run `50522638000`, job `155891392692`: compile and bounded tests passed; source-rights gate passed; actual collection and strict 2025–2026 holdout step SKIPPED. Artifact `17323891095`, 816 bytes, SHA-256 `8120e844a2e85ae0107e744ae9ce49d0464b4269ce387885d373a747b5e14458`. This is a rights-gate artifact only, not a scorecard. https://github.com/visvin02-tech/Market-Intel/actions/runs/50522638000

## Shadow and source state
- Current `data/shadow/latest_run.json` remains dated 2026-12-16T15:12:55Z; latest trading date 2026-12-16; 10/10 symbols; 60 forecasts; 160 gate audits; 220 events; zero settlements; raw_market_data_persisted=false. Blob SHA: `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`.
- `data/shadow/independent_audit.json`: PASS_LEDGER_INTEGRITY, zero errors, zero input reconstruction mismatches, 0 settlements; ledger SHA-256 `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`. It explicitly says predictive accuracy NOT_CERTIFIED_BY_THIS_AUDIT and external human review NOT_PERFORMED. Blob SHA: `4d0b33700517420775a9347c3de9cd992a386fd9`.
- Trigger file remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`.
- Direct TejHQ status endpoint https://api.tejhq.dev/v1/status was attempted and remains inaccessible through the web retrieval route on this run. No source trading date or action feed was verified; no new trigger, forecast or settlement was created. Do not infer absence of corporate actions from this failed retrieval.
- Fresh TejHQ terms page, updated 2026-11-26, confirms personal use includes research/backtesting/paper trading and local private storage; raw-data redistribution is prohibited; TejHQ has no NSE/BSE/NSE Indices licence and exchange terms apply independently. https://tejhq.dev/data-terms. Dataset README confirms the public Hugging Face copy contains adjusted prices, corporate actions, symbol history and a survivorship-bias-free liquidity universe, but only through the end of the month before last; adjusted API access requires a free key. No key was requested and no raw bars were downloaded. https://huggingface.co/datasets/tejhq/indian-markets
- Rights distinction: the public dataset is described by TejHQ as personal/research-use permitted, but exchange-level rights remain independently unconfirmed. The existing historical workflow's explicit `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false` gate remains closed and was not bypassed.

## Render live deployment pins
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`: latest deploy `dep-dcidhitbedkc73ego4q0` LIVE at `1205f3dc69629eb9095812a8f9da2e5f853024ce`, branch `research/authenticated-continuous-ingestion-2026-12-18`, free plan.
- Forecast engine `srv-dcai65p7lnhs73bkr7ng`: latest deploy `dep-dce26ogn74is738pe56g` LIVE at pinned production SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, free plan.
- Main app `srv-dc7rcbvlk1mc73fk1j1g`: latest deploy `dep-dcfrpi6gekts73e5vq40` LIVE at `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, free plan.
- No merge, deployment, configuration, secret, database, rights or spending changes were made.

## Acceptance
- Engineering/route CI: PASS 7/7 on exact PR #155 head.
- Historical adjusted-price holdout: BLOCKED / NOT PROVEN (workflow data collection skipped by closed rights gate; artifact is gate-only).
- Predictive superiority: NOT PROVEN; no historical scorecard accepted.
- Shadow ledger integrity: PASS; predictive accuracy not certified.
- Shadow freshness: BLOCKED pending verifiable TejHQ trading_date/action feed.
- Full portfolio economics: NOT TESTED. Sector/index validation: NOT TESTED. Symbol continuity/delistings: not independently accepted. 126/252-session prospective outcomes: NOT MATURED. External human review: NOT PERFORMED.
- The 2022+ cohort has already been inspected in prior research and cannot be described as an untouched confirmatory holdout. Source publication timestamps remain assumed rather than independently authenticated in the existing tournament.
- All TejHQ-derived results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0 spend. Every decision remains NO_TRADE.

## Next actions
- Retry status and action-feed checks on the next scheduled pass; only trigger once for a genuinely newer source trading date.
- Keep the historical workflow rights gate closed; do not substitute a gate artifact for a scorecard or bypass exchange-rights controls.
- Continue code/provenance review and independent computational audit. Preserve all production pins. No merge or deploy without explicit approval.
