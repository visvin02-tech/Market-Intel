# MarketIntel MODEL-PROOF surveillance — 24 December 2026, 18:40 IST

## Run disposition

- Overall predictive acceptance: NOT PROVEN.
- Research/data classification: PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- Trading: NO_TRADE; trading_authorized=false.
- Spend: $0; no paid service, key, trial, infrastructure change or overage used.
- No merge, deployment, secret/configuration change, database migration, authorization change, or live execution.

## Repository and PR evidence

- Latest repository commit returned by GitHub commit search: `19cc4de3548af992c58aa9f8185709f16dec004f` (documentation surveillance addendum; 2026-12-24 11:16:39 UTC).
- PR #155: CLOSED/MERGED; head `68a65bb20c65750968db17ce7167c6ce9492a539`; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`.
- PR #170: OPEN/DRAFT; head `67012dc59d8abbbf64ce32714352b40afc6fcb54`; base SHA `3b296f47702371f8615d521cd77b2107b45da7b2`, behind current latest repository commit; not merged.
- PR #171: OPEN/DRAFT; head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`; base SHA `70365def5302a58af8b75400f18c83803467a51a`, behind current latest repository commit; mergeable=false; not merged.
- PR #170 and #171 checks: recovery, IPO route and isolated forecast smoke jobs succeeded; production acceptance smoke failed in both runs.
- PR #171 recovery run `50962099202`: all three barriers PASS; final status aggregation job FAIL. This is not a full workflow PASS.

## Workflow configuration evidence

Main-branch SHA observed by latest commit search: `19cc4de3548af992c58aa9f8185709f16dec004f`.

Main-branch workflow file blob SHAs:
- `.github/workflows/model-shadow-validation.yml`: `c6b884c724d925b1f1fd7d61c485e54c66908e1c`.
- `.github/workflows/model-proof-historical-tournament.yml`: `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`.

Both main-branch push filters still name only `research/model-proof-framework-2026-12-16`; they do not include `main`. PR #170 contains the proposed two-line branch-filter correction but is stale against current main and remains draft. No manual dispatch or trigger-file write was performed.

## Production smoke release identity

Workflow `.github/workflows/production-live-acceptance-smoke.yml` blob SHA `c65d40f86c7d3ad43a71ca0e51112ba997c571e0`.

Its event-aware expected SHA expression is:
```
${{ github.event_name == 'pull_request' && '8cb3cd113dd94df99a8ac8cf12649f8c6135974d' || github.sha }}
```

The latest main-app Render deploy is live at `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`; the prior deploy at `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` is deactivated. This explains why PR smoke waits for the old release SHA and fails even though the current main app is healthy. The production contract must validate the currently deployed main release on PR runs without confusing the PR merge SHA with the Render deploy SHA. Do not weaken route, authorization, readiness or fail-closed checks.

Render current deploy identities:
- Forecast engine: `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deploy `dep-dce26ogn74is738pe56g`, LIVE.
- Main app: `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, deploy `dep-dckcbg56e07s73fj0r9g`, LIVE.
- Research endpoint: `1205f3dc69629eb9095812a8f9da2e5f853024ce`, deploy `dep-dcidhitbedkc73ego4q0`, LIVE.

## Shadow evidence

Latest repository `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e` records:
- Completed 2026-12-20T20:18:54Z; latest trading date 2026-12-18.
- 350 events: 120 forecasts, 220 gate audits, 10 settlements.
- Zero new events and zero new gate audits appended.
- 10/10 symbols loaded; raw market data not persisted.
- Engine pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Rights status `PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED`; trading_authorized=false.

Independent shadow audit blob SHA `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY; 350 events; zero hash errors; zero input reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This audit does not certify predictive accuracy and records external_human_review=NOT_PERFORMED.

Challenger scorecard blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: zero matured candidate forecasts, zero eligible origins/date clusters, 0% maturity coverage, family size 48. Directional accuracy, Brier skill, balanced accuracy, MCC, bootstrap CIs and calibration are null / NOT TESTED. Do not report a percentage where denominator is zero.

## Historical tournament and rights gate

Previously inspected historical tournament run `50740896972`, commit `68a65bb20c65750968db17ce7167c6ce9492a539`, artifact `marketintel-core-eod-holdout-20261214`, SHA-256 `43dbef0c29a3c42c8b2991f65f46d1d454c8c1f64deebf4e14186e7fb903f9dd`. The recorded rights approval gate was false; market-data collection was skipped. This is a fail-closed rights outcome, not a predictive validation result. No restricted data gate was changed.

TejHQ status endpoint `https://api.tejhq.dev/v1/status` was attempted via public web open and direct runtime fetch on this run; both were inaccessible (web internal error; runtime DNS resolution failure). Current source trading date and corporate-action feed completeness remain BLOCKED. Do not infer no action, update trigger, settle outcomes or invent prices. Repository trigger remains unchanged.

Current TejHQ terms page states last updated 2026-11-26; personal-use only under self-serve terms, raw data not redistributable, MIT licence covers code not market data, and TejHQ does not hold exchange licences. Dataset README likewise says data is derived from exchange feeds and exchange rights remain the user's responsibility. Sources:
- https://tejhq.dev/data-terms
- https://tejhq.dev/docs
- https://huggingface.co/datasets/tejhq/indian-markets

## Acceptance matrix

- PR #155 framework merge: PASS (code merged; not model acceptance).
- Shadow ledger integrity: PASS.
- Shadow predictive accuracy: NOT TESTED (zero matured challenger outcomes).
- Historical predictive tournament: BLOCKED by unchanged rights gate; prior artifact is not historical scorecard.
- Main-branch shadow/historical workflow activation: BLOCKED pending reviewed, current-base PR.
- Production live smoke: FAIL (stale PR expected release SHA).
- 21/60-session deployed validation fold adequacy: FAIL / known engine defect; no minimum threshold relaxation.
- Monthly top-50 scenario matrix and strict Jan-Jun -> Jul test: NOT TESTED.
- Bull/bear/sideways/shock/sector/news/liquidity scenario coverage: NOT TESTED where labels are unsupported.
- Opening-gap accuracy: NOT TESTED; no verified paired pre-open frozen forecasts and authoritative open/previous-close feed.
- 126/252-session prospective outcomes: BLOCKED until maturity.
- Full portfolio economics: NOT TESTED.
- External human review: NOT PERFORMED.

## Next actions and residual risk

1. Rebase/reconcile PR #170 and #171 against current main in research scope only; no merge without explicit approval.
2. Correct PR smoke release identity to compare against the actual current deployed main release on PR events, while preserving all route/security checks; test exact workflow behavior.
3. Preserve rights gate. Continue only rights-compliant code, synthetic and structural validation unless existing permitted personal-research source is actually accessible and action/adjustment provenance complete.
4. Do not create scenario or accuracy claims without valid realized labels, complete action data, frozen predictions and independent recomputation.
5. Keep prospective long horizons BLOCKED/NOT PROVEN until mature. External human review remains NOT PERFORMED.

All work remains $0, PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED, NO_TRADE. This addendum is a computational surveillance record, not external certification.
