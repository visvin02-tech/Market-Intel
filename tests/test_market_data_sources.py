from datetime import datetime, timezone, timedelta
import pytest
from market_data_sources import PriceBatch, MarketPrice, validate_batch

def make_batch(as_of=None, prices=None):
    stamp = as_of or datetime.now(timezone.utc).isoformat()
    prices = prices or [MarketPrice(symbol="NIFTY", price=22500, timestamp=stamp, source="licensed-feed")]
    return PriceBatch(source="licensed-feed", source_url="https://provider.example/api", as_of=stamp, prices=prices)

def test_fresh_batch_passes():
    out = validate_batch(make_batch())
    assert out["fresh"] is True
    assert out["prices"][0]["symbol"] == "NIFTY"

def test_stale_batch_fails_closed():
    old = (datetime.now(timezone.utc) - timedelta(hours=1)).isoformat()
    with pytest.raises(ValueError, match="stale"):
        validate_batch(make_batch(as_of=old))

def test_non_https_source_rejected():
    batch = make_batch()
    batch.source_url = "http://unsecured.example/feed"
    with pytest.raises(ValueError, match="HTTPS"):
        validate_batch(batch)

def test_conflicting_duplicate_symbol_rejected():
    stamp = datetime.now(timezone.utc).isoformat()
    items = [
        MarketPrice(symbol="NIFTY", price=22500, timestamp=stamp, source="licensed-feed"),
        MarketPrice(symbol="NIFTY", price=22400, timestamp=stamp, source="licensed-feed")
    ]
    with pytest.raises(ValueError, match="Conflicting"):
        validate_batch(make_batch(prices=items))
