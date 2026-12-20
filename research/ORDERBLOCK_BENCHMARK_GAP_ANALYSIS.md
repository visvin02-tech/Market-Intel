# OrderBlock benchmark integration — research only

## Benchmarks
- `order-block.com`: normalized one-directional move from session open divided by an approximately 50-calendar-day average daily move; its clean-move rule requires the dominant excursion to exceed 2x the opposite excursion. Its published disclosures say its prices come through licensed vendors/broker interfaces.
- `orderblocks.in`: 218-stock NSE F&O scanner, about two-minute updates; its published strength description normalizes move from open against normal range and penalizes giveback. It publishes demand/supply candle rules, freshness/retests, liquidity levels and sweeps, sector/breadth map.
- The new implementation uses independent, transparent approximations of both strength concepts. It does not copy proprietary code or access either service's paid feed.

## Implemented
- Closed-candle-only Pydantic schema and chronological OHLC validation.
- Benchmark A clean one-sided excursion score.
- Benchmark B retained excursion score after giveback.
- Candle-derived demand/supply zones after displacement and prior-swing break; post-formation invalidation and retest status.
- Equal-high/equal-low liquidity clusters and sweep/reclaim flag.
- Source timestamp, source class and rights status in every analysis response.
- All outputs explicitly set `research_status=RESEARCH_ONLY`, `decision=NO_TRADE`, `orders_placed=false`.

## Deliberate gaps / blockers
- No authorized intraday data feed is configured or inferred. This endpoint accepts explicitly supplied completed candles only; it is not a live scanner.
- `PERSONAL_RESEARCH_ONLY` is permitted only for the user's private research and does not grant product, multi-user or redistribution rights.
- Added a timestamped market-map endpoint for advancing/declining breadth, sector average move, sector breadth, volume ratio and explicit universe coverage. It accepts supplied snapshots only; no live feed or complete F&O universe is configured. Relative-strength comparisons and point-in-time sector mapping still require validated universe data.
- Multi-timeframe confluence must be evaluated only from independently closed 5m/15m/daily bars aligned to a common as-of time; not yet included in this first implementation.
- Predictive edge is unproven. The module has unit tests, not a completed walk-forward tournament. It must not influence trade decisions.
- No proprietary benchmark data, login, scraping, paid feature, broker connection, or execution is used.

## Acceptance gates before any wider release
1. Run CI unit tests and all existing regression tests.
2. Verify no look-ahead, candle-close discipline, zone invalidation/retest, stale-source blocking and rights gates.
3. Obtain a lawful, genuinely free/private-research source and document its terms before loading real intraday candles.
4. Add point-in-time sector mapping and breadth coverage before claiming sector intelligence parity.
5. Complete chronological walk-forward and untouched holdout validation, costs and benchmark comparison. Until then, remain `NO_TRADE`.
