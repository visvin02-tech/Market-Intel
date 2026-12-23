# MarketIntel MODEL-PROOF surveillance — 2026-12-23 15:40 IST

**Scope:** Read-only GitHub/Render/source verification and append-only evidence. No merge, deployment, secret/config change, rights bypass, spend, or investment execution. All decisions remain NO_TRADE.

## Repository and pull requests

- Main branch exact observed HEAD: `1df6d92b0c53043c9c44750c52e4742ebe47b1c3` (docs surveillance commit, 2026-12-23 09:17:42Z).
- PR #155 is CLOSED / MERGED. Its merge commit is `731d98fdc8abfc8931c1b5adb33c666826143126`; this corrects earlier stale logbook entries that described #155 as open.
- PR #168 is OPEN, non-draft, head `0630a3101e4b8b81dce247b73151c3a74489079c`. Its exact-head checks returned success, including release gate, three-barrier recovery, forecast smoke, IPO smoke and live production acceptance.
- PR #169 is OPEN, non-draft, head `c1f21d02fd418462641a87742cfa098a622ba0e9`; forecast-engine and access-hardening CI runs returned success. This is calibration engineering evidence, not proof of directional skill or calibration on an untouched market holdout.
- PR #170 is OPEN / DRAFT, head `67012dc59d8abbbf64ce32714352b40afc6fcb54`. Its three-barrier, forecast and IPO checks passed, but live production acceptance failed. It proposes adding `main` to shadow and historical workflow push filters; the main-branch files remain research-branch-only pending review.
- PR #171 is OPEN / DRAFT, head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`. Its three-barrier run `50962099202` passed all four jobs, but live production acceptance run `50962099184` failed. The run's environment still expected stale release SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, while the live app correctly reported `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. Retrieved logs show HTTP 200 and healthy service; the failure was the release-SHA wait assertion. PR #171's test-only change does not itself correct that workflow expectation. PR #168 contains the event-aware/ancestry-based workflow correction, so #171 must be rebased/validated against that corrected workflow before acceptance. No test threshold or runtime ancestry check should be weakened.

## Deployment identity

- Render forecast engine latest live deploy: `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` (deploy `dep-dce26ogn74is738pe56g`).
- Render main app latest live deploy: `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` (deploy `dep-dckcbg56e07s73fj0r9g`).
- No deploy was triggered. Do not conflate research branch heads with live deployed commits.

## Shadow evidence and source status

- Main `data/shadow/latest_run.json` is unchanged: latest trading date 2026-12-18; 350 events (120 forecasts, 220 gate audits, 10 settlements); 0 new events in that recorded run; engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; raw market data persisted=false.
- Ledger audit status is VALID; independent audit `PASS_LEDGER_INTEGRITY`, 0 hash errors, 0 reconstruction mismatches, ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This verifies event integrity only, not forecast accuracy or external review.
- Challenger scorecard reports 0 matured candidate settlements, 0 eligible forecasts, 0 date clusters; directional accuracy, balanced accuracy, confidence intervals and benchmark losses are null / NOT TESTED. Do not report an accuracy percentage.
- TejHQ status endpoint `https://api.tejhq.dev/v1/status` was retried and remained inaccessible in this run. Current source trading date and corporate-action completeness therefore remain unverified. No trigger update, settlement, or inference of no corporate action was made. Trigger file remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`.
- TejHQ data remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; exchange-level reuse rights remain unconfirmed. No raw bars were downloaded or committed.

## Acceptance and next actions

- PASS: PR #155 merged; deployed commit identities verified; PR #168 CI and PR #169 CI passed; shadow ledger structural audit passed.
- FAIL / OPEN: PR #171 live production smoke fails on stale expected release SHA. Diagnose through PR #168's event-aware ancestry check and rebase #171; do not repeat the unchanged failed run.
- BLOCKED: main-branch shadow and historical tournament push activation pending PR #170 review/merge; TejHQ current trading date and action feed unavailable.
- NOT TESTED: historical frozen top-50 tournament, monthly expanding-window and Jan–Jun to July strict forward scenario, regime/event strata, bootstrap/Holm inference, untouched confirmatory holdout, and full portfolio economics.
- NOT PROVEN: predictive superiority, prospective directional accuracy, and 126/252-session maturity. The deployed API's 21/60-session fold-size limitation remains a known defect; minimum sample criteria must not be weakened.
- External human review: NOT PERFORMED. Computational ledger audit is not human certification.
- Earliest honest path: fix/rebase the stale-SHA workflow contract, pass exact-head and live acceptance checks, activate main workflow triggers under approved PR, obtain a verifiable new source trading date/action feed within existing personal-use rights, then run and independently recompute the historical/scenario evidence. Longer horizons remain blocked until matured.

**Constraints preserved:** $0 spend; no paid or restricted data; no additional NSE authorization; no merge/deploy in this run; no broker orders or IPO applications; NO_TRADE.
