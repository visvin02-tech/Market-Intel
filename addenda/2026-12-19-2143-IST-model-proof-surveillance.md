# MarketIntel model-proof surveillance — 2026-12-19 21:43 IST

## Exact repository and workflow evidence
- PR #155 is OPEN / UNMERGED; GitHub PR metadata exact head `9e213f9f7e0dd09afd7996d85038b9df1bf88e73`, base/main `62c1b52488922173495cfd00c9edd06d38bdc3e2`. PR: https://github.com/visvin02-tech/Market-Intel/pull/155.
- Seven pull_request workflows associated with exact head completed: three-barrier recovery 50503248175 PASS; model-proof tests 50503248253 PASS; IPO prelisting smoke 50503248191 PASS; IPO V2 tests 50503248172 PASS; historical tournament 50503248226 workflow PASS but data step SKIPPED; forecast smoke 50503248166 FAIL; production acceptance smoke 50503248193 FAIL.
- Forecast smoke job 155831021871 failed at its first GET /health while decoding an empty/non-JSON response; the code calls json.loads before validating content type/body. Production acceptance job 155831021908 failed on /api/forecast-engine/health with HTTP 503 FORECAST_ENGINE_UNREACHABLE / read operation timed out. This reproduces the two distinct failing surfaces. No code patch or unchanged rerun made.
- Historical job 155831021794 passed compile/tests/rights gate; collection step skipped because MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false. Artifact 17315656862 is 816 bytes, SHA-256 `319476f64238abf990be521a6837b42781415120a9e75df506de04def2b01b66`; rights-gate artifact only, not a scorecard. Workflow: https://github.com/visvin02-tech/Market-Intel/actions/runs/50503248226.

## Shadow and data source
- latest_run.json unchanged: source date 2026-12-16, 60 forecasts, 160 gate audits, 220 events, zero settlements; raw market data not persisted. Blob SHA `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`.
- independent audit remains PASS_LEDGER_INTEGRITY, zero errors / input mismatches, zero settlements; ledger SHA-256 `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`; predictive accuracy NOT CERTIFIED; external human review NOT PERFORMED. Audit blob SHA `4d0b33700517420775a9347c3de9cd992a386fd9`.
- Direct TejHQ /v1/status and /openapi.json retrieval failed in this run. No current source trading date or action-feed completeness verified; no trigger or settlement created.
- Fresh public source screening: Hugging Face dataset README states adjusted prices, actions and symbol history are available in the dataset; dataset rows end at the month before last and therefore lag current API. TejHQ terms updated 2026-11-26 permit personal research only, prohibit raw redistribution, and state TejHQ has no NSE/BSE/NSE Indices licence. No adjusted API key requested; no raw data downloaded. Sources: https://huggingface.co/datasets/tejhq/indian-markets ; https://tejhq.dev/data-terms ; https://tejhq.dev/keys. All results PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Render
- Research endpoint latest listed LIVE deployment remains `1205f3dc69629eb9095812a8f9da2e5f853024ce`, deploy `dep-dcidhitbedkc73ego4q0`.
- Forecast engine latest listed LIVE deployment remains pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deploy `dep-dce26ogn74is738pe56g`.
- Main app latest listed LIVE deployment remains `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, deploy `dep-dcfrpi6gekts73e5vq40`.
- Render logs show main app health requests returning 200 through 2026-12-19 16:13:17Z followed by graceful shutdown at 16:13:18Z. Forecast engine log history shows successful startup/health at 15:12:21Z and graceful shutdown at 15:26:46Z; no newer engine startup/health was present in the returned page. This is not proof of continuous availability. No deployment/configuration/secret changes.

## Acceptance and next actions
- Engineering: 5/7 exact-head workflows PASS; two smoke workflows FAIL as detailed above.
- Historical adjusted-price holdout BLOCKED; predictive superiority NOT PROVEN; shadow freshness BLOCKED; full portfolio economics NOT TESTED; sector/index NOT TESTED; 126/252-session prospective outcomes NOT MATURED; external human review NOT PERFORMED.
- Next: patch smoke client to reject empty/non-JSON bodies with explicit diagnostics and bounded retries, then targeted rerun only after a code change. Investigate Render forecast service sleep/startup and upstream proxy timeout without changing production pins. Preserve NSE rights gate and retry TejHQ status/action check next hour. No merge, deployment, credentials, spending, broker orders or IPO applications; every decision NO_TRADE.
