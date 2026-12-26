from datetime import date, timedelta
from exchange_intelligence import BacktestRequest, _run_symbol, _parse_date, _host_ok

def test_exchange_hosts_are_strict():
    assert _host_ok("https://nsearchives.nseindia.com/products/a.csv", "NSE")
    assert _host_ok("https://www.bseindia.com/data/a.csv", "BSE")
    assert not _host_ok("https://example.com/a.csv", "NSE")
    assert not _host_ok("http://www.bseindia.com/a.csv", "BSE")

def test_parse_date_formats():
    assert _parse_date("2026-12-11") == "2026-12-11"
    assert _parse_date("11-Dec-2026") == "2026-12-11"

def test_backtest_uses_next_session_and_reports_costs():
    req = BacktestRequest(symbols=["TEST"], start_date="2025-01-01", end_date="2026-12-31",
                          lookback_days=5, entry_return_pct=0, holding_days=3,
                          test_fraction=.3, cost_bps=10, slippage_bps=5)
    rows=[]
    d=date(2025,1,1)
    for i in range(150):
        p=100+i
        rows.append({"trade_date":(d+timedelta(days=i)).isoformat(),"open":p,"high":p+1,
                     "low":p-1,"close":p+0.5,"volume":1000})
    out=_run_symbol(rows,req,(10+5)*2/100)
    assert out["status"] == "BACKTESTED"
    assert out["out_of_sample_bars"] > 0
    assert out["trades"] > 0
    assert out["costs_pct_per_round_trip"] == .3

def test_backtest_rejects_insufficient_history():
    req = BacktestRequest(symbols=["TEST"], start_date="2025-01-01", end_date="2025-03-01")
    out=_run_symbol([{"trade_date":"2025-01-01","open":1,"high":1,"low":1,"close":1,"volume":1}]*10,req,.3)
    assert out["status"] == "INSUFFICIENT_HISTORY"

from exchange_intelligence import _clean_symbol


def test_clean_symbol_preserves_exchange_ampersand_identifiers():
    assert _clean_symbol("M&M") == "M&M"
    assert _clean_symbol("abc&xyz") == "ABC&XYZ"
    assert _clean_symbol("ABC-1.2_3") == "ABC-1.2_3"
    assert _clean_symbol("M&M/TEST") == "M&MTEST"
