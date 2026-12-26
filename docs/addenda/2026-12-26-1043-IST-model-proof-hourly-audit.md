# MarketIntel MODEL-PROOF hourly audit — 2026-12-26 10:43 IST

**Classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. Every decision remains NO_TRADE. Spend: $0. No raw market data is included.

## Repository and workflow evidence
- Main HEAD observed: `23e656fc6467a4c493a3f160862c9489d644921c` (2026-12-26T04:18:17Z).
- PR #155: CLOSED / MERGED; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`.
- PR #170: OPEN / DRAFT, head `67012dc59d8abbbf64ce32714352b40afc6fcb54`, base main `3b296f47702371f8615d521cd77b2107b45da7b2`. Its two-line workflow branch-filter repair is not merged. No merge or dispatch performed.
- Both main workflow files still filter push events to only `research/model-proof-framework-2026-12-16`; they do not include `main`. This confirms the trigger gap addressed by PR #170.
- Recent main Actions runs: source refresh `51899863864` SUCCESS at `2026-12-26T04:58:26Z`; post-test health monitor `51898136843` SUCCESS at `04:41:23Z`; three-barrier recovery `51895707759` FAILURE at `04:18:19Z`. These do not establish that either model-proof workflow ran.
- PR #170 check-runs showed no model-proof-specific check; commit status contexts were empty. No workflow dispatch, trigger commit, merge or deployment was performed.

## Shadow state and data rights
- `data/shadow/latest_run.json`: latest trading date `2026-12-18`, completed `2026-12-20T20:18:54.038604Z`, 350 events (120 forecasts, 220 gate audits, 10 settlements), zero new events; stored ledger audit VALID with no errors. This is repository-recorded status, not a fresh independent ledger audit in this run.
- Source status URL `https://api.tejhq.dev/v1/status` was not accessible through available retrieval. Current source date and corporate-action feed state are UNKNOWN. No no-action inference, trigger update or settlement was made.
- Source rights remain `PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED`; no raw bars were downloaded or persisted.
- Existing candidate evidence includes LOW_POWER_NOT_PROVEN and FAIL_OR_INCONCLUSIVE gates. No predictive superiority claim.

## Deployment identity
- Render forecast engine service `srv-dcai65p7lnhs73bkr7ng`; live deploy `dep-dce26ogn74is738pe56g`; exact SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. Read-only inspection; no secrets/environment values accessed.

## Acceptance status
- PASS: exact forecast-engine live deployment SHA verified.
- PASS: main branch, PR #155 and PR #170 exact heads inspected.
- PASS: workflow trigger root cause confirmed in both main workflow files; proposed fix remains draft.
- PASS (repository-recorded, not freshly recomputed): ledger audit status VALID.
- BLOCKED: fresh TejHQ status/action feed; new-date trigger and settlement decision cannot be established.
- BLOCKED: historical tournament; rights and point-in-time source evidence insufficient for acceptance.
- NOT TESTED: scenario-by-symbol/month/regime matrix, opening-gap scoring, full portfolio simulation, fresh independent scorecard recomputation.
- NOT PROVEN: predictive superiority and 21/60/126/252-session outcomes.
- NOT PERFORMED: external independent human review.

## SHA-256 evidence
- latest_run.json: `060e0323f82abdad3a28bf225fb535a0ab2b00ea02243ac961b44c3a10666857`
- shadow_predictions.jsonl: `34f5cb45be56e3b897f5c8caa9a331c0dcaf0f3c9c13b42563cf0d4e9add30e9`
- logbook before append: `78ee9529469bc0c14902b8bcfcdb77d19410bff5acdfaedfc7abb19780369667`
- Git blob SHAs (not SHA-256): latest_run `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; ledger `b0acedac7f0824c503040211e39ae280da1e946a`; logbook preappend `53d2a7660f08701cb50530896f8b85e6745ff674`.

## Next action and residual risk
1. Keep PR #170 draft until exact-head CI and workflow-trigger checks are verified; do not merge without explicit approval.
2. Retry TejHQ status/action feed next scheduled run; if a newer trading date is proven, trigger once only using current trigger blob SHA.
3. Do not treat stored structural status as accuracy proof.
4. Keep historical data behind the existing rights gate; do not bypass it.
5. Preserve missing scenario and long-horizon cells as BLOCKED / NOT TESTED / NOT PROVEN.

No trading, authorization request, paid service, raw-data export, merge, deployment or workflow retry was performed.
