# 2026-12-18 16:41 IST — scheduled model-proof evidence review

## Historical artifact reinspection
- Historical tournament run #41: https://github.com/visvin02-tech/Market-Intel/actions/runs/50265988758; job 155036013822; all execution, independent audit, raw-cache deletion and artifact-publication steps completed SUCCESS.
- Exact engine SHA: 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636. Research run commit: 6b6aaee9cff90d07426500d2efcc8dff7ded7619. TejHQ dataset revision: 261894de7299e026e4366ea51e5c622ceedaea62. Manifest hash: 2f83eccfbe7f0c900c401093683837057510b38e9f934887636827bb49559893.
- Downloaded artifact 17213228044 and recomputed ZIP SHA-256: d6193cb66dc571a54ed1beaf90eac2c122bb00dc593e6a1d7befa104c8e81278 (matches GitHub artifact digest). Recomputed file SHA-256: scorecard d7925ee0a9e02c45697329dd9e9e1076420eb7746051e2b6ac880b70539f57ec; derived_forecasts 93a80788f1fc4e567958c38ba6a19861ac1d2c2f95eb87f1f21e6728934990ea; manifest 8162544dcb703d8733a5e6973aece59e26cf09a79bc151676ecf24542c3b6231; independent_audit 80ffe4efb7ace2df130cecf72d0c9ad825d86c5f0e565c7fb1a79b1de3472dcd.
- Archive contains only scorecard, derived forecasts, manifest and independent audit. Workflow logs confirm ephemeral cache removal before upload. No raw bars/parquet in artifact.
- Independent audit reports 18 groups and 213,057 rows recomputed, zero errors, Holm and date-cluster bootstrap recomputation. This is computational reproduction only; external human review NOT PERFORMED and no model-accuracy certification.

## Statistical acceptance corrections / gaps
- Reinspection confirms Brier-loss improvement is negative for every scored 1-, 5- and 21-session comparison versus zero-return, historical-mean and momentum baselines. Date-cluster 95% intervals are below zero for those comparisons; Holm-adjusted significance therefore indicates statistically worse Brier loss, not superiority.
- 63/126/252-session comparisons remain LOW_POWER_NOT_PROVEN due insufficient date clusters (18/9/7 respectively).
- Scorecard additionally shows every current sample-power-plan status as NOT_TESTED_MISSING_PREDECLARED_POWER_PLAN and MASE as NOT_TESTED_MISSING_TRAINING_SCALE. The planning table is labelled PLANNING_ONLY and uses development data; it does not substitute for a pre-registered power plan.
- The holdout begins 2022-01-01 but is explicitly EXPLORATORY_ONLY_PREVIOUSLY_INSPECTED_NOT_UNTOUCHED_CONFIRMATORY. No confirmatory superiority claim.
- Sector and official-index validation NOT TESTED. Full portfolio simulation NOT TESTED; 20/40/60 bps per-forecast cost sensitivity is not portfolio economics. No validated buy-and-hold portfolio comparator, position sizing, liquidity/turnover, drawdown, taxes or execution model.
- Source publication time remains assumed next-session 08:30 IST; not independently verified. Point-in-time sector/index and delisting/continuity completeness remain residual risks.

## Prospective shadow and source freshness
- Branch ledger latest_run remains trading_date 2026-12-16; 60 forecasts, 160 gate audits, 0 settlements, 220 events. Independent ledger receipt: PASS_LEDGER_INTEGRITY, 0 errors, 0 reconstruction mismatches; ledger SHA-256 6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218. Integrity is not accuracy certification.
- trigger.txt remains initial-shadow-run-2026-12-16; no trigger changed and no duplicate shadow run dispatched.
- Fresh GET https://api.tejhq.dev/v1/status was attempted via public web retrieval and direct HTTPS fetch; both retrieval routes failed (web endpoint inaccessible; container DNS resolution failure). No current trading_date was established. Therefore freshness is BLOCKED, no absence of corporate actions inferred, no settlement or new forecast appended. Retry next hourly run.

## Render and ingestion endpoint inspection
- Render research endpoint service srv-dcidcj7lot8c73adfa8g is LIVE on Free plan, deploy dep-dcidhitbedkc73ego4q0, commit 1205f3dc69629eb9095812a8f9da2e5f853024ce, branch research/authenticated-continuous-ingestion-2026-12-18. Deploy commit pins the ingestion workflow to the isolated research endpoint. No paid service or spend.
- Repository code on that branch has write-method middleware requiring a bearer API token or narrowly verified GitHub Actions OIDC identity; scheduled collector requests an OIDC token for audience marketintel-nse-ingestion. However no end-to-end authenticated collection run was verified in this check. The ingestion code still fails closed on MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false; user has deferred NSE authorization, so no NSE collection was run.
- Research endpoint Render configuration currently shows public ingress allowlist 0.0.0.0/0. Mutating routes are application-authenticated in code, but public network exposure remains a separate security-review item; no allowlist or auth change made.
- Forecast service remains LIVE deploy dep-dce26ogn74is738pe56g on exact deployed engine SHA 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636. Main app remains LIVE on 8cb3cd113dd94df99a8ac8cf12649f8c6135974d. No deployment, merge, secret/environment read or configuration mutation.

## Fresh public source/rights screen
- TejHQ terms revision 2026-11-26 reconfirmed: private personal research/backtesting/shadow allowed; raw-data redistribution prohibited; TejHQ states it has no NSE/BSE/NSE Indices licence and cannot grant exchange rights; MIT licence covers code only. URLs: https://tejhq.dev/data-terms and https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md.
- RBI DBIE is a public macro/statistical dissemination portal, but this check did not establish a machine-readable licence and release-time contract suitable for PIT forecasting. Do not add it to the model until licence, revision history and observation/release timestamps are verified: https://data.rbi.org.in.
- BSE tariff documentation describes subscription-based market-data products; it is not an unrestricted free historical equity-price alternative. No rights bypass or restricted source used: https://www.bseindia.com/downloads1/Information_Products_Pricing_Sheet.pdf.

## Acceptance matrix and next action
- Historical tournament execution / derived-only artifact / reproducible artifact hashes: PASS.
- Independent computational recomputation: PASS (18 groups, 213,057 rows, zero errors); external human review NOT PERFORMED.
- Historical predictive superiority: NOT PROVEN; adverse Brier comparison at 1/5/21; longer horizons LOW_POWER_NOT_PROVEN.
- Pre-registered sample power plan and MASE: NOT TESTED / missing required scale-plan inputs.
- Untouched confirmatory holdout: BLOCKED; sector/index validation and portfolio economics: NOT TESTED.
- Prospective ledger integrity: PASS; fresh source date, new shadow run and settlement: BLOCKED pending status endpoint and complete price/action data. 126/252 prospective outcomes NOT MATURED.
- Ingestion endpoint: deployed on free research service; OIDC/bearer write gate present in source; end-to-end ingestion NOT VERIFIED; NSE route remains intentionally blocked by user's deferred authorization. Public ingress review OPEN.
- All work PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; $0 spend; no raw data persisted; no merge/deploy to production, no live trades or applications. Every decision NO_TRADE.
