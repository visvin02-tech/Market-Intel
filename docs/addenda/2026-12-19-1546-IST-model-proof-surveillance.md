# 2026-12-19 15:46 IST — model-proof surveillance

## Verified repository and CI state
- PR [#155](https://github.com/visvin02-tech/Market-Intel/pull/155) remains OPEN and UNMERGED. Exact head: `42e65b1430e5722e6a4b94aa2888c3779bb0e713`; base/main: `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Seven pull-request workflows on the exact PR head completed successfully on 2026-12-19 around 14:50 IST: model-proof framework tests (50470046795), IPO Intelligence V2 (50470046855), public-source India market tournament (50470046811), IPO pre-listing route smoke (50470046794), isolated forecast service smoke (50470046782), live production acceptance smoke (50470046865), and three-barrier recovery checks (50470046852).
- The public-source tournament's bounded tests passed: 9 passed in 0.08s. Its data-rights gate explicitly remained false; historical collection and strict holdout were skipped. Artifact 17301934808 is only an 816-byte rights-gate/environment artifact, SHA-256 `c0ee4073ec0d110cb49fbdc5387dc599612111eac0970afd823f8d158016d385`; it is not a scorecard or predictive result. [Workflow run](https://github.com/visvin02-tech/Market-Intel/actions/runs/50470046811).
- Main remains `62c1b52488922173495cfd00c9edd06d38bdc3e2`; PR is not merged.

## Shadow evidence
- Repository latest_run remains dated 2026-12-16: 10/10 symbols, 60 frozen forecasts, 160 gate audits, 220 ledger events, zero settlements; no raw market data persisted.
- Stored independent ledger audit is `PASS_LEDGER_INTEGRITY`, 0 errors, 0 reconstruction mismatches, 0 settlements, ledger SHA-256 `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`. It explicitly does not certify predictive accuracy; external human review is NOT PERFORMED.
- TejHQ `/v1/status` was attempted through the available web retrieval route but could not be opened. Therefore current source trading date and action feed are unverified; no trigger was pushed and no settlement was inferred or appended. Retry on the next control-loop pass.

## Source and rights review
- TejHQ terms page states last updated 2026-11-26: free personal research/backtesting/paper shadow is permitted; raw data redistribution is prohibited; TejHQ has no NSE/BSE/NSE Indices licence and cannot grant exchange rights. Results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. [Terms](https://tejhq.dev/data-terms).
- Current TejHQ documentation distinguishes keyless raw OHLCV/actions/status from the adjusted-price endpoint: a free key (₹0) unlocks `/v1/adjusted`, while the Hugging Face dataset publishes adjusted-price parquet only through the end of the month before last. This is a viable no-paid-cost historical research route, but does not change exchange-rights uncertainty or authorize a multi-user/commercial product. [Free-key scope](https://tejhq.dev/keys) · [Dataset card](https://huggingface.co/datasets/tejhq/indian-markets).
- No API key was requested or configured; no new market data was fetched in this review.

## Deployment and acceptance
- Render research endpoint remains on branch `research/authenticated-continuous-ingestion-2026-12-18`, latest live commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`. It is not the new historical adjusted-price tournament.
- Production forecast engine remains pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. No deployment, merge, secret/config change, spend or production mutation was performed.
- Historical predictive superiority: NOT PROVEN. Strict historical holdout: BLOCKED. Prospective shadow freshness: BLOCKED. Portfolio economics and sector/index tests: NOT TESTED. External human review: NOT PERFORMED. 126/252-session prospective outcomes: NOT MATURED. Every decision remains NO_TRADE.
- Next actions: retry TejHQ status/action availability; do not trigger a new shadow run until a newer source trading date is verified. The dedicated adjusted-price historical tournament is present in the research branch but no run/scorecard has been verified in this pass; retain raw-data ephemeral handling and independent audit requirements. Do not merge or deploy without explicit approval.
