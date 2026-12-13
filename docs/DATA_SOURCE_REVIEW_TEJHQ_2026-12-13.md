# Data-source review: TejHQ Indian Markets Parquet — 2026-12-13

## Review outcome
**Candidate for conditional personal-use historical research only. Not yet approved for ingestion into a shared or commercial MarketIntel service.**

## Public coverage and utility
The public Hugging Face dataset `tejhq/indian-markets` advertises:
- NSE equity EOD coverage from 2010-01-04 to current, with roughly 4,100 trading sessions.
- BSE coverage from 2024-07-08 onward.
- Raw EOD prices, adjusted prices, corporate actions, symbol history, liquidity universe and delivery datasets in Parquet.
- The data pipeline uses publicly published NSE/BSE EOD bhavcopy and corporate-action files.
- F&O is not included in the free Parquet dataset; its F&O API access is paid. Do not use that paid API. Use official NSE F&O archives already in the project instead.

## Exact data terms and restrictions
The dataset maintainer's terms (updated 2026-11-26) state:
- Free use is limited to personal use by one individual, including private historical research, backtesting, model training, own trading decisions, local storage and private dashboards.
- Business use, client use, public products, bots/APIs for other users and use inside a business require a paid Pro plan. MarketIntel must not use that paid plan under the zero-purchase rule.
- Raw data may not be published, mirrored, resold or served to others, even under the free terms.
- MIT covers the pipeline code and SDK only, not the market data.
- TejHQ states it holds no licence from NSE/BSE/NSE Indices and cannot grant exchange rights; exchange terms independently apply.
- Data is provided without warranty; corporate-action classification and adjustments can be wrong. Validate against official exchange files before relying on it.
- Free keyless API limits exist, but the Parquet files are available without per-symbol API calls. Prefer the public Parquet download for full history; do not call paid endpoints.

## Safe MarketIntel disposition
1. Do not download, ingest or redistribute the dataset until the project use is confirmed as strictly personal use by one individual.
2. If personal-use-only is confirmed, use Parquet locally for research and private model training; do not commit raw Parquet files to the public GitHub repository or expose them through MarketIntel APIs/dashboard.
3. Record exact dataset commit/hash, retrieval date, README/terms version and per-file hashes.
4. Cross-check random and event-focused samples against official NSE/BSE bhavcopy and corporate-action files. Validate adjusted prices, dividend/split treatment, symbol/ISIN continuity, relistings, delistings, stale ISINs and outlier corrections.
5. Keep F&O data on official free NSE archive sources; do not access TejHQ Retail/Pro F&O endpoints.
6. If the project is used for a business, clients or multiple users, exclude this dataset entirely under the free-only rule and continue with official exchange data whose terms are independently verified.

## Public references
- Maintainer data terms: https://tejhq.dev/data-terms
- Hugging Face dataset card: https://huggingface.co/datasets/tejhq/indian-markets
- Open-source pipeline code: https://github.com/tejhq/tej-bazaar
- The dataset card explicitly distinguishes the MIT pipeline-code licence from the data terms.

**Status:** Public terms reviewed only. No data was downloaded from TejHQ, no API key was requested, and no paid endpoint was accessed.
