# TejHQ Indian Markets — source and rights review

**Review date:** 2026-12-14  
**Pinned dataset revision:** `da5774afd590492578716554982c499fccd10a58`  
**Dataset:** https://huggingface.co/datasets/tejhq/indian-markets  
**Pipeline / data terms:** https://github.com/tejhq/tej-bazaar#license

## Decision

**ADAPT for internal research only; do not treat as a production-authorized exchange feed.** The dataset's own terms state that data is free for personal and research use, while the code is MIT. The author explicitly states that MIT does not license the data and that TejHQ holds no NSE/BSE exchange licence; exchange terms remain independently applicable. Raw Parquet must not be redistributed. MarketIntel will therefore download it only into an ephemeral CI runner, pin the exact dataset revision, and publish only aggregate quality metrics, hashes and reports. No raw data will be committed, attached to artifacts, or ingested into the production API by this audit.

## Coverage and useful fields

The pinned dataset repository describes:
- NSE equity bhavcopy from 2010; BSE equity from 2024-07-08.
- Raw OHLCV, volume, turnover, trades and ISIN fields.
- Corporate actions, back-adjusted prices, symbol history, derived metrics and monthly top-500 liquidity universe.
- The monthly universe is described as using trailing 63-session turnover and historical membership, including instruments that later delisted.
- NSE delivery data is available; F&O is held in a private bucket and is not included in the public Parquet release.

Source references: README coverage and schema sections in the linked repository; dataset card identifies the custom `exchange-public-data` licence.

## Point-in-time and data-quality limitations

1. The published adjusted-price tree is back-adjusted using all actions with ex-dates after each observation. It must not be used directly as a point-in-time feature series. Recompute adjustment factors per evaluation origin, using only actions with ex-date no later than that origin; include actions within the target horizon only in realized target returns.
2. The action schema does not include publication/announcement timestamps. Ex-date is only a proxy for availability; full publication-time PIT cannot be certified.
3. The source convention leaves demergers, rights, buybacks and mergers unadjusted (factor 1.0). These require separate event treatment or exclusion.
4. Pre-2012 NSE rows may lack ISIN and trade counts. BSE begins in July 2024.
5. No fundamentals, macro vintages, F&O/OI or intraday data are in this public release. HAR-RV, derivatives and fundamental/macro claims remain blocked.
6. Dataset's own Yahoo reconciliation is not used as authoritative evidence; MarketIntel will use exchange-derived provenance and independent checks instead.

## Measurable audit gates

- Pin revision and record SHA-256/bytes for every downloaded file.
- Confirm cutoff coverage through 2026-11-11 without using later observations.
- Report raw row counts, symbols, sessions, duplicates, OHLC envelope violations and missing ISIN rates.
- Reconcile adjusted close to close × factor, while separately flagging future-action leakage risk.
- Check action coverage, symbol-history interval overlaps and point-in-time universe membership.
- Upload only `manifest.json`, `quality_report.json` and aggregate `summary.csv`; raw files are ephemeral and deleted with the runner.

## License / cost / security

- Pipeline code: MIT.
- Data: custom `exchange-public-data`, not OSI and not covered by the MIT code licence.
- Terms: free personal/research use; no raw redistribution; exchange terms apply independently.
- Access: public HuggingFace Parquet; no paid API, key, trial or payment method.
- Storage: ephemeral GitHub runner only; no production DB write and no public raw-data artifact.
- Decision: research-only pending quality audit and any required exchange-rights clarification. No BUY/SELL promotion or production feed acceptance.
