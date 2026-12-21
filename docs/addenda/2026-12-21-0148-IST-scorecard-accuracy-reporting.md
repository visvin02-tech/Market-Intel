# MarketIntel challenger scorecard accuracy-reporting patch — 2026-12-21 01:48 IST

A research-only scoring/reporting patch was committed on PR #155; it does not change forecast generation, labels, thresholds, historical observations, settlement identities, model selection or trading permissions.

## Change

- Commit `53671f4c0898f86dc1d4839574067611564838d4`: add explicit directional accuracy percentage, correct-call numerator, eligible denominator, balanced accuracy, up/down precision and recall, MCC, and date-cluster bootstrap interval/status to matured challenger comparisons.
- Commit `9c10a051645e767aa6f7c1486ab8a043f9e352b1`: add tests asserting that zero-matured cells report N/A/null accuracy with zero numerator/denominator (not 0%) and that a deterministic 35-observation test fixture reports its exact directional metrics.
- Add per-horizon accounting for total forecast events, candidate-probability forecasts, matured candidate forecasts, unmatured/excluded forecasts, candidate-probability abstentions and maturity coverage percentage.
- All 48 comparisons remain the fixed family; no model promotion and no trading authorization.

## CI status at recording

- Exact PR head: `9c10a051645e767aa6f7c1486ab8a043f9e352b1`; base/main: `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Challenger tests run 50674704189 / job 156366468254 were IN_PROGRESS at last check.
- Shadow workflow 50674700089 was PENDING with no jobs exposed yet; it was triggered by the scorecard-script change. It may only append forecasts/settlements under the existing rights constraints. No result is claimed until completion and independent audit.
- Model-proof deterministic tests 50674704124 were QUEUED.
- No research branch merge or Render deployment.

## Limits

No current challenger accuracy result is created by this code patch. Existing scorecard remains 0 matched matured challenger forecasts / 48 comparisons untested until exact forecast-ID settlements mature. The separate AXISBANK 252-session gate diagnostic remains preliminary, adverse and low-power (1/10 directional correct; 10% accuracy; AUC 0.04; Brier skill -35.97%). It is not pooled challenger accuracy.

Status: engineering patch committed; CI PENDING; predictive superiority NOT PROVEN; historical rights gate unchanged; external human review NOT PERFORMED. $0; PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; NO_TRADE.
