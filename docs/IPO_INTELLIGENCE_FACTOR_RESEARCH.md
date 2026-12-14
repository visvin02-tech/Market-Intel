# IPO intelligence research and implementation specification

Updated: 2026-12-14

## Purpose
Build a pre-listing, listing-gain-oriented IPO decision system without confusing unofficial sentiment with verified underwriting. Output is research-only: APPLY / APPLY SPECULATIVELY / WAIT / AVOID / INSUFFICIENT EVIDENCE. No application execution.

## Empirical evidence reviewed
1. Mahalakshmi et al., “Do IPO Certification Mechanisms Work? Empirical Evidence from India” (first online 2021; issue 2024), https://journals.sagepub.com/doi/10.1177/09721509211019707. Study of Indian IPOs 2007–2017 reports QIB subscription influences NII and retail subscription; anchor participation and grading did not have significant overall impact on underpricing. Design implication: model anchor and non-anchor QIB separately, and do not assume anchor presence itself predicts listing gains.
2. Singh & Goel, “Does Regulation Impact the Initial Returns of IPOs? Evidence from Indian Capital Market” (2022), https://journals.sagepub.com/doi/10.1177/00194662221082202. Across 259 IPOs (FY2010–FY2020), oversubscription was the only variable reported with a positive significant association with initial returns in their specification. Design implication: use subscription as a dated, category-specific demand feature, not a deterministic rule.
3. Sahoo, “How do investors' subscription rate and pattern affect underpricing?” (2014), https://www.inderscience.com/info/inarticle.php?artid=64177. Study of 149 Indian IPOs reports positive relationships between subscription rates and underpricing, with institutional demand informing retail response. Design implication: preserve category sequence and timestamps; avoid treating final aggregate oversubscription as if known earlier.
4. Sehgal & Singh, “Determinants of Initial and Long-Run Performance of IPOs in Indian Stock Market” (2008), https://journals.sagepub.com/doi/10.1177/097324700800400403. Historical sample 1992–2001 identifies issuer age, listing delay and subscription as determinants in that period. Design implication: include issuer age and listing delay, but re-estimate on modern regimes rather than importing old coefficients.
5. RBI Annual Report research on Indian mainboard IPOs (2011–12 to 2020–21), https://www.rbi.org.in/Scripts/AnnualReportPublications.aspx?Id=1315. Reports sector differences, oversubscription and lagged Sensex returns as relevant; firm-specific characteristics were not uniformly significant in listing-return regressions. Design implication: include market regime and sector context, and benchmark adjusted rather than raw listing returns.
6. Oraon, “Evaluating the Influence of Grey Market Premium on IPO Subscription and Listing Performance” (2025), https://indianjournalofcapitalmarkets.com/index.php/ijrcm/article/view/175891. Reports GMP did not significantly predict listing price or closing price in its sample, while its subscription relationship was small. Design implication: GMP must be isolated as a noisy unofficial sentiment stream with source dispersion and timestamp decay.
7. Mathur, Joshipura & Kumar, “The Surprising Power of the Pre-IPO Grey Market to Mitigate Information Asymmetry and Winner's Curse” (working paper, posted 2025), https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5100823. Reports GMP contains timely information in its sample. This conflicts with weaker-GMP-predictor findings; treat as a competing hypothesis requiring independent replication, not as established universal truth.
8. SEBI FAQ / ICDR allocation material, https://www.sebi.gov.in/sebi_data/faqfiles/may-2025/1747290561386.pdf and https://www.sebi.gov.in/sebi_data/attachdocs/jul-2025/1753973596389.pdf. Allocation structures differ by issue route and category. Design implication: normalize issue-specific allocation rules before comparing QIB/NII/retail multiples.

## Required factor groups
### A. Fundamental underwriting (never use GMP)
- Revenue quality: audited growth, recurring vs one-off, customer concentration, channel inventory, returns/refunds.
- Profitability and cash conversion: gross margin, EBITDA, PAT, operating cash flow, working capital, capitalised expenses, exceptional items, related-party flows.
- Balance sheet: debt, contingent liabilities, leases, pledges, dilution, use of proceeds and debt repayment.
- Governance: promoter track record, litigation, auditor qualifications/resignations, related-party transactions, regulatory actions, shareholder rights.
- Valuation: P/E only when meaningful; EV/Sales, EV/EBITDA, P/B, FCF yield and scenario valuation when loss-making; peer comparability and growth/margin normalization.
- Issuer/sector quality: age, market share, addressable market, moat, cyclicality, commodity/FX sensitivity, competition and customer economics.
- Issue structure: fresh issue vs OFS, dilution, promoter retention, lock-ins, offer size/free float, selling shareholder incentives, price-band positioning.

### B. Demand and book-building (timestamped; category-specific)
- Anchor book: anchor coverage, investor concentration, investor quality/mandate, allocation lock-in, anchor vs non-anchor distinction.
- Non-anchor QIB: bids, coverage, concentration and change through the book.
- NII split: small and large NII subcategories where applicable; avoid blending into one signal.
- Retail: applications/bids and oversubscription; detect late spikes and application-count concentration.
- Subscription path: Day 1/2/final; same-stage, same-cutoff snapshots; distinguish bids from funded applications and final allotment.
- Demand coherence: compare exchange primary sources; aggregator disagreement triggers uncertainty, never average incompatible snapshots.

