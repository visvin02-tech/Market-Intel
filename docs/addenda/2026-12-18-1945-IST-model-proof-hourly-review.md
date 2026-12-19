# 2026-12-18 19:45 IST — hourly model-proof programme review

## Verified current-head execution
- PR #155: OPEN / UNMERGED. Exact head `f3f0a9571eee2eb9f33436dc3596a9113a0c617f`; base/main `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Current-head pull_request workflow runs: three-barrier recovery 50302791536 SUCCESS; public-source tournament 50302791644 SUCCESS; model-proof framework tests 50302791664 SUCCESS; IPO V2 tests 50302791747 SUCCESS; IPO route smoke 50302791605 SUCCESS; forecast-service smoke 50302791586 SUCCESS; live production acceptance smoke 50302791571 SUCCESS.
- Model-proof job 155160937148: compile + deterministic evaluator test step PASS. This validates evaluator mechanics only, not predictive skill.
- Public-source job 155161128372: targeted tests and environment capture PASS; rights check PASS; external collection step SKIPPED. No new market data acquired.
- Exact-head CI is therefore green, but no model challenger ablation or new historical tournament was executed by these seven workflows.

## Historical evidence unchanged
- Historical tournament run 50265988758 / job 155036013822: SUCCESS; artifact 17213228044 digest SHA-256 `d6193cb66dc571a54ed1beaf90eac2c122bb00dc593e6a1d7befa104c8e81278`; dataset revision `261894de7299e026e4366ea51e5c622ceedaea62`; research run SHA `6b6aaee9cff90d07426500d2efcc8dff7ded7619`; exact deployed engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Historical statistical superiority remains NOT PROVEN; 1/5/21-session probability evidence is adverse or inconclusive, longer horizons low-power. The 2022+ holdout has been inspected and cannot be relabelled confirmatory.
- The latest 252-session candidate diagnostic in the existing ledger remains FAIL_OR_INCONCLUSIVE / LOW_POWER_NOT_PROVEN: 10 OOS forecasts, 2 folds, AUC 0.04, Brier 0.3791 vs baseline 0.2788, balanced accuracy 0.10, strategy simulation -80.2% vs same-origin buy-and-hold -27.9%. Source provenance is not independently authenticated; diagnostic only, not acceptance evidence.

## Shadow status and source freshness
- `data/shadow/latest_run.json` remains dated 2026-12-16: 60 forecasts, 160 gate audits, 0 settlements, 220 ledger events; prior independent ledger integrity PASS, SHA-256 `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`.
- Fresh web open and search of `https://api.tejhq.dev/v1/status` did not return a trading_date. No new trigger was written, no duplicate run dispatched, and no settlement inferred. Retry next hourly run.
- Current TejHQ documentation reviewed: `https://tejhq.dev/data-terms` revision 2026-11-26; `https://tejhq.dev/docs` crawled 2026-12-18; Hugging Face dataset README. Keyless /status, OHLCV, snapshots and actions are documented; adjusted prices and symbol history require a free key; the parquet is delayed through end of month before last; index membership and broader derived endpoints are paid-tier. No key requested or credentials used.
- TejHQ states personal research is allowed but it has no NSE/BSE/NSE Indices licence; exchange rights remain independently unconfirmed. Raw data must not be redistributed. All outputs PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Render deployments inspected
- Research endpoint `srv-dcidcj7lot8c73adfa8g`: live deploy `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- Forecast engine `srv-dcai65p7lnhs73bkr7ng`: live deploy `dep-dce26ogn74is738pe56g`, exact deployed engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main application `srv-dc7rcbvlk1mc73fk1j1g`: live deploy `dep-dcfrpi6gekts73e5vq40`, commit `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`.
- No deployments/configuration/secret changes. Research endpoint public ingress/security review remains open.

## Acceptance delta and next actions
- Current-head software CI: PASS (7/7 workflow runs).
- Rights-gate behavior: PASS; external collection SKIPPED as required.
- Historical execution and mechanical independent audit: PASS; predictive superiority NOT PROVEN.
- Challenger ablation / prior correction / chronological calibration: NOT TESTED; no ablation harness among current PR changed paths.
- Shadow ledger integrity: prior PASS; current source freshness BLOCKED; 0 settlements.
- Sector/index validation and full portfolio economics: NOT TESTED.
- External human review: NOT PERFORMED.
- Long-horizon prospective outcomes: NOT MATURED / NOT PROVEN.
- Next: implement bounded development-only A/B/C/D challenger harness (balanced logistic, unweighted logistic, analytically prior-corrected logistic, one nonlinear challenger) with fold-local preprocessing and chronological OOF calibration; use only pre-holdout development data; same paired observations; independent audit; do not tune against the inspected holdout. Do not weaken power, data-rights or NO_TRADE gates.
- $0 spend; no NSE authorization request; no restricted/chargeable data; no merge/deploy; no live execution.
