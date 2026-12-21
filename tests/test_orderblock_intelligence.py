import unittest
from datetime import datetime, timedelta, timezone
from orderblock_intelligence import Candle, ScanRequest, MarketMapRequest, MarketMapItem, _strength, _liquidity, _zones, analyse, market_map

def bars(rows):
    base=datetime(2026,1,1,tzinfo=timezone.utc)
    return [Candle(timestamp=(base+timedelta(minutes=5*i)).isoformat(),open=o,high=h,low=l,close=c,volume=1000,closed=True)
            for i,(o,h,l,c) in enumerate(rows)]

class OrderBlockResearchTests(unittest.TestCase):
    def test_one_sided_strength_filter_and_retention(self):
        c=bars([(100,101,99.9,100.8),(100.8,102,100.7,101.8),(101.8,103,101.7,102.8)])
        s=_strength(c,4)
        self.assertEqual(s["direction"],"BULLISH")
        self.assertTrue(s["one_sided_filter_pass"])
        self.assertGreater(s["benchmark_a_normalized_excursion"],0)
        self.assertGreater(s["benchmark_b_retained_strength"],0)

    def test_choppy_strength_fails_one_sided_gate(self):
        c=bars([(100,101,99,100),(100,101,99,100),(100,101,99,100)])
        s=_strength(c,4)
        self.assertFalse(s["one_sided_filter_pass"])
        self.assertEqual(s["benchmark_a_normalized_excursion"],0)

    def test_liquidity_equal_high_cluster(self):
        c=bars([(100,101,99,100),(100,102,99,101),(101,101.99,100,101),
                (101,102.01,100,101),(101,101,100,100.5)]*6)
        levels=_liquidity(c)
        self.assertTrue(any(x["side"]=="HIGH" and x["touches"]>=2 for x in levels))

    def test_output_forces_no_trade(self):
        c=bars([(100+i*.1,101+i*.1,99+i*.1,100.5+i*.1) for i in range(30)])
        req=ScanRequest(symbol="TEST",timeframe="5m",candles=c,normal_daily_range=4,
            source_name="User fixture",source_class="USER_SUPPLIED",
            source_observed_at=datetime.now(timezone.utc).isoformat(),
            rights_status="PERSONAL_RESEARCH_ONLY")
        out=analyse(req)
        self.assertEqual(out["decision"],"NO_TRADE")
        self.assertFalse(out["orders_placed"])

    def test_market_map_breadth_and_sector_leadership(self):
        req=MarketMapRequest(as_of=datetime.now(timezone.utc).isoformat(),
            source_observed_at=datetime.now(timezone.utc).isoformat(),
            source_name="fixture",source_class="USER_SUPPLIED",
            rights_status="PERSONAL_RESEARCH_ONLY",expected_universe_count=3,
            items=[
                MarketMapItem(symbol="AAA",sector="Banks",change_from_open_pct=1.2,volume_ratio=1.5),
                MarketMapItem(symbol="BBB",sector="Banks",change_from_open_pct=.4,volume_ratio=1.1),
                MarketMapItem(symbol="CCC",sector="IT",change_from_open_pct=-.8,volume_ratio=.9)])
        out=market_map(req)
        self.assertEqual(out["breadth"]["advancing"],2)
        self.assertEqual(out["breadth"]["declining"],1)
        self.assertEqual(out["sector_leadership"][0]["sector"],"Banks")
        self.assertEqual(out["decision"],"NO_TRADE")

    def test_demand_zone_requires_displacement_and_swing_break(self):
        rows=[(100,100.2,99.8,100) for _ in range(19)]
        rows.append((100.1,100.2,99.8,99.9))
        rows.append((100.1,102.0,100.1,101.8))
        rows.extend([(101.8,101.95,101.4,101.7) for _ in range(9)])
        zones=_zones(bars(rows))
        demand=next(x for x in zones if x["direction"]=="DEMAND")
        self.assertEqual(demand["status"],"FRESH")
        self.assertTrue(demand["lookahead_free_at_formation"])

    def test_demand_zone_invalidates_on_close_through_far_edge(self):
        rows=[(100,100.2,99.8,100) for _ in range(19)]
        rows.append((100.1,100.2,99.8,99.9))
        rows.append((100.1,102.0,100.1,101.8))
        rows.extend([(101.8,101.95,101.4,101.7) for _ in range(8)])
        rows.append((101.0,101.1,99.5,99.7))
        zones=_zones(bars(rows))
        demand=next(x for x in zones if x["direction"]=="DEMAND")
        self.assertEqual(demand["status"],"INVALIDATED")

    def test_incomplete_candle_rejected(self):
        with self.assertRaises(ValueError):
            Candle(timestamp=datetime.now(timezone.utc).isoformat(),open=1,high=2,low=.5,close=1.5,volume=1,closed=False)

if __name__ == "__main__":
    unittest.main()
