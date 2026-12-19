# MarketIntel model-proof review — 19 December 2026, 04:41 IST

## Verified engineering milestone
The research branch commit reviewed was `fc64ff8ebba4f44de1ba5eb2a3caaa65f6633e7b`, 275 commits ahead and zero behind main `62c1b52488922173495cfd00c9edd06d38bdc3e2`. Seven current-head workflow runs passed:

| Workflow | Run | Result |
|---|---:|---|
| IPO pre-listing live route smoke | 50399767705 | PASS |
| IPO Intelligence V2 tests | 50399767724 | PASS |
| Model-proof framework tests | 50399767766 | PASS |
| Isolated forecast service smoke | 50399767642 | PASS |
| Three-barrier recovery | 50399767718 | PASS (4/4 jobs) |
| Public-source market tournament | 50399767748 | PASS (test and rights gate only) |
| Live production acceptance smoke | 50399767760 | PASS |

Smoke evidence: IPO prelisting and demand health returned HTTP 200 / ready; forecast health returned HTTP 200 and decision route returned HTTP 409 with `MODEL_DECISION_GATE_DISABLED`; production acceptance returned HTTP 200 for health/readiness routes, confirmed expected app commit `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, rejected unauthenticated admin/historical execution requests with HTTP 401, and returned the expected insufficient-history HTTP 422. This verifies service contracts and fail-closed behavior, not predictive performance.

The previous current-head run 50390801531–50390801581 had three smoke failures. Logs showed JSON parsing of empty/non-JSON HTTPError bodies. The later run passed without any production deployment change; do not claim the parser defect was patched. A transient response/retry or service state may explain the recovery; root-cause remediation is not proven.

## Historical data rights gate
Tournament run 50399767748 passed nine tests. Its collection/strict holdout path was explicitly skipped because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`. Artifact 17271448326 (816 bytes), SHA-256 `a1a6a840fc621019c91df86f60697f44ace43663fb36fa0384fd155c5b24a31a`, is a rights-gate artifact, not market observations or a model scorecard. No raw bars were collected or persisted.

## Live deployment and shadow
Render currently reports LIVE commits: research endpoint `1205f3dc69629eb9095812a8f9da2e5f853024ce`; forecast engine `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; main app `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`. No secrets or environment values were read and no deploy was initiated.

Latest shadow metadata remains 2026-12-16: 60 frozen forecasts, 160 gate audits, 220 events, zero settlements; stored audit status VALID with zero errors. latest_run blob SHA `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`. This audit was inspected, not freshly rerun, and does not certify accuracy. TejHQ status endpoint could not be retrieved in this run; no newer date or trigger was assumed.

## Statistical and acceptance position
- Historical reproducibility/software tests: PASS for the specified test jobs.
- Predictive superiority: NOT PROVEN. 126-session diagnostic remains low-power (20 OOS / 4 folds); 252-session diagnostic remains adverse and low-power (10 OOS / 2 folds).
- Challenger ablations and chronological calibration: NOT TESTED.
- Strict untouched holdout: BLOCKED by deferred data-rights gate.
- Sector/index validation and full portfolio economics: NOT TESTED.
- Prospective shadow freshness: BLOCKED; no settlements.
- External human review: NOT PERFORMED. Independent scripts are computational checks, not external certification.
- Long-horizon prospective outcomes: NOT MATURED; remain NOT PROVEN.

## Source screen
TejHQ terms updated 2026-11-26 permit personal research but state TejHQ has no NSE/BSE/NSE Indices licence and prohibit raw-data redistribution. Keyless endpoints cover raw OHLCV, snapshots, actions and status; adjusted prices, delivery and symbol history require a free key; index membership and expanded universe features are paid tier. No key was requested. Sources: https://tejhq.dev/data-terms ; https://tejhq.dev/docs ; https://tejhq.dev/keys ; https://huggingface.co/datasets/tejhq/indian-markets.

RBI DBIE FAQ states research use is permitted with courtesy to DBIE/RBI; DBIE provides downloadable time series. Dataset-specific release vintage and metadata still must be preserved before any series is used. Sources: https://dbieold.rbi.org.in/DBIE/doc/Frequently%20Asked%20Questions%20-%20DBIE.pdf ; https://www.rbi.org.in/Scripts/AboutusDisplay.aspx/AboutUsDisplay.aspx?pg=AllPublications.htm ; https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=24095 (8 October 2026 WSS handbook).

## Controls
$0 spend. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No additional authorization request, restricted/chargeable dataset, raw data artifact, merge, deployment, broker order or investment execution. Every decision remains NO_TRADE. Overall completion is not 100%.
