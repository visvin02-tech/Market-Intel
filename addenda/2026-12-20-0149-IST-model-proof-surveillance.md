# MarketIntel model-proof surveillance — 2026-12-20 01:49 IST

**Scope:** Read-only repository, workflow, deployment and public-source verification; append-only documentation. No raw market data downloaded or retained; no merge, deployment, secret/config change, rights bypass, spend or investment execution.

## Exact repository and CI state

- PR [#155](https://github.com/visvin02-tech/Market-Intel/pull/155) remains OPEN / UNMERGED. Current head from live PR metadata: `f6bf958c17d2c8106853f8a5a2e53ddc059bff4f`; base/main: `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Seven pull-request workflows on exact head `f6bf958c17d2c8106853f8a5a2e53ddc059bff4f`: model-proof framework 50528309835 PASS; IPO V2 50528309838 PASS; IPO pre-listing smoke 50528309841 PASS; historical tournament 50528309842 workflow PASS; forecast smoke 50528309868 PASS; production acceptance smoke 50528309825 PASS; three-barrier recovery 50528309861 PASS.
- Historical tournament run 50528309842 job 155908859105: bounded dependencies, environment capture, compilation/tests and rights check passed; step “Collect official EOD and evaluate strict 2025-2026 holdout” was SKIPPED. Artifact 17326076065 is 816 bytes, digest SHA-256 `0b5ec7c9857fc9f7983158f02895d0d1634657d63e043d089b3ee27b7a98df2f`. It is a rights-gate artifact, not a scorecard. Exact run: https://github.com/visvin02-tech/Market-Intel/actions/runs/50528309842.

## Shadow ledger and source freshness

- `data/shadow/latest_run.json`: latest recorded trading date 2026-12-16; 10/10 symbols; 60 forecasts; 160 gate audits; 220 total events; zero settlements; raw market data persisted=false; deployed engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- `data/shadow/independent_audit.json`: PASS_LEDGER_INTEGRITY; 220 events, 60 forecasts, 160 gate audits, zero settlements, zero errors and zero input reconstruction mismatches; ledger SHA-256 `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`. Predictive accuracy NOT CERTIFIED; external human review NOT PERFORMED.
- Trigger remains `initial-shadow-run-2026-12-16`. Fresh direct lookup of https://api.tejhq.dev/v1/status failed in this run. Current source trading date and action-feed state are therefore unverified; no trigger, settlement or “no action” inference was made.
- Existing diagnostic 252-session AXISBANK candidate remains adverse/low-power (10 OOS forecasts): AUC 0.04; Brier 0.379142 vs baseline 0.278839; regression MAE 0.348667 vs zero-return MAE 0.291201. It is not a matured prospective settlement and cannot support predictive superiority.

## Public data and terms check

- Current Hugging Face README: https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md. It documents adjusted-price, actions, symbol-history and point-in-time liquidity-universe trees; dataset coverage ends at the month before last, so it trails current API data. Current README says adjusted prices, delivery and symbol-history API endpoints require a free key; no key was requested or configured.
- Current TejHQ terms: https://tejhq.dev/data-terms (last updated 2026-11-26). They state personal/research use restrictions, prohibit raw-data redistribution, and say TejHQ holds no exchange licence. Exchange-level reuse rights remain independently unconfirmed.
- All results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No Aswin dataset or Yahoo automated scraping used.

## Render deployment verification

Latest live deploy listings:
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`: LIVE commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`, deploy `dep-dcidhitbedkc73ego4q0`.
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: LIVE commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deploy `dep-dce26ogn74is738pe56g`.
- Main application service `srv-dc7rcbvlk1mc73fk1j1g`: LIVE commit `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, deploy `dep-dcfrpi6gekts73e5vq40`.
- No secrets or environment values read; no deployment/configuration changes.

## Acceptance matrix

| Gate | Status | Evidence / next action |
|---|---|---|
| Exact-head bounded engineering/route CI | PASS (7/7) | Runs listed above; workflow success is not predictive proof |
| Historical adjusted-price holdout | BLOCKED / NOT PROVEN | Rights-gated collection step skipped; 816-byte artifact only |
| Predictive superiority / benchmark skill | NOT PROVEN | No accepted historical scorecard or untouched holdout |
| Shadow ledger integrity | PASS (integrity only) | Independent hash/event audit; does not certify accuracy |
| Shadow freshness / corporate-action status | BLOCKED | Status endpoint inaccessible; retry next run; no date/action inference |
| Full portfolio economics | NOT TESTED | No complete portfolio backtest |
| Sector/index validation | NOT TESTED | No verified sector and official index panel |
| 126/252-session prospective outcomes | NOT MATURED / NOT PROVEN | Preserve frozen forecasts; settle only with complete adjusted-price/action evidence |
| External human review | NOT PERFORMED | Computational audit is not external certification |

**Next:** retry status/action retrieval; maintain closed rights gate; preserve append-only forecasts; only run historical personal research if permitted access and provenance requirements can be met. Keep production pinned and every decision NO_TRADE.