### C. Listing sentiment (separate model)
- GMP level, percentage of issue price, change velocity, volatility, source count/dispersion, observation age, time-to-close and market regime.
- Treat each GMP observation as unofficial; store source, observed_at, retrieved_at, issue price reference and raw payload hash.
- Never extrapolate a single dealer quote. Never turn GMP into guaranteed expected return.
- Calibrate against listing open, listing close, first-week close and allotment-adjusted investor return. Use walk-forward and regime splits.

### D. Listing mechanics and expected investor payoff
- Issue price/band, lot size, retail application budget, allotment probability, oversubscription allocation rules, expected net return conditional on allotment, probability of no allotment, downside gap and liquidity.
- Listing open vs issue price is not the same as realizable return. Include listing-day close/exit window, spread, slippage, taxes/fees where relevant.
- For retail decisioning use expected payoff = P(allotment) × E(net return | allotment) − application opportunity cost/risk; show assumptions and uncertainty. Do not assume 1 lot always gets allotment under oversubscription.

### E. Market and regime
- Nifty/Sensex return and volatility before issue close/listing; VIX, breadth, sector momentum, IPO calendar congestion, competing large issues, rates/FX and global risk-off proxies where licensed/public.
- Sector-relative listing performance; distinguish hot/cold issuance regimes.
- Listing delay, issue size, free float and market liquidity.

## Decision architecture
1. Evidence intake: immutable source records, publisher, source class, published/observed/retrieved timestamps, URL, payload hash, parser version, rights status.
2. Claim ledger: extracted atomic claims with entity, period, units, provenance, confidence, contradictions and primary-document reconciliation.
3. Fundamental score: audited/filing-derived factors only; no GMP or subscription contamination.
4. Demand score: category-specific and stage-specific; anchor separate from non-anchor QIB.
5. GMP sentiment score: independent, decay-weighted, dispersion-aware and explicitly unofficial.
6. Listing payoff model: allotment-adjusted and net-of-cost.
7. Regime model: market/sector state at the information cutoff.
8. Decision policy: hard gates for unresolved governance, stale/conflicting evidence, insufficient source coverage and lot affordability; overlay weak QIB/contrary evidence consistently on both positive recommendation tiers.
9. Explanation: factor contribution, confidence interval, missing evidence, contrary case, sensitivity and exact as-of time.
10. Outcome ledger: record predicted probabilities and actual outcomes; evaluate calibration and drift.

## Validation protocol
- Historical IPO universe must include withdrawn, SME/mainboard distinctions, delisted/merged issuers and all outcomes to avoid survivorship bias.
- Freeze all inputs at the decision timestamp. No final subscription or later GMP may leak into earlier decision snapshots.
- Walk-forward chronological evaluation, issue-date grouping, regime splits and untouched final holdout.
- Compare fundamental-only, demand-only, GMP-only, combined and naive baselines. Test incremental information contribution with ablation.
- Metrics: listing-return MAE/RMSE, direction accuracy, Brier/log-loss/calibration for actual probabilistic outputs, expected payoff and realized allotment-adjusted return, drawdown/tail loss, coverage and abstention quality.
- Correct for multiple testing and small samples; bootstrap by IPO/period, not individual quote observations.
- Reject a factor if its apparent contribution vanishes after costs, regime controls, source-quality filters or out-of-sample testing.
- No fitted weights from small samples. Keep transparent rule-based provisional score until sufficient history and stable out-of-sample calibration exist.

## Mandatory regression scenarios
- QIB weak when base decision is APPLY and when base decision is APPLY SPECULATIVELY.
- Anchor book strong but non-anchor QIB weak; never merge the two.
- GMP rising while QIB deteriorates; GMP must not override weak official demand.
- GMP source disagreement, stale observation, single-source observation and missing GMP.
- Aggregator and NSE/BSE snapshot mismatch; different stage or capture time.
- Final subscription accidentally supplied to Day 1 evaluation; reject as look-ahead.
- High oversubscription but weak governance/valuation; hard underwriting gates prevail.
- High GMP but loss-making issuer, high leverage and large OFS; separate sentiment from fundamental score.
- High-quality issuer but negative GMP; do not automatically reject long-term fundamentals when listing-gain objective is not the only objective.
- Lot cost above user capital; never recommend an unaffordable application.
- Missing RHP, restated financials, auditor resignation, litigation, related-party transactions, exceptional gains and negative operating cash flow.
- Reproducibility: identical immutable evidence manifest and policy version must produce identical decision output.

## Open-source engineering patterns to adapt
- QuantConnect LEAN: event-driven deterministic replay and common data/time semantics; adapt only the event-replay contract, not live broker connectivity.
- MLflow: model/dataset/parameter lineage and immutable run metadata; implement lightweight local/PostgreSQL lineage without hosted paid services.
- DVC: dataset manifests, hashes and reproducible artifact references; use immutable manifests and checksums.
- DuckDB/Parquet: local analytical research store with partitioned, columnar data; keep production PostgreSQL as operational ledger.
- Freqtrade lookahead-analysis pattern: perturb future data and assert earlier decisions do not change.
All implementations remain subject to source license, data rights and $0 deployment constraints.
