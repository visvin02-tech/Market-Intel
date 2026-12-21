# MarketIntel model-proof surveillance — 19 December 2026, 18:44 IST

## Exact repository and CI evidence
- PR #155: https://github.com/visvin02-tech/Market-Intel/pull/155
- Head: `70e704308f3a9c3385ac118c6f518e550456b7eb`; base/main: `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Exact-head runs: model-proof tests 50486162664 PASS; IPO V2 tests 50486162719 PASS; IPO route smoke 50486162606 PASS; three-barrier checks 50486162686 PASS; tournament 50486162666 workflow PASS with historical collection skipped; forecast smoke 50486162672 FAIL; production acceptance smoke 50486162643 FAIL.
- Failed jobs 155778557664 and 155778557498 expose failing step names only; detailed logs were not available in the returned job payload. No root cause is guessed and no unchanged retry was started.

## Historical tournament
- Run 50486162666, job 155778557620: bounded setup/tests and rights check passed; historical collection and strict holdout were skipped because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`.
- Artifact 17308593012, 816 bytes, SHA-256 `25d8be2e3a92c8d98a6da5049e37557afd3d9d25b9698297c2d4ab6df319e72a`. This is a rights-gate artifact, not a predictive scorecard.

## Prospective shadow
- `latest_run.json`: completed 2026-12-16T15:12:55Z; latest trading date 2026-12-16; 10/10 symbols; 60 forecasts; 160 gate audits; 220 events; zero settlements; raw bars not persisted.
- Independent audit: `PASS_LEDGER_INTEGRITY`, zero errors and zero input reconstruction mismatches; ledger SHA-256 `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`. Predictive accuracy is not certified; external human review not performed.
- TejHQ `/v1/status` and OpenAPI retrieval failed through the available web route. Newer trading date and action-feed completeness are unverified. No trigger or settlement was created.

## Source rights and deployment
- TejHQ terms last updated 2026-11-26: personal-use-only; no NSE/BSE exchange licence; no raw-data redistribution. Keyless raw OHLCV/actions/status; adjusted-price API requires a free key, which was not requested/configured. Free Hugging Face adjusted dataset is more than a month behind. Sources: https://tejhq.dev/data-terms ; https://tejhq.dev/docs ; https://tejhq.dev/keys.
- Research Render deploy `dep-dcidhitbedkc73ego4q0` LIVE at `1205f3dc69629eb9095812a8f9da2e5f853024ce`. Production forecast engine deploy `dep-dce26ogn74is738pe56g` LIVE at pinned commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- No merge, deployment, secret/environment change, DB change, data-rights bypass or spending.

## Acceptance
- Bounded engineering checks: PASS. Historical holdout: BLOCKED. Predictive superiority: NOT PROVEN. Shadow freshness: BLOCKED. Full portfolio economics and sector/index tests: NOT TESTED. 126/252-session outcomes: NOT MATURED. External human review: NOT PERFORMED.
- All evidence is `PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED`. Every decision remains `NO_TRADE`; spend $0.
- Next action: obtain detailed logs for the two failing read-only smoke jobs before making targeted changes; continue source freshness/action checks; do not claim historical validation until a permitted route actually completes the tournament and independent recomputation.