# 2026-12-19 05:39 IST — model-proof automation review

## Scope and exact evidence

- Repository: `visvin02-tech/Market-Intel`.
- PR #155 remains OPEN / UNMERGED. Exact head observed: `cd3c25fb909f32616f092fa61addb872fbe5f5f9`; base/main: `62c1b52488922173495cfd00c9edd06d38bdc3e2`. No merge, rebase or deployment.
- PR #155 current-head workflow runs: model-proof tests `50408320532` PASS; IPO V2 `50408320484` PASS; IPO route smoke `50408320521` PASS; public-source tournament `50408320526` PASS at tests/rights-gate only; three-barrier recovery `50408320663` PASS; forecast smoke `50408320603` FAIL; production acceptance `50408320511` FAIL. This is 5/7, not the earlier 7/7 on commit `fc64ff8ebba4f44de1ba5eb2a3caaa65f6633e7b`.
- Forecast smoke job `155528076720`: HTTPError handler executes `json.loads(raw.decode())` on an empty/non-JSON error body, causing JSONDecodeError at line 1 column 1. This is the exact failure mechanism. Correct test-harness fix: preserve status and content type; parse JSON only when body is non-empty and valid; retain bounded response excerpt and all semantic assertions.
- Production acceptance job `155528076347`: route `/api/forecast-engine/health` returned HTTP 503 with `FORECAST_ENGINE_UNREACHABLE` / read-operation timeout. This is a real cross-service availability/timeout failure, not merely a JSON parser issue. Do not weaken acceptance or hide 503.
- Render latest live deployments freshly inspected: research endpoint `1205f3dc69629eb9095812a8f9da2e5f853024ce` (deploy `dep-dcidhitbedkc73ego4q0`); forecast engine `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` (deploy `dep-dce26ogn74is738pe56g`); main app `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` (deploy `dep-dcfrpi6gekts73e5vq40`). No secrets/environment values read; no deploy changed.

## New predictive experiment actually executed

- Separate PR #160: `research/predictive-accuracy-ablation-clean-2026-12-17`, exact experiment head `80857e5027dec5d90c9b1ed1ea35d2832a10b8a9`; workflow run `50215654462`, job `154870623093`, completed SUCCESS.
- The run fetched exact deployed forecast engine `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, used TejHQ dataset revision `36fc5ca4be05034869dd093ff4b765b3fc15c115`, 20 symbols, 640,392 forecast rows and 72 predeclared comparisons across 1/5/21-session horizons, two feature sets and four probability variants. The chronological 80/20 calibration split was fold-local. The independent audit recomputed 72 groups and all 640,392 rows with zero errors.
- Artifact `17192625878`, SHA-256 `fd407d25976bfbd465ae9dd2f0d2270f58ea102fdefd1f773397c012ae58544a`. It contains scorecard, derived forecast rows and independent audit only; workflow log states raw market data was not included. No raw parquet/bars were committed. Large derived forecast CSV was retained only in the workflow artifact as declared by the experiment.
- Independent audit: `PASS_MECHANICAL_REPRODUCIBILITY`; 72 groups, 640,392 rows, zero errors; explicitly `not_a_predictive_edge_certificate=true`; external human review NOT PERFORMED.
- Scorecard status: `EXPLORATORY_ABLATION_NOT_CONFIRMATORY`; manifest hash `054fb841eee6790725162e519d6279cd5f03b961f7717db1d6d6d2d3b4757d8e`; dataset revision above; rights label `PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED`.
- Results across all 72 comparisons: zero Holm-adjusted p-values below 0.05; zero date-cluster bootstrap confidence intervals with lower bound above zero; only one comparison had positive Brier skill (1-session technical-only balanced logistic vs 20-session momentum, +0.0000371), but its CI spans zero, Holm-adjusted p=1.0 and log-loss skill is negative. All other Brier skills are non-positive. Thus no statistical superiority demonstrated.
- Sample sizes: 21,429 (1-session), 4,261 (5-session), 993 (21-session) rows, each from 20 sampled stocks. These rows are not independent; date-cluster bootstrap used 5-date blocks and 4,000 draws.
- Limitations: 20-stock deterministic sample from frozen 50; sample-derived market context is not official index/sector data; no official sector/index, macro or fundamentals; per-row publication timestamp absent and next-session 08:30 IST is an unverified assumption; no full portfolio simulation, execution costs or prospective confirmation. The 2022+ sample has already been inspected, so this is exploratory, not untouched confirmatory holdout.
- PR #161 proposes broader return-regression challengers but its push workflow was not observed on this run. Do not describe its scope as executed.

## Shadow and data source

- `data/shadow/latest_run.json` blob SHA `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`: latest trading date 2026-12-16; 60 forecasts, 160 gate audits, 220 events, zero settlements; stored ledger audit VALID; deployed engine SHA matches pinned commit; raw_market_data_persisted=false. This stored audit was inspected, not freshly rerun.
- TejHQ status endpoint `https://api.tejhq.dev/v1/status` could not be retrieved through web this run. No new trading date, action-feed state, trigger or settlement is claimed.
- TejHQ terms revision 2026-11-26: https://tejhq.dev/data-terms. Personal private research is allowed; raw redistribution prohibited; TejHQ has no NSE/BSE/NSE Indices licence and cannot grant exchange rights. API docs https://tejhq.dev/docs and free-key page https://tejhq.dev/keys distinguish keyless raw OHLCV/actions/status from adjusted-price access requiring a free key. No key requested. Results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- RBI DBIE FAQ says research use is permitted with courtesy to DBIE/RBI (https://dbieold.rbi.org.in/DBIE/doc/Frequently%20Asked%20Questions%20-%20DBIE.pdf); RBI's 8 Oct 2026 Weekly Statistical Supplement handbook documents downloadable long time series (https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=24095). No macro series ingested because series-specific vintage/release metadata was not collected in this run.

## Acceptance and next actions

- PASS: PR #155 model-proof unit tests; independent ablation mechanical recomputation; current live deployment SHA inspection; TejHQ rights constraints documented.
- FAIL: PR #155 current-head forecast smoke and production acceptance smoke (specific failures above).
- BLOCKED: strict fresh historical holdout / exchange-rights-approved collection; prospective shadow freshness; settlement until complete adjusted-price and action data; long horizons not matured.
- NOT TESTED: full cost-aware portfolio simulation, verified sector/index tests, macro/fundamental factors, independent external human review.
- Statistical superiority: NOT PROVEN. Every decision remains NO_TRADE.
- Next: fix HTTPError parsing in the smoke harness on a research branch; separately diagnose the 503 forecast-health proxy timeout with bounded read-only telemetry, without increasing timeouts blindly or weakening gates; rerun only after code correction. Keep PR #155 unmerged. Preserve 126/252 horizons as diagnostic until mature and adequately powered.
- Safe operations: $0; no credential request, rights bypass, raw data redistribution, merge, deployment, DB migration, secret change, live trade, broker order or IPO application.
