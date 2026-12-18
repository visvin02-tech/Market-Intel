# Model-proof surveillance addendum — 2026-12-18 10:41 IST

**Scope:** read-only hourly verification, public-source screening, exact-head workflow evidence. No source collection, merge, deployment, spending, credential request, authorization request, database mutation or trading.

## Repository and deployment identity
- PR #155: OPEN, UNMERGED; exact inspected head `334279b8131da2b7f15c36c77c904303104d9638`; base/main `62c1b52488922173495cfd00c9edd06d38bdc3e2`. Research branch remains `research/model-proof-framework-2026-12-16`.
- Exact-head workflows on 18 Dec 2026: model-proof framework tests run `50227886270` SUCCESS; three-barrier CI `50227886241` SUCCESS; forecast service smoke `50227886195` SUCCESS; live production acceptance smoke `50227886317` SUCCESS; IPO pre-listing route smoke `50227886183` SUCCESS; IPO V2 tests `50227886302` SUCCESS. Public-source India market tournament wrapper `50227886423` SUCCESS only as a workflow result; it did not execute the EOD/holdout collection step.
- Workflow `50227886423` job log explicitly shows `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`, the EOD/holdout collection step SKIPPED, and artifact `17196491428` containing only 816 bytes, SHA-256 `8793aba6751949b827c2d6ec53973543f0f16447f9a962c379e00dbf0853c8b2`. It records `BLOCKED_DATA_RIGHTS_REVIEW`; this is not a historical scorecard or holdout result. The user has deferred additional NSE authorization; gate remains false.
- Historical model-proof tournament workflow definition exists on PR #155 and pins deployed engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, but no corresponding run for this PR head was returned by current Actions listing. No tournament result is claimed.
- Render forecast service `srv-dcai65p7lnhs73bkr7ng`: latest LIVE deploy `dep-dce26ogn74is738pe56g`, exact SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; free plan, Singapore, auto-deploy branch `marketintel-forecast-engine-deploy`. No environment values or secrets inspected. No deploy/config changes.

## Prospective shadow ledger
- `data/shadow/shadow_predictions.jsonl` blob SHA `3852cd87733eba6c889f1b343d89709bb49e63f7`; 220 JSONL events. Latest recorded event timestamp 2026-12-16T15:12:55Z, a candidate 252-session gate audit.
- `data/shadow/latest_run.json` blob SHA `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`: latest recorded trading date 2026-12-16; 60 forecasts, 160 gate audits, zero settlements; ledger audit VALID; raw data not persisted; source status PERSONAL_USE_ONLY / EXCHANGE_RIGHTS_UNCONFIRMED.
- `data/shadow/independent_audit.json` blob SHA `4d0b33700517420775a9347c3de9cd992a386fd9`: PASS_LEDGER_INTEGRITY, 220 events, zero errors, zero input reconstruction mismatches; ledger SHA-256 `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`. This certifies ledger integrity only, not predictive accuracy or independent human review.
- Trigger remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`. Public web lookup of `https://api.tejhq.dev/v1/status` was inaccessible and a targeted current search returned no status record. Therefore no newer trading date was verified; no trigger push, shadow workflow, or settlement was initiated. Retry on next hourly check. Failure to read the status endpoint is not evidence of no corporate action.

## Public source screening (fresh lookup 2026-12-18)
- TejHQ Hugging Face dataset README: https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md . It describes raw NSE/BSE bhavcopy, corporate actions, back-adjusted prices, symbol history, derived metrics, liquidity universe and delivery trees; annual parquet data trails the API by more than one month. The dataset page currently shows revision `e2a47ab` for the dataset tree; a separate file page showed `4306dc2` for the raw NSE tree. Exact pinned revision must be resolved from the dataset API at run time before any tournament; do not mix moving branch references.
- Dataset tree: https://huggingface.co/datasets/tejhq/indian-markets/tree/main . The tree identifies the public dataset and its seven components. Public visibility does not override the user's source-use boundary. TejHQ data remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; no raw market bars, parquet or source rows may be committed, persisted in workflow artifacts, or redistributed. Exchange-level reuse rights remain independently unconfirmed.
- TejHQ pipeline/API implementation notes: https://github.com/tejhq/tej-bazaar . The public documentation identifies `/v1/status` as the freshness signal; current endpoint fetch was unavailable in this run. No key or authorization was requested or used.
- No Yahoo automated scraping, Aswin dataset, chargeable/restricted feed, or NSE/BSE protected source was accessed. No RBI/OGD/FRED series was integrated; licence and publication-timestamp checks remain required before use.

## Acceptance matrix
| Gate | Status | Evidence / reason |
|---|---|---|
| PR #155 exact-head engineering tests | PASS | Run 50227886270 |
| Three-barrier CI | PASS | Run 50227886241 |
| Forecast service / production / IPO route smoke | PASS | Runs 50227886195, 50227886317, 50227886183 |
| Core EOD/2025-26 holdout collection | BLOCKED / NOT TESTED | Run 50227886423 skipped collection at rights gate; artifact only 816-byte gate receipt |
| Historical full model-proof tournament | NOT RUN on current inspected head | No matching run returned |
| Shadow ledger integrity | PASS (integrity only) | 220 events, audit SHA above |
| Fresh shadow date / new append | BLOCKED | TejHQ status endpoint inaccessible; trigger unchanged |
| Predictive superiority | NOT PROVEN | No accepted current historical scorecard/holdout |
| Trading economics | NOT TESTED / NOT ACCEPTED | No full portfolio simulation accepted |
| 126/252-session prospective outcomes | NOT MATURED / NOT PROVEN | Zero settlements |
| External independent human review | NOT PERFORMED | Computational audit is not human review |
| Production model changes | NOT AUTHORIZED | Live engine remains pinned to 5ec59e3... |

## Next actions
1. Retry TejHQ status and GitHub shadow latest-run check next hour; only push one trigger per verified newer trading date.
2. Run the historical tournament only against a pinned TejHQ dataset revision within personal private research, with raw data confined to ephemeral runner storage and deleted before artifact upload; preserve derived-only outputs.
3. Keep source-rights gate false for exchange-level data; do not ask for or infer authorization.
4. Reconcile any historical scorecard and independent audit before considering statistical skill; report effective sample size, date-cluster uncertainty, Holm-adjusted comparisons, calibration and benchmarks separately from trading economics.
5. Preserve exact deployed engine SHA and keep all decisions NO_TRADE.

**Outcome:** PARTIAL. Exact-head software checks pass and shadow ledger integrity remains valid, but historical holdout, fresh prospective append, predictive superiority, economic acceptance and external human review remain open. $0 spend; PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
