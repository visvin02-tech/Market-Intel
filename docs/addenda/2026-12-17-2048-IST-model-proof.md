# MarketIntel completion addendum — 2026-12-17 20:48 IST

Status: PARTIAL / RESEARCH ONLY / NO_TRADE. $0 spend. No merge or deployment.

## Repository and deployment verification
- PR #155 remains OPEN, unmerged. Head: a8f53837040a8c0551a0a70513dce899179a5b0f on research/model-proof-framework-2026-12-16. Main: 62c1b52488922173495cfd00c9edd06d38bdc3e2. Evidence: https://github.com/visvin02-tech/Market-Intel/pull/155
- Forecast Render service srv-dcai65p7lnhs73bkr7ng: LIVE deploy dep-dce26ogn74is738pe56g, exact SHA 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636. Main service srv-dc7rcbvlk1mc73fk1j1g: LIVE deploy dep-dcfrpi6gekts73e5vq40, SHA 8cb3cd113dd94df99a8ac8cf12649f8c6135974d. Read-only deployment inspection only; no environment values or secrets read.
- Five research branch workflows completed successfully on head a8f5383: deterministic proof tests 50072387298; public-source model tournament smoke 50072387356; forecast service smoke 50072387328; production acceptance smoke 50072387380; IPO route smoke 500723873? (run inventory 50072387380, 50072387356, 50072387328, 50072387319, 50072387298; recovery checks 50072387319). These are engineering/smoke tests, not model skill proof.

## Historical evidence
- Tournament 50040612285: completed success. Previously published derived scorecard: 213,057 observations, 50 frozen cohort / 49 scored, 18 independently recomputed metric groups, zero audit errors. Artifact remains available: https://github.com/visvin02-tech/Market-Intel/actions/runs/50040612285
- Ablation 50042946568: completed failure at independent audit. Experiment itself produced 643,752 rows, 20 symbols, 72 groups; dataset revision 36fc5ca4be05034869dd093ff4b765b3fc15c115; manifest hash 01fbcbb825d19474c42a12d8d6dc7d6d7e614391073d9dc6a10edcbf01c8fd68. Independent audit reported 73 errors. Full job log confirms error_count=73 after recomputing 72 groups. Artifact zip SHA-256 f8f16251249c5ee56c8db41ffd5dbfa2a0bc0343eb7c6ce1043409689b71d762. Evidence: https://github.com/visvin02-tech/Market-Intel/actions/runs/50042946568
- Prior diagnosis remains: 72 bootstrap count field mismatches and one chronology/target overlap defect. No correction or rerun verified in this cycle. The experiment is NOT ACCEPTED.
- Shadow latest_run.json is unchanged at trading date 2026-12-16: 60 forecasts, 160 gate audits, 220 events, zero settlements, ledger integrity VALID. Model code hash ee4264a1408e5ae48f538e8806bc786e3817bd78ff6e6ace808ef1c4a91315f7; source status PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED. File blob SHA 9eea92aa4c0399a0b6378390a1f0d852a0ffd668. Evidence: https://github.com/visvin02-tech/Market-Intel/blob/research/model-proof-framework-2026-12-16/data/shadow/latest_run.json
- TejHQ current /v1/status could not be fetched directly in this cycle. Search-indexed public status connector evidence was last reached 2026-12-16, not a current API response. Therefore no new 2026-12-17 trading date was confirmed and no trigger was written. Retry next hourly check.

## Newly confirmed data/validation limitations
- Candidate shadow validation in ledger shows 20 OOS forecasts per horizon (four folds x five origins through 126; two folds x five origins at 252), below the required 30; LOW_POWER_NOT_PROVEN. At 126/252 the deployed official gate is NOT_SUPPORTED_BY_DEPLOYED_ENGINE.
- Candidate diagnostics contain missing factor fields: benchmark/sector return, market volatility/breadth, India VIX, USDINR, crude, yields, macro, FII/DII, delivery/turnover, fundamentals, derivatives and event-calendar fields. factor_features_used is empty. Sector/index/macro factor tests remain NOT TESTED.
- Official engine gate abstained/rejected some folds for insufficient train/test observations or target classes; current 60-session API test_size=80 limitation remains a real defect, not waived.
- No verified matured settlements. Corporate-action windows remain excluded.

## Rights and use
- TejHQ terms page states last updated 2026-11-26; personal research/backtesting/private shadow is permitted by TejHQ terms, raw-data redistribution prohibited, and TejHQ has no NSE/BSE/NSE Indices licence. Exchange rights remain independently unconfirmed. Source: https://tejhq.dev/data-terms
- This evidence is PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No raw bars/parquet committed or attached. No paid API, paid data, trial, upgrade, NSE authorization or restricted endpoint used.

## Acceptance snapshot
- Historical computational reproducibility: PASS for the defined exploratory tournament only.
- Ablation independent acceptance: FAIL / NOT ACCEPTED (73 audit errors).
- Prospective ledger integrity: PASS as of 2026-12-16; predictive accuracy NOT PROVEN.
- Short/medium/long prospective settlement: BLOCKED / NOT MATURED / NOT PROVEN as applicable.
- Statistical predictive superiority: NOT PROVEN; low power at candidate horizon folds.
- Full portfolio economics, sector/index/macro factors, external human review: NOT TESTED / NOT PERFORMED.
- External human review: NOT PERFORMED. Independent scripts are computational checks, not human certification.
- All decisions remain NO_TRADE.

## Next actions
1. Fix schema alignment and fold-boundary non-overlap in the research experiment; add regression tests; then run bounded tests and a new full experiment at a new immutable run ID.
2. Re-run independent audit and preserve exact artifact/manifest hashes.
3. Retry TejHQ status and only trigger once if its actual trading_date exceeds latest_run date; inspect corporate actions before any settlement.
4. Continue prospective frozen shadow; do not backfill/rewrite forecasts.
5. Keep PR #155 unmerged and both production deployments unchanged pending explicit approval and evidence gates.
