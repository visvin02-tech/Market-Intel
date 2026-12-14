# IPO decision factors: empirical evidence and implementation contract

Date: 2026-12-14

## Evidence base and interpretation

1. Clarke, Khurshed, Pande and Singh, *Sentiment traders & IPO initial returns: The Indian evidence*, Journal of Corporate Finance (2016), DOI 10.1016/j.jcorpfin.2015.10.007. Sample: 362 Indian IPOs (2003–2014). The paper reports that first-day returns are driven by unmet retail demand and supports separating investor-class demand from issuer quality.
2. Neupane, Paudyal and Thapa, *Firm quality or market sentiment: What matters more for IPO investors?*, Journal of Banking & Finance (2014), DOI 10.1016/j.jbankfin.2014.04.010. It finds institutional participation is more closely related to firm quality, while retail participation is strongly influenced by sentiment/GMP. GMP is positively related to listing-day returns but negatively related to six-month aftermarket performance in the reported sample. Therefore GMP must be a separate short-horizon sentiment signal, never a fundamental-quality score or guaranteed return.
3. Singh and Kumar, *Short Run and Long Run Dynamics of Initial Public Offerings: Evidence from India* (2012), DOI 10.1177/227868211200100107. The study of 116 Indian IPOs reports category oversubscription and industry waves as relevant to underpricing; QIB/informed demand and retail/uninformed demand should be retained separately.
4. Seth, Vishwanatha and Prasad, *Allocation to Anchor Investors, Underpricing, and the After-Market Performance of IPOs* (2018), DOI 10.1111/fima.12210. The paper reports that the identity/reputation of anchor investors matters, not merely the existence of an anchor allocation.
5. Sahoo and Rajib, *After Market Pricing Performance of Initial Public Offerings (IPOs): Indian IPO Market 2002–2006*, Vikalpa (2010), DOI 10.1177/0256090920100403. Offer size, leverage, ex-ante uncertainty and issue timing were statistically significant in long-run underperformance tests; subscription and price-to-book were not significant for that long-run outcome. Horizon-specific models are required.
6. Bhurjee and Ramanna, *Preopening auctions and price discovery in initial public offerings*, Journal of Banking & Finance (2024), DOI 10.1016/j.jbankfin.2024.107196. BSE pre-open auction price discovery is informative for listing-day execution decisions. It is a post-allotment/listing-session module, not an input available to pre-application decisions.

## Required model separation

- Issuer underwriting: business model, growth quality, audited profitability, cash conversion, leverage, governance, related-party exposures, valuation vs peers, issue size, fresh issue vs OFS, dilution and use of proceeds.
- Investor demand: QIB, NII and retail subscription separately; capture stage, time, bids/value and allocation denominator. Do not combine categories into one opaque oversubscription scalar.
- Anchor quality: named investor identities, concentration/top-five share, lock-up, price paid and independent reputation evidence. Anchor allocation alone is not live QIB demand.
- Listing sentiment: GMP observations by source and timestamp, freshness, source dispersion, premium as % of issue price and momentum. GMP is unofficial; source mirrors do not count as independent corroboration.
- Market/sector regime: benchmark and sector returns/volatility, IPO calendar congestion, recent listing cohort performance and risk appetite, all timestamped before the decision cut-off.
- Listing-session execution: pre-open indicative price/quantity, order imbalance, liquidity/float and volatility controls. This module must only operate after allotment and on listing day.
- Outcome target: distinguish offer-to-open, offer-to-preopen, offer-to-first-trade, offer-to-close, intraday high/low and 1/5/20/60/120-day market-adjusted returns. Include allotment probability and lot-level net return after fees/taxes where the user objective is allotment-weighted listing gains.

## Validation rules

- Train/test split must be chronological, not random. Use walk-forward validation and keep every IPO from an issuer/issue in one fold.
- Avoid look-ahead: only features observable at the actual application cut-off may enter the pre-application model. Do not use final subscription data for Day-1 recommendations.
- Report calibration, Brier score/log loss for probabilities, precision/recall at the APPLY threshold, top-decile lift, expected net return, drawdown and coverage. Compare against simple baselines: all-apply, no-apply, GMP-only, QIB-only and category-subscription-only.
- Separate mainboard and SME IPOs, bull/sideways/bear regimes, issue-size buckets and sector cohorts.
- Use robust/clustered standard errors for inference; check multicollinearity, missingness, survivorship and selection bias.
- Never auto-adjust thresholds to make a backtest pass. Version every model, feature definition, dataset cut-off and threshold.
- If a required feature is missing or conflicting at decision time, mark that feature unavailable and lower confidence; do not silently impute a favourable value.

## Implementation status

The current repository has seven broad prelisting dimensions, a business-demand module, an optional official-source QIB snapshot and a separate GMP sentiment component in the feature branch. The source-document retrieval/claim-verification pipeline, multi-source exchange snapshot reconciliation, historical IPO outcome dataset, calibrated walk-forward model and listing-day auction module remain explicit engineering work. The engine must not label itself production-complete until these pass end-to-end acceptance.
