# MarketIntel Market Sensing v2
Mounted router: \`marketintel_market_sensing.py\`, prefix \`/api/market-sensing\`.

Modules: source freshness/HTTPS/independence/conflict gate; walk-forward validation gate; BEAR/BASE/BULL expected value and downside; sector rotation; raw-material and net-unhedged FX margin sensitivity; management promise tracker; analyst revision breadth/dispersion; portfolio concentration/correlation/stress; persistent realized forecast outcomes and Brier calibration.

Endpoints are input-driven. They do not silently fetch/claim market data, invent forecast probabilities, claim predictive validity before out-of-sample tests, or place broker orders. Source origin independence and model validation evidence require external audit. SQLite on Render is ephemeral; durable forecast calibration needs reachable PostgreSQL. Existing bearer-token middleware protects writes.

Test: \`python -m unittest tests.test_marketintel_market_sensing\`.
