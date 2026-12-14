from pathlib import Path

import scripts.marketintel_advanced_research as research


def test_intraday_collector_fails_closed_without_authorised_source():
    result = research.collect_hourly_fallback(["RELIANCE", "TCS"])
    assert result["status"] == "BLOCKED_NO_AUTHORISED_OPEN_INTRADAY_SOURCE"
    assert result["rows"] == 0
    assert result["symbols"] == {}


def test_har_rv_never_substitutes_eod_or_unverified_hourly_data(monkeypatch, tmp_path):
    monkeypatch.setattr(research, "OUT", tmp_path)
    (tmp_path / "hourly_intraday_fallback.csv").write_text(
        "symbol,timestamp,Close\\nRELIANCE,2026-01-01T10:00:00Z,100\\n"
    )
    result = research.har_rv_benchmark()
    assert result["status"] == "BLOCKED_NO_AUTHORISED_OPEN_INTRADAY_SOURCE"
    assert result["rows"] == 0
    assert result["method"] is None


def test_advanced_research_contains_no_yahoo_fallback_or_provider_reference():
    source = (Path(__file__).resolve().parents[1] / "scripts" / "marketintel_advanced_research.py").read_text().lower()
    assert "yahoo" not in source
    assert "yfinance" not in source

def test_deep_models_use_regular_session_clock_without_fabricating_exchange_bars():
    source = (Path(__file__).resolve().parents[1] / "scripts" / "marketintel_advanced_research.py").read_text()
    assert 'pd.date_range("2000-01-03",periods=cut,freq="D")' in source
    assert 'NeuralForecast(models=[instance],freq="D")' in source
    assert "SYNTHETIC_DAILY_INDEX_OF_OBSERVED_NSE_SESSIONS" in source
    assert 'pd.bdate_range("2000-01-03"' not in source
