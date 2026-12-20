# MarketIntel model-proof surveillance — 2026-12-20 11:42 IST

## Exact repository and workflow evidence
- PR [#155](https://github.com/visvin02-tech/Market-Intel/pull/155) remains OPEN / UNMERGED; current exact head `046d40c2fd60e0e7fef8f85d39a0453273c8b49f`, base/main `62c1b52488922173495cfd00c9edd06d38bdc3e2`. The historical tournament workflow definition at this head is blob `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`; shadow workflow definition is blob `c45cf73b26796b77b33cdd02c93aac00b9dd5f5f`.
- Seven workflows are associated with this exact head (workflow-run lookup): model-proof tests 50584624152 PASS; public-source India market model tournament 50584624174 PASS as a workflow, but actual collection/holdout was SKIPPED; IPO V2 50584624275 PASS; IPO pre-listing smoke 50584624147 PASS; three-barrier recovery 50584624215 PASS; isolated forecast smoke 50584624195 FAIL; live production acceptance smoke 50584624196 FAIL. Thus 5/7 workflow conclusions are successful, but this is not seven-gate model acceptance.
- Failure diagnosis from logs: forecast smoke fails parsing an empty/non-JSON response from the deployed engine at the health route (JSONDecodeError before route assertions). Production acceptance fails on `/api/forecast-engine/health` with HTTP 503 `FORECAST_ENGINE_UNREACHABLE`, underlying read timeout. These are separate availability/response defects; no unchanged rerun, weakened assertion or production change was made.
- Rights-gate job 156085048501 in run 50584624174 confirms `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`; it writes `BLOCKED_DATA_RIGHTS_REVIEW` and skips external collection. Its artifact 17349685146 is 816 bytes, SHA-256 zip digest `a2d1c3383b26f8e99d396d8217df90a9ce0b53e1d86abbc3b66814cc7e9793e5`; this is rights-gate metadata only, not a scorecard. Prior run 50579817984 has the same skipped collection state and an 816-byte gate-only artifact 17346913211. No NSE authorization/credential request is made.

## Shadow ledger and source status
- Current branch files: `latest_run.json` blob SHA `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`; ledger `shadow_predictions.jsonl` blob SHA `3852cd87733eba6c889f1b343d89709bb49e63f7`; independent audit `independent_audit.json` blob SHA `4d0b33700517420775a9347c3de9cd992a386fd9`.
- Latest recorded source date remains 2026-12-16: 60 frozen forecasts, 160 gate audits, 220 total events, zero settlements, 10/10 symbols loaded, no raw market data persisted. Stored independent audit reports PASS_LEDGER_INTEGRITY, zero errors, zero reconstruction mismatches and ledger SHA-256 `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`; it explicitly does not certify predictive accuracy. No new ledger update was made in this run.
- Direct web retrieval of `https://api.tejhq.dev/v1/status` again returned an inaccessible-endpoint error. Therefore current `trading_date` and corporate-action feed completeness are NOT VERIFIED. No trigger was pushed and no settlement was inferred. Public third-party endpoint checks last reached TejHQ on 2026-12-19, which is not a substitute for the source status response.
- TejHQ terms page revision 2026-11-26 confirms free personal research/backtesting/paper use, prohibits raw-data redistribution and states TejHQ has no NSE/BSE/NSE Indices licence; exchange rights remain independently unconfirmed. Source: https://tejhq.dev/data-terms. TejHQ's 18 Dec 2026 blog confirms the public Hugging Face copy is month-lagged; no free key was requested. Source: https://tejhq.dev/blog/bulk-parquet-downloads. All data-derived work remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Model evidence and deployed service
- The stored candidate-validation records are diagnostics, not an accepted historical tournament. The 60-session candidate has only 20 OOS observations (4 folds × 5), AUC 0.5253, Brier 0.2470 versus expanding-rate baseline 0.2636, Brier skill 0.0629, MAE 0.1345 versus zero-return MAE 0.1438, but research power remains LOW_POWER_NOT_PROVEN and provenance is marked USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED. It cannot be reported as accuracy or superiority.
- The 252-session AXISBANK record is adverse and underpowered: 10 OOS observations / 2 folds, AUC 0.04, Brier 0.3791 versus baseline 0.2788, MAE 0.3487 versus zero-return MAE 0.2912, candidate strategy return -80.2% versus same-origin buy-and-hold -27.9%, max drawdown -80.2%; FAIL_OR_INCONCLUSIVE / LOW_POWER_NOT_PROVEN. No prospective settlement is implied.
- The deployed forecast engine remains LIVE on deploy `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. Main app remains LIVE on `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`; isolated research endpoint remains LIVE on `1205f3dc69629eb9095812a8f9da2e5f853024ce`. No deployment, configuration, secret, database, network or billing change was made.
- The deployed engine's known validation defect remains: 21/60-session folds reject with HTTP 422 for insufficient train/test observations or target classes; 126/252 are unsupported by the deployed API. Do not reduce minimum sample criteria.

## Acceptance matrix and next action
| Gate | Status | Evidence / next action |
|---|---|---|
| Deterministic model-proof tests | PASS | Exact-head run 50584624152 |
| Historical adjusted-price holdout | BLOCKED / NOT PROVEN | Rights flag false; only 816-byte gate artifact; no historical scorecard |
| Predictive superiority / corrected benchmark skill | NOT PROVEN | No accepted scorecard, sufficient independent OOS sample or untouched holdout |
| Shadow ledger integrity | PASS (integrity only) | 220-event ledger; stored independent audit; accuracy not certified |
| Shadow freshness / corporate actions | BLOCKED | Status endpoint inaccessible; retry next run; no trigger/settlement |
| Official deployed gate 21/60 | FAIL / ENGINE DEFECT | Insufficient fold observations/classes; preserve sample floor |
| 126/252 prospective outcomes | NOT MATURED / NOT PROVEN | Preserve frozen forecasts; settle only on complete verified prices/actions |
| Portfolio economics, sector/index tests | NOT TESTED | Full portfolio costs/turnover/risk and verified sector/index panels absent |
| External human review | NOT PERFORMED | Computational audit is not external certification |
| Production smoke | FAIL / UNAVAILABLE | Empty/non-JSON engine health response and upstream 503 timeout; diagnose before bounded rerun |

**Controls:** $0 spend; research/shadow only; all decisions NO_TRADE; no merge, deployment, rights bypass, raw-data redistribution, credential request or execution. Next: investigate the forecast health response/timeout as separate faults, retry TejHQ status/action retrieval, and run the exact historical workflow only when an independently rights-permitted source path exists. Do not claim 100%.
