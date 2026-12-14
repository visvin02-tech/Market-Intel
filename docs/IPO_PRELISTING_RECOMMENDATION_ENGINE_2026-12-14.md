# IPO pre-listing recommendation engine — 2026-12-14

## Code inspection findings
- Existing `ipo_decision.score()` only marks evidence complete when all seven manually entered dimensions are present, `filing_verified` and `evidence_verified` are manually set true, every source reference is merely HTTPS, the as-of date parses, and there are no critical gaps. The exchange IPO feed does not populate or verify this underwriting dossier. Consequently, discovery records cannot become a recommendation without a separate manual enrichment step.
- Existing `ipo_demand_intelligence.assess()` is a separate API and is not consumed by `ipo_decision.make_report()`. It requires full factor coverage and linkage, primary plus independent evidence, two competitor benchmarks and customer-experience evidence. Its positive business-pull result still says to wait for institutional confirmation if QIB is absent. That is inappropriate before subscription opens.
- The existing IPO engines accept analyst-entered scores and caller-asserted verification flags; they do not independently establish document truth. They must not imply automated underwriting or calibrated listing-gain probabilities.
- No live share-price feed is referenced by either existing IPO application endpoint. The confusion is an architecture/presentation problem: the current IPO recommendation path has no separate, explicit pre-listing decision contract, while the general MarketIntel trading readiness gate is live-data dependent.
- GMP is correctly excluded from the underwriting score. Preserve that rule.

## Change implemented on this branch
- Added `ipo_prelisting.py`, a distinct pre-listing decision API:
  - `GET /api/ipo/prelisting-health`
  - `POST /api/ipo/prelisting-recommendation`
- It returns explicit `APPLY`, `APPLY SPECULATIVELY`, `WAIT / REASSESS`, `AVOID`, or `INSUFFICIENT EVIDENCE`.
- It does not require live share prices, intraday OHLCV, broker connectivity, or QIB subscription before the subscription window opens.
- It uses seven weighted dimensions: business quality (15), financial quality (15), valuation (20), governance (15), issue structure (10), demand/positioning (10), and listing-gain setup (15). Every factor must be scored and evidence-linked; at least one primary and one independent source, no unresolved critical gaps, and a lot within declared capital are required. Governance, financial quality, valuation and listing-gain setup have explicit hard-weakness floors.
- The previously separate business-demand engine is now optionally linked through `demand_assessment`: when its complete, evidence-linked assessment is supplied, its business-pull score populates the demand/positioning factor. An incomplete linked demand dossier fails closed. Before subscription opens, QIB is not required; when subscription-stage QIB data is supplied, a fresh official NSE/BSE snapshot is used as a risk modifier. Missing/stale QIB after the window opens downgrades APPLY to APPLY SPECULATIVELY; low QIB can block APPLY.
- Listing scenarios are explicitly labelled user/analyst-supplied arithmetic, not forecasts or probabilities. The engine does not claim a calibrated probability of listing gains.
- Mounted the new router in `main.py`, advertised the routes, and added the routes to the CI API smoke assertion.
- Added regression tests for pre-subscription APPLY without live data/QIB, critical weakness, factor evidence linkage, capital eligibility, official/matching QIB snapshots, unresolved contrary evidence, business-demand integration and route mounting.
- Added a dashboard form for seven factor scores, primary/independent dated evidence, optional detailed demand-assessment JSON, critical gaps, contrary evidence and optional official QIB subscription data.

## Safety and release status
- Branch: `fix/ipo-prelisting-recommendation-engine`; based on main SHA `235436c229427f829cb3e1d476dd97c97e408584`.
- This is an isolated feature branch and remains unmerged pending the latest exact-head CI result. No production deployment, application, broker order, database migration, paid service or secret access was performed.
- The three-barrier CI and forecast integration smoke have passed on the prior code head; the latest dashboard-integrated exact PR head is undergoing its own CI run. Do not call this production-ready until that exact-head compile/import, full test suite and API route smoke pass, followed by production route verification.
- Source URLs, source classes, timestamps and score linkage are structurally validated; this code does not independently verify the truth of source contents. A listing-gain probability remains unavailable until a validated, leakage-free IPO outcomes dataset is built and calibrated.
- Next: finish exact-head CI; then merge only after checks pass and verify the Render deployment, protected API routes and dashboard end-to-end against source-backed IPO dossiers. Keep all application execution manual and user-controlled.
