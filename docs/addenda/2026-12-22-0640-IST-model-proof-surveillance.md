# MarketIntel MODEL-PROOF surveillance — 22 December 2026, 06:40 IST

## Verified repository state

- Main SHA: `315405fb2cc8cae5302ceb5ecfcedcb6a0f5c5ad`.
- PR #155 is merged at `731d98fdc8abfc8931c1b5adb33c666826143126`.
- PR #170 is OPEN / DRAFT, head `67012dc59d8abbbf64ce32714352b40afc6fcb54`, base SHA `3b296f47702371f8615d521cd77b2107b45da7b2`, mergeable=false. Main vs head is DIVERGED: 3 ahead, 18 behind. No merge.
- Main workflow files still restrict push triggers to `research/model-proof-framework-2026-12-16`; PR #170 adds `main` to both. Main blob SHAs: shadow `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; historical `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`.
- PR-head checks 50878844542, 50878844555, 50878844567 succeeded. Production acceptance run 50878844639 failed at the live read-only acceptance step. No PR-head model-proof workflow execution was found in the commit workflow runs.

## Render deployment state

- Forecast engine: live deploy `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Research endpoint: live deploy `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- Main application: live deploy `dep-dckcbg56e07s73fj0r9g`, commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- All inspected services report free plan. No secrets or environment values read; no deploy initiated.

## Shadow and historical evidence

- `latest_run.json`: completed 2026-12-20T20:18:54Z; latest trading date 2026-12-18; 120 forecasts, 220 gate audits, 10 settlements; 350 total events; zero structural errors; no new events; engine pin `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; model code hash `e3cc61fac8c25cf5aefafe627fac4264a184f936838271a4c87a6ebda64816d4`.
- Ledger blob SHA: `b0acedac7f0824c503040211e39ae280da1e946a`. Structural integrity is not predictive accuracy.
- TejHQ status URL could not be retrieved; runtime DNS also failed. Trading date and corporate-action state therefore remain unknown beyond repository record. No trigger edit, new run or settlement.
- Historical run 50742362682, job 156580304891: nine bounded tests passed; source-rights check passed; strict 2025–2026 collection step skipped because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`. No gate changes. Its 816-byte artifact is not a historical performance result.

## Acceptance status

- Framework and bounded engineering tests: PASS within their stated scope.
- Shadow ledger structural integrity: PASS within its stated scope.
- Main workflow activation: BLOCKED pending reconciliation and approval of PR #170.
- Full historical holdout and top-50 scenario matrix: BLOCKED / NOT TESTED.
- Predictive superiority: NOT PROVEN.
- Full portfolio economics: NOT TESTED.
- External human review: NOT PERFORMED.
- Prospective 126/252-session outcomes: NOT PROVEN until maturity.

All decisions remain NO_TRADE. Data remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0 spend. No raw market bars persisted, no rights bypass, no merge, no deployment, no live trade or IPO execution.

## Next actions

1. Reconcile PR #170 with current main (3 commits ahead, 18 behind), inspect conflicts and exact-head CI; do not merge until the change is safely rebased and verified.
2. Retry TejHQ status and corporate-action feed on next run; never infer missing events from an unavailable source.
3. Keep the historical rights gate unchanged. Search for a genuinely rights-cleared source alternative; do not substitute an unsupported source.
4. Preserve the API 21/60-session test-size defect and propose a separate research-only correction without weakening minimum sample requirements.

## Evidence

- PR: https://github.com/visvin02-tech/Market-Intel/pull/170
- Production acceptance: https://github.com/visvin02-tech/Market-Intel/actions/runs/50878844639
- Historical tournament: https://github.com/visvin02-tech/Market-Intel/actions/runs/50742362682
- TejHQ terms (last updated 2026-11-26): https://tejhq.dev/data-terms
