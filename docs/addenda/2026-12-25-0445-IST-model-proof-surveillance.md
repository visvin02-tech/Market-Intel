# MarketIntel model-proof surveillance — 2026-12-25 04:45 IST

**Classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. Research and shadow only. All decisions NO_TRADE.

## Repository and pull requests
- PR #155 is CLOSED / MERGED into main (merged 2026-12-21 06:22:17Z), merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`; exact research head recorded by PR metadata: `68a65bb20c65750968db17ce7167c6ce9492a539`.
- PR #170 remains OPEN / DRAFT / unmerged, exact head `67012dc59d8abbbf64ce32714352b40afc6fcb54`, base SHA `3b296f47702371f8615d521cd77b2107b45da7b2`. It adds main to the push filters for the historical and shadow workflows. No merge or workflow dispatch was performed.
- The current main-branch workflow definitions fetched from main still contain only `research/model-proof-framework-2026-12-16` in their push branch filters. Neither file has an hourly schedule. PR #170 therefore remains the unresolved activation correction.
- Main HEAD resolved by the connected GitHub commit lookup: `f834fd84f9e7be5102a77592696b3ca965598fa2` (the 03:45 surveillance log commit). Note: PR #170's base SHA is older than this main head; re-check mergeability and exact diff before any future approval.

## Workflow evidence
- Main-branch three-barrier recovery run `51676745726` completed failure. All three barrier jobs themselves completed SUCCESS, but the final aggregator job `159743149917` received internal outputs `b1=false`, `b2=false`, `b3=false` and exited 1. This is an output-propagation / aggregator state defect, not a failing test result. Do not rerun unchanged. Next action: inspect the workflow's output mapping and repair the aggregator on a separate branch; then run a bounded exact-head check.
- Latest model-proof-specific historical tournament and shadow workflow runs were not produced by main push because their push branch filters remain research-only. The unrelated source refresh success is not model-proof evidence.
- Historical workflow file still pins forecast engine source to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deletes `artifacts/model-proof-cache` before artifact upload, and uploads derived artifacts only. No historical scorecard or tournament was run in this cycle.

## Shadow ledger and predictive evidence
- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: latest trading date `2026-12-18`; 350 ledger events (120 forecasts, 220 gate audits, 10 settlements); zero new events; previously recorded ledger audit VALID; no raw market data persisted.
- `data/shadow/independent_audit.json` blob SHA `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY, zero errors, ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This verifies ledger integrity only; it does not certify predictive accuracy and is not external human review.
- `data/shadow/challenger_scorecard.json` blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 48 predeclared combinations; zero matured eligible candidate forecasts; zero date clusters; directional accuracy, balanced accuracy, Brier and confidence intervals are null / NOT TESTED. Candidate probability forecasts and abstentions are recorded, but no realized outcomes are eligible. No headline accuracy percentage can be claimed.
- No fresh independent ledger recomputation was run in this cycle. No settlement was appended. 126/252-session prospective outcomes remain BLOCKED / NOT PROVEN.

## Render deployment identity
- Forecast engine latest listed LIVE deploy `dep-dce26ogn74is738pe56g`, exact SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` (unchanged).
- Main app latest listed LIVE deploy `dep-dckcbg56e07s73fj0r9g`, exact SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` (unchanged).
- No deployment, environment read, secret change, DB migration, or network/security change was made.

## Data rights and source freshness
- TejHQ terms page last updated 2026-11-26: keyless OHLCV, snapshots, corporate actions and status; adjusted-price endpoint requires a free API key; paid endpoints remain excluded. TejHQ states it has no NSE/BSE exchange data licence; MIT covers pipeline/SDK code, not market data. Personal-use restriction remains binding. Sources: https://tejhq.dev/data-terms ; https://tejhq.dev/docs ; https://huggingface.co/datasets/tejhq/indian-markets .
- Direct GET of https://api.tejhq.dev/v1/status remained inaccessible through the available web route on this run. Source trading_date is therefore UNVERIFIED. Main trigger file remains `initial-shadow-run-2026-12-16` (blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`). No date was inferred and no trigger update or shadow dispatch was made.
- No credentials or authorization were requested. No adjusted endpoint requiring a key, restricted/paid dataset, or raw market data was accessed.

## Acceptance disposition
- PASS: PR #155 merged; deployment identities inspected; previously recorded shadow ledger integrity audit remains valid.
- BLOCKED: main workflow activation pending PR #170 review/approval; source trading date unavailable; historical adjusted-return tournament not run; fresh ledger audit not run.
- NOT TESTED: scenario matrix, January–June to July strict forward scenario, opening-gap directional accuracy, date-cluster bootstrap and Holm inference on matured shadow outcomes, independent historical scorecard recomputation, sector/index strata.
- NOT PROVEN: prospective predictive accuracy and benchmark skill. External human review NOT PERFORMED.
- Residual risk: adjusted total-return history and exchange-level reuse rights are not independently confirmed; deployed API max horizon is 60 sessions and the known 21/60-session validation test-size defect remains unresolved. Do not weaken minimum sample criteria.
- Safety: $0 spend; no merge, deploy, trigger, credential, rights change, raw data persistence, live trade, broker order or IPO application. Every decision remains NO_TRADE.
