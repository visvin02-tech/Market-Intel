# Model-proof source-screening and run-3 status — 2026-12-16

## Scope
This note records a source-rights screen and exact-head CI inspection. It does not claim a new market-data ingestion or model-accuracy result.

## Repository / PR state
- Repository: visvin02-tech/Market-Intel
- PR: https://github.com/visvin02-tech/Market-Intel/pull/155
- PR state at inspection: open, not merged; mergeable reported true.
- PR head SHA at inspection: 3e0601c1480f066272afaa02dc0b9b3fc02e796a
- Base main SHA: 62c1b52488922173495cfd00c9edd06d38bdc3e2
- Exact-head pull_request workflow runs observed: 49770998075 (IPO smoke), 49770998116 (forecast smoke), 49770998015 (production acceptance smoke), 49770998245 (model-proof framework tests), 49770998111 (three-barrier recovery). All five reported completed/success.
- These are software/route/recovery checks only. They do not validate predictive skill or rights to historical data.

## Public-source screen performed 2026-12-16
1. SEC EDGAR submissions and XBRL APIs: SEC documentation dated 2024-06-06 says the public data APIs do not require authentication/API keys and provide filing submissions and XBRL company facts; access remains subject to SEC privacy/security and fair-access requirements. This is a potentially useful fundamentals source for US filers, not an equity-price/total-return dataset and not a substitute for Indian market prices.
   - https://www.sec.gov/search-filings/edgar-application-programming-interfaces
   - https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data
   - https://www.sec.gov/about/webmaster-frequently-asked-questions
   - SEC access guidance records a 10 requests/second maximum; implement a lower conservative rate if ever integrated.
2. Hugging Face dataset syncster-data/historical-market-data: search result describes 66.90GB and declares license "other", with data described as research/education and as-is. No explicit commercial redistribution/product-use grant was established from the dataset card. Reject for MarketIntel model certification until exact rights are independently verified. Do not download.
   - https://huggingface.co/datasets/syncster-data/historical-market-data
3. Search results for free historical stock feeds include provider/free-tier and unofficial feeds, but no source with sufficiently verified licence, point-in-time completeness, corporate-action treatment and commercial product rights was established in this run. Reject as authoritative market evidence pending primary terms review.
4. SEC filings can enrich publication-timestamped fundamentals after an implementation preserves acceptance/filing timestamps and XBRL context. They cannot provide price-based labels, liquidity, execution prices, adjusted total returns or delisted-security coverage.

## Data decision
- No new market-price data was collected.
- No NSE access/authorization was requested.
- The previously recovered NSE-derived tournament remains quarantined from model certification because its applicable rights and reuse for this product are not established.
- No synthetic observations are accepted as market evidence.

## Acceptance status
- Evaluator/CI software: PASS for the exact PR head above.
- Rights-cleared market price history: BLOCKED / NOT ESTABLISHED.
- Point-in-time adjusted total-return history: NOT TESTED.
- Corrected historical tournament: BLOCKED.
- Predictive edge and portfolio economics: NOT PROVEN.
- Prospective shadow testing: NOT STARTED / no matured outcomes.
- Independent model acceptance: NOT PROVEN.

## Next concrete actions
- Continue primary-source licence review for a candidate dataset with explicit commercial/product-use permission and survivorship/corporate-action documentation.
- If no suitable source is found, narrow the lawful research scope rather than silently substituting a personal-use feed.
- Build SEC fundamentals ingestion only as a separate US-fundamentals workstream; never label it a price-history replacement.
- Preserve chronological point-in-time joins, filing acceptance timestamps, source hashes and correction histories.
- Keep all trading and broker execution disabled.
