# MarketIntel model-proof surveillance — 2026-12-19 17:44 IST

**Scope:** Scheduled read-only verification, public-source screening and append-only evidence recording. No raw market data downloaded or retained; no merge, deployment, secret/config change, rights bypass, spend or investment execution.

## Exact repository and CI state

- PR [#155](https://github.com/visvin02-tech/Market-Intel/pull/155) is OPEN / UNMERGED. Exact current head: `8f27f6fc6cf7e8fa2bdfaa7d78a70f42787dac06`; base/main SHA recorded in live PR metadata: `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Seven workflows ran on the exact PR head (run IDs 50480576004, 50480576056, 50480576009, 50480576000, 50480576007, 50480576051, 50480576052): five PASS, two FAIL.
- PASS: model-proof framework tests (50480576004), IPO pre-listing route smoke (50480576056), IPO V2 tests (50480576009), tournament bounded tests/rights gate (50480576000), three-barrier recovery (50480576052).
- FAIL: isolated forecast service smoke (50480576007, job 155761554745) and live production acceptance smoke (50480576051, job 155761555160). Retrieved logs identify a JSONDecodeError on an empty/non-JSON forecast-engine health response in the first; the production acceptance route returned HTTP 503 `FORECAST_ENGINE_UNREACHABLE` / read timeout at `/api/forecast-engine/health` in the second. These are genuine availability/response failures, not evidence of predictive failure. No unchanged rerun was started and no assertions were weakened.
- Historical tournament run 50480576000 passed bounded tests and the rights check, but its collection/strict holdout step was SKIPPED because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`. Artifact 17306488266 is 816 bytes, SHA-256 `65f27f4aea6fee03ada34922f9920cb41acc00037cadf8f159a722b5f7f6397b`; it is rights-gate evidence only, not a historical scorecard.

## Shadow and data-source state

- Re-read `data/shadow/latest_run.json`: latest recorded date 2026-12-16; 10/10 symbols, 60 forecasts, 160 gate audits, 220 events, zero settlements; raw market data not persisted. Blob SHA `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`.
- Re-read `data/shadow/independent_audit.json`: PASS_LEDGER_INTEGRITY, zero errors and zero input reconstruction mismatches, zero settlements; ledger SHA-256 `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`; predictive accuracy NOT CERTIFIED; external human review NOT PERFORMED. File blob SHA `4d0b33700517420775a9347c3de9cd992a386fd9`.
- The existing 252-session AXISBANK gate audit remains adverse and low-power: 10 OOS forecasts / two folds; AUC 0.04; Brier 0.379142 versus baseline 0.278839; regression MAE 0.348667 versus zero-return MAE 0.291201; validation FAIL_OR_INCONCLUSIVE / LOW_POWER_NOT_PROVEN. The official deployed gate reports NOT_SUPPORTED_BY_DEPLOYED_ENGINE. This diagnostic is not a matured prospective settlement.
- Fresh web retrieval of `https://api.tejhq.dev/v1/status` failed with an inaccessible endpoint response. Therefore the current source trading date and corporate-action feed are unverified. No trigger was pushed and no settlement inferred.
- Fresh TejHQ terms page is dated 2026-11-26 and says personal use is free, raw data redistribution is prohibited, and TejHQ has no NSE/BSE/NSE Indices licence; exchange-level rights remain independently unconfirmed. The free Hugging Face adjusted-price copy runs only to the end of the month before last; current adjusted API access is via free key, which was not requested or configured. Sources: https://tejhq.dev/data-terms ; https://tejhq.dev/ ; https://tejhq.dev/blog/bulk-parquet-downloads (18 Dec 2026). All TejHQ-derived results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Render deployment verification

- Research endpoint LIVE: `1205f3dc69629eb9095812a8f9da2e5f853024ce`, deploy `dep-dcidhitbedkc73ego4q0`.
- Forecast engine LIVE and still pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main app LIVE at `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`.
- No deployment or environment values were changed/read.

## Acceptance matrix and next action

| Gate | Status | Evidence / next action |
|---|---|---|
| Bounded engineering tests | PASS (5 workflows) | Exact-head run IDs above; two smoke failures remain open |
| Historical adjusted-price holdout | BLOCKED / NOT PROVEN | Rights gate false; 816-byte artifact is not a scorecard |
| Predictive superiority and corrected benchmark skill | NOT PROVEN | No accepted historical scorecard / untouched holdout |
| Shadow ledger integrity | PASS (integrity only) | Stored audit hash above; rerun independent audit after next ledger mutation |
| Shadow freshness / corporate-action status | BLOCKED | TejHQ status inaccessible; retry next run; no date/action inference |
| Full portfolio economics | NOT TESTED | No full cost/turnover/drawdown simulation |
| Sector/index tests | NOT TESTED | No verified sector and official index panel |
| 126/252-session prospective outcomes | NOT MATURED / NOT PROVEN | Preserve frozen forecasts; settle only with verified complete data |
| External human review | NOT PERFORMED | Computational audit is not external certification |

**Next:** diagnose the empty/non-JSON health response and the 503 upstream timeout separately; change code only if the root cause is reproducible, then run bounded tests. Retry TejHQ status/action retrieval. Keep rights gate closed, production pinned, all decisions NO_TRADE, and spending at $0.
