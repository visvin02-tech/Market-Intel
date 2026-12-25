# MarketIntel MODEL-PROOF surveillance — 2026-12-25 17:40 IST

## Verified new engineering result
- PR #171 is OPEN / DRAFT, not merged; current fetched head SHA `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`, base main SHA `70365def5302a58af8b75400f18c83803467a51a`. No submitted reviews were returned.
- Exact-head recovery workflow run `50962099202` completed SUCCESS. All four jobs succeeded: Barrier 1 `157326769959`, Barrier 2 `157327286934`, Barrier 3 `157327775632`, final consolidation `157328198910`. This is a verified PR-head CI milestone for the proposed stale-SHA test correction; it is not a production deployment or model-accuracy result.
- Run artifacts: Barrier 1 `17507390598`, SHA-256 `d78b520a444d61647a22a1266753c74f704120ed4bcc50355a20dfc3eba03095`; Barrier 2 `17505639927`, SHA-256 `ea2e06edb19333d0f35e0ceccfe0e5b9adacfcf4325b87054ab2be73dd13b713`; Barrier 3 `17507475677`, SHA-256 `f4a48c89fc803edb0331c5bd85b1e70e0f8252d903f1dd776b88b38c82f259d8`. Artifact sizes 157, 174 and 6,566 bytes respectively. These are diagnostics, not predictive scorecards.
- Forecast public-contract run `50962099205` completed SUCCESS; job `157326770513` passed.
- IPO pre-listing live route run `50962099177` completed SUCCESS.
- Production acceptance run `50962099184` completed FAILURE. Job `157331343594` expected app SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, but the live health route returned HTTP 200 with release SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` throughout its five-minute wait. This is a stale expected-release identity in the workflow context, not an HTTP outage. Do not rerun unchanged; a corrected PR-specific expected SHA and exact-head retest are still required.
- PR #170 remains OPEN / DRAFT at head `67012dc59d8abbbf64ce32714352b40afc6fcb54`, base SHA `3b296f47702371f8615d521cd77b2107b45da7b2`; its two main workflow branch-filter corrections remain unmerged. Main branch workflow files still list only `research/model-proof-framework-2026-12-16` under push branches. Their current blob SHAs are shadow `c6b884c724d925b1f1fd7d61c485e54c66908e1c` and historical `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`. No main activation.
- PR #155 remains CLOSED/MERGED at merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`.

## Live Render identity
- Forecast service `srv-dcai65p7lnhs73bkr7ng`: latest LIVE deploy `dep-dce26ogn74is738pe56g`, exact required engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main app service `srv-dc7rcbvlk1mc73fk1j1g`: latest LIVE deploy `dep-dckcbg56e07s73fj0r9g`, SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`: latest LIVE deploy `dep-dcidhitbedkc73ego4q0`, SHA `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- Service plans are Free. No secret/environment values were read; no deployment triggered.

## Shadow and historical status
- Main `data/shadow/latest_run.json` remains blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`, completed 2026-12-20T20:18:54Z, latest trading date 2026-12-18, 350 ledger events (120 forecasts, 220 gate audits, 10 settlements), zero newly appended events, 10/10 symbols, raw data persisted=false. This is carried-forward evidence, not a fresh run.
- Historical collection remains blocked by the existing `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false` gate. No rights flag changed and no raw market data was downloaded. Full top-50 historical tournament and monthly scenario matrix remain NOT TESTED / BLOCKED.
- Challenger family remains 48 with zero matured eligible candidate forecasts. Directional accuracy is NOT CALCULABLE (0 eligible calls); balanced accuracy, precision/recall, MCC, Brier, log loss, ROC-AUC, calibration/ECE, confidence intervals and Holm inference are NOT TESTED. No unsupported accuracy percentage is reported.
- 126/252-session prospective outcomes remain BLOCKED / NOT PROVEN. Independent ledger audit checks hashes/append-only relationships only; it is not predictive certification or external human review.

## Source freshness and opening
- Current TejHQ terms page revision 2026-11-26 confirms personal-use scope, no NSE/BSE exchange licence, exchange rights independently unconfirmed, and raw-data redistribution prohibition: https://tejhq.dev/data-terms
- Current API documentation confirms keyless OHLCV, snapshot, corporate-action and status endpoints; adjusted prices require a free key. No key was requested or used: https://tejhq.dev/docs
- Direct public retrieval of https://api.tejhq.dev/v1/status failed in this run. Latest repository trading date remains 2026-12-18. No trigger update, settlement, or inference that no corporate action occurred.
- 25 Dec is Christmas exchange holiday; no opening-gap score applies. 28 Dec remains the next scheduled session.

## Acceptance
- PASS: PR #171 exact-head recovery (all 4 jobs); PR #171 forecast public-contract and IPO route checks; Render deployment identity; historical shadow ledger integrity snapshot (prior audit only).
- FAIL: PR #171 production acceptance due expected SHA `8cb3cd...` vs actual live `934af443...`.
- BLOCKED: main workflow activation; fresh source date/action feed; historical collection behind unchanged rights gate.
- NOT TESTED: fresh shadow ledger audit/settlement; historical top-50 metrics; monthly walk-forward scenarios; per-symbol/regime metrics; paired baselines; date-cluster bootstrap/Holm; portfolio economics; opening-gap scoring.
- NOT PROVEN: predictive superiority and 126/252-session outcomes.
- NOT PERFORMED: independent external human review. Computational audits do not constitute human certification.

## Next actions and residual risk
1. Correct PR #171 production-smoke expected SHA in a separately reviewed exact-head change; retain live deployment identity checks and fail-closed routes.
2. Reconcile PR #170 activation against current main and exact-head CI; no merge absent explicit approval.
3. Retry TejHQ status/action freshness next run; trigger at most once only if a newer trading_date is verified.
4. Keep rights gate unchanged; do not obtain credentials or access restricted/chargeable adjusted-price data.
5. On 28 Dec, score opening gaps only against pre-open frozen predictions and verified open/previous-close data; keep all missing forecasts and exclusions visible.

All results PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0 spend; no authorization request; no raw data persistence/redistribution; no merge/deployment; no live trading, broker orders or IPO applications. Every decision NO_TRADE.
