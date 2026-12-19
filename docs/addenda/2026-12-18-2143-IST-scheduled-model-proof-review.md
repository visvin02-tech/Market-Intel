# Scheduled model-proof review — 2026-12-18 21:43 IST

## Scope and safety
Private personal research and software-evidence review only. $0 spend. No key/credentials requested, no NSE authorization requested, no restricted/chargeable source used, no market-data collection initiated, no merge/deployment/configuration mutation, no broker/IPO/live execution. Every decision remains NO_TRADE. All TejHQ-derived results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Exact repository and CI state
- Repository: visvin02-tech/Market-Intel.
- PR #155: OPEN, UNMERGED, mergeable; research branch research/model-proof-framework-2026-12-16.
- Exact PR head: `6eb83686b44be5aa765d0b21ddc25d44cf855826`.
- Base/main: `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Latest PR workflow runs fetched for the exact head (18 Dec 2026): 50323395245 model-proof framework tests SUCCESS; 50323395584 IPO pre-listing route smoke SUCCESS; 50323395430 public-source India market model tournament SUCCESS; 50323395411 isolated forecast service smoke SUCCESS; 50323395312 live production acceptance smoke SUCCESS; 50323395280 IPO Intelligence V2 tests SUCCESS; 50323395308 three-barrier recovery SUCCESS.
- Exact job inspection: run 50323395430 job 155231859935 passed bounded dependency/environment/compile/research tests and rights gate; its step "Collect official EOD and evaluate strict 2025-2026 holdout" was SKIPPED. Thus this run produced no new EOD sample or holdout result. Artifact 17237994673, name marketintel-core-eod-holdout-20261214, size 816 bytes, digest SHA-256 `157d73a73f39fcb5fd6d161165964a4005f81f52e6bd1edc0e08262691d44816`; this is a small core status/evidence artifact, not a market-data result.
- Model-proof run 50323395245 job 155231859850: deterministic proof tests completed successfully. CI proves evaluator/test behavior only, not forecast skill.

## Historical evidence and statistical status
- Prior historical tournament run 50265988758 and derived-only artifact 17213228044 remain the available full historical proof run. Previously verified ZIP SHA-256: `d6193cb66dc571a54ed1beaf90eac2c122bb00dc593e6a1d7befa104c8e81278`.
- Historical mechanical independent audit passed; it is not external human review and does not certify accuracy.
- Existing historical diagnostics show adverse model-vs-zero-return Brier/MAE comparisons at several horizons; 21-session Brier was significantly worse after the declared Holm correction. Longer horizons are underpowered. No statistical superiority demonstrated.
- Current 252-session candidate gate audit embedded in the ledger reports 4,207 bars, two folds, ten OOS forecasts, AUC 0.04, Brier 0.3791 vs baseline 0.2788, balanced accuracy 0.10, return MAE 0.3487 vs zero MAE 0.2912, regression R² -0.418, strategy diagnostic -80.2% vs same-origin buy-and-hold -27.9%, three trades and 0% win rate after its simplified costs. Status LOW_POWER_NOT_PROVEN / FAIL_OR_INCONCLUSIVE. Source and corporate-action adjustments are explicitly not independently authenticated; strategy excludes market impact, taxes, liquidity, borrow and portfolio constraints. This is diagnostic only, not a confirmatory estimate.
- Class-weighting/prior mismatch remains a plausible hypothesis, not a proven causal root cause. Controlled balanced/unweighted/prior-correction ablations and chronological calibration are not evidenced as executed.

## Prospective shadow ledger
- Re-fetched `data/shadow/latest_run.json`, `data/shadow/independent_audit.json`, `data/shadow/shadow_predictions.jsonl`, and `data/shadow/trigger.txt` at exact branch head.
- latest_run: 2026-12-16 trading date; 60 forecasts; 160 gate audits; 0 settlements; 220 events; 10/10 symbols loaded; source TejHQ keyless EOD API; exact deployed engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; raw market data persisted=false; trading_authorized=false.
- Independent audit: PASS_LEDGER_INTEGRITY, zero errors, zero reconstruction mismatches, 220 events, 60 forecasts, 160 gate audits, zero settlements; ledger SHA-256 `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`. The checked-in audit corresponds to the same unchanged ledger; it is not a new execution of the audit binary on this run.
- Ledger file Git blob SHA: `3852cd87733eba6c889f1b343d89709bb49e63f7`; 220 JSONL lines; 60 FORECAST + 160 GATE_AUDIT; no SETTLEMENT events. Trigger remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`.
- Public web retrieval of https://api.tejhq.dev/v1/status was attempted in this run and returned inaccessible/internal error. No current trading_date was obtained. No trigger or settlement was appended; retry on next scheduled run. A failed status/action retrieval is not evidence of no corporate action.

## Fresh source and rights review
- TejHQ data terms, updated 2026-11-26, freshly searched and reviewed: personal-use permission only; no NSE/BSE/NSE Indices licence or written clarification; MIT covers code, not market data; raw data redistribution prohibited; commercial/product use requires separate rights. Source: https://tejhq.dev/data-terms (web evidence ref turn865903search0).
- TejHQ docs crawled 2026-12-18: keyless OHLCV/snapshot/actions/status; adjusted prices, delivery and symbol history require a free API key; broader index-membership/universe, insider/deal and several other endpoints are Retail/Pro. Source: https://tejhq.dev/docs (turn865903search2); free-key endpoint listing https://tejhq.dev/keys (turn865903search1). No key requested. The user's $0 constraint remains satisfied.
- TejHQ says parquet runs to the end of the month before last, while the API carries more recent daily data: https://tejhq.dev/ (turn865903search5). It is not an up-to-date replacement for a current API sample.
- RBI's 8 Oct 2026 WSS handbook confirms DBIE/CIMS data and defined update frequencies, but this search did not establish dataset-level reuse licence plus exact release timestamps suitable for PIT forecasting. Sources: https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=24095 (turn865903search3), https://data.rbi.org.in. RBI macro integration remains NOT TESTED pending per-series terms/release-time evidence.
- SEC EDGAR is relevant only for US company filings, not Indian market prices. No SEC ingestion was started.

## Acceptance matrix
- Exact-head CI/evaluator checks: PASS (software tests only).
- Historical tournament execution and mechanical independent recomputation: PASS (reproducibility only).
- Historical statistical superiority: NOT PROVEN.
- 252-session candidate validation: LOW_POWER_NOT_PROVEN / FAIL_OR_INCONCLUSIVE; source provenance not independently authenticated.
- Controlled class-weighting/prior ablation and calibration: NOT TESTED.
- Untouched confirmatory holdout: BLOCKED; previously inspected 2022+ period cannot be relabelled untouched.
- Prospective shadow ledger integrity: previously PASS; this run re-inspected stored audit, did not generate new events.
- Fresh shadow trading date: BLOCKED (status endpoint inaccessible); no new trigger.
- Settlements: 0; 1/5/21/60/126/252 outcomes NOT PROVEN until matured with complete price and action evidence.
- Sector/index and full portfolio economics: NOT TESTED.
- External human review: NOT PERFORMED.
- Data rights/product clearance: NOT CLEARED; personal research only.
- Deployed forecast engine remains pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; no deployment, merge or code change.
- Next action: continue bounded development-only probability ablations using permitted private-research data already present on ephemeral runners; independently audit candidate outputs; only start new shadow forecasts after a verified new TejHQ date. Preserve the current deployed model and every NO_TRADE gate.
