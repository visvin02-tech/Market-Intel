# MarketIntel public-source rights screen — 2026-12-27 11:45 IST

**Purpose:** Identify potentially reusable zero-cost macro or market datasets without fetching or persisting market bars. No restricted data accessed; no authorization request made.

## Findings

- [SEBI Circular 2022/25](https://www.sebi.gov.in/sebi_data/attachdocs/feb-2022/1645780830035.pdf) states regulatory reporting/disclosure data required to be in the public domain should be available free for viewing, download and value-added use, and chargeable data should be identified. This is a candidate rights basis only for the specific reporting/disclosure datasets within its scope; it does not establish that all exchange market-price/index datasets are free or licensed for this workflow.
- [NSE Data Sharing & Usage Policy](https://www.nseindia.in/static/market-data/nse-data-policy) describes subscriber agreements, use restrictions and redistribution limits. [NSE EOD/Historical subscription page](https://nseindia.in/static/market-data/eod-historical-data-subscription) lists subscription-based EOD/historical order-and-trade products. Therefore do not use those chargeable products under the $0 rule.
- [NSE Data for Research](https://www.nse.in/static/research/initiatives-data-for-research) says access is limited to academic and non-commercial research projects and requires an application. No application or authorization request is made, consistent with the user's instruction; not an available source for this programme unless a future permitted route already exists.
- [OGD India Government Open Data License](https://data.gov.in/Godl) allows reuse subject to attribution and license conditions, but each candidate dataset still needs an explicit GODL license marker and provenance. The portal's general [copyright policy](https://data.gov.in/policies) separately requires permission for some material and excludes third-party rights. No specific equity-price/index dataset with verified GODL license and publication timestamps was accepted in this screen.
- [RBI DBIE](https://data.rbi.org.in) remains a plausible macro-series source; RBI's 21 June 2024 notice confirms the portal moved to `data.rbi.org.in`. A specific series-level reuse license and release/vintage timestamp policy were not verified here. Macro series remain NOT CLEARED / NOT TESTED pending series-level evidence.
- [TejHQ terms](https://tejhq.dev/data-terms), updated 2026-11-26, expressly limit use to personal/private research and state TejHQ holds no NSE/BSE/NSE Indices licence. Keep it out of product/multi-user/commercial use; raw data not redistributed.

## Status

- PASS: public policy pages and terms retrieved and compared.
- BLOCKED: no newly identified zero-cost Indian equity price/index source with both explicit reuse permission and point-in-time publication timestamps verified.
- NOT TESTED: RBI series-specific licensing/release vintages; specific OGD equity/market datasets; licensed sector/index total-return series.
- Next: screen individual OGD dataset metadata and RBI series metadata only; do not fetch market data or treat portal-wide openness as a blanket license.
- Constraint: $0, no credentials, no chargeable/restricted datasets, no rights bypass, no raw market bars. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; NO_TRADE.
