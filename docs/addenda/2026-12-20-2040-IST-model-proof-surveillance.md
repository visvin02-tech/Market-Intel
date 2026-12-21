# MarketIntel MODEL-PROOF surveillance — 2026-12-20 20:40 IST

**Scope:** Read-only evidence inspection plus a research-branch CI dependency repair. No raw market bars were fetched or retained; no data-rights gate was overridden; no merge, Render deployment, secret/config/DB/security change, spend, or investment execution occurred. All decisions remain NO_TRADE.

## Repository and exact-head workflow evidence

- PR [#155](https://github.com/visvin02-tech/Market-Intel/pull/155) was OPEN / UNMERGED at inspected head `3d048755a9e72db61072b869dab235766fcca9a5`; base/main remains `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Exact-head workflow runs: three-barrier recovery 50636532276 FAIL; model-proof tests 50636532271 PASS; forecast service smoke 50636532313 FAIL; IPO V2 50636532270 PASS; production acceptance smoke 50636532281 FAIL; public-source tournament wrapper 50636532282 SUCCESS with collection skipped; challenger tests 50636532323 PASS; IPO pre-listing smoke 50636532320 PASS.
- Three-barrier root cause is now confirmed from run 50636532276, job 156247291968, artifact 17369779836. The full suite collected 201 items but failed collection of `tests/test_probability_challengers.py` and `tests/test_score_shadow_challengers.py` because `sklearn` was missing. Compile, import and API checks passed. The three barrier jobs show job-level SUCCESS because their diagnostic steps use `continue-on-error`; their explicit `passed` outputs were false. The final aggregator therefore correctly failed on false outputs; it is not the primary defect.
- Artifact 17369779836 ZIP SHA-256: `1681465f52fda09dfd8e678edcbe18df3c8e250d6a12c43597eb50731e9778ee`. It contains derived test logs only.
- Repair committed to the research branch: `6b74c4436df1d5c57b527e29fe4fbdf0b9cb8d4e`. Added explicit `scikit-learn` installation to all three recovery barrier dependency commands. This is CI-only, does not alter model logic or acceptance thresholds, and has not been deployed. A fresh exact-head run must confirm the fix.

## Remaining smoke failures

- Forecast service smoke run 50636532313 / job 156246934139 fails because the health request returns an empty/non-JSON body; the harness then raises JSONDecodeError. This is an availability/response-contract failure, not predictive evidence.
- Production acceptance smoke run 50636532281 / job 156246934181 fails at `/api/forecast-engine/health`: main app returns HTTP 503 `FORECAST_ENGINE_UNREACHABLE`, with an upstream read timeout. No retry was made because the underlying service response remains uncorrected.
- Render deploy inspection confirms LIVE commits: research endpoint `1205f3dc69629eb9095812a8f9da2e5f853024ce`; forecast engine `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; main app `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`. No deployment was triggered.

## Shadow ledger and data freshness

- `data/shadow/latest_run.json`: source date 2026-12-18; 10/10 symbols; 120 forecasts; 220 gate audits; 10 settlements; 350 events; zero fetch errors; raw market data not persisted. Forecast engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; model code hash `e3cc61fac8c25cf5aefafe627fac4264a184f936838271a4c87a6ebda64816d4`.
- `data/shadow/independent_audit.json`: PASS_LEDGER_INTEGRITY; zero errors and zero reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This audit verifies integrity only, not predictive accuracy or external review.
- Challenger scorecard: zero matured candidate forecasts, zero unique origins, all 48 comparisons NOT TESTED.
- Fresh web lookup of `https://api.tejhq.dev/v1/status` was inaccessible. TejHQ public docs currently state last ingest 2026-12-18 (published 2026-12-19 01:53 IST), but that is not the live status endpoint and cannot establish a newer source date. No trigger push and no settlement were made. Action-feed state remains unverified.
- TejHQ terms revision 2026-11-26: personal research only, no raw redistribution, no TejHQ NSE/BSE/NSE Indices licence; exchange-level rights independently unconfirmed. Source URLs: https://tejhq.dev/data-terms ; https://api.tejhq.dev/v1/status ; https://tejhq.dev/docs. Results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Historical evidence and acceptance

- Historical workflow 50636532282/job 156246933855 passed bounded tests (9 passed) but skipped external collection because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`. Artifact 17369798711 is 816 bytes, SHA-256 `2932670267437a19d3514fee8343391259a76ad2d8ef06a3fc62c94805379f7c`; it is rights-gate evidence only, not a scorecard.
- Previously independently rechecked historical exploratory metrics remain adverse: Brier skill versus 50% baseline is negative at all six horizons; the 21-session date-cluster interval remains adverse. No new predictive superiority result is available.
- 21/60-session deployed API validation fold-size defect remains; 126/252-session prospective outcomes are not matured; portfolio economics and verified sector/index tests remain NOT TESTED; external human review remains NOT PERFORMED.
- Acceptance: engineering repair implemented, pending exact-head CI; historical predictive superiority NOT PROVEN; prospective candidate superiority NOT TESTED; shadow ledger integrity PASS only; data freshness/action feed BLOCKED; long horizons BLOCKED/NOT PROVEN.
- Next actions: inspect exact-head CI triggered by commit `6b74c4436df1d5c57b527e29fe4fbdf0b9cb8d4e`; if green, close the dependency defect. Continue read-only diagnosis of the two smoke failures; do not weaken their assertions. Recheck TejHQ status/action feed next run and only trigger once if a genuinely newer trading date appears.

