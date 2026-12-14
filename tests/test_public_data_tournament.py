import io
import zipfile
from datetime import date

import pandas as pd
import pytest

import scripts.public_data_tournament as tournament


def _legacy_zip():
    frame = pd.DataFrame([{
        "SYMBOL": "RELIANCE", "SERIES": "EQ", "OPEN": 100, "HIGH": 110,
        "LOW": 90, "CLOSE": 105, "LAST": 104, "PREVCLOSE": 98,
        "TOTTRDQTY": 1000, "TOTTRDVAL": 100000, "TIMESTAMP": "02-JAN-2020",
        "TOTALTRADES": 250, "ISIN": "INE002A01018",
    }])
    csv_bytes = frame.to_csv(index=False).encode("utf-8")
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("cm02JAN2020bhav.csv", csv_bytes)
    return buffer.getvalue()


def test_parse_legacy_nse_bhavcopy_zip():
    rows = tournament.parse_nse(_legacy_zip(), date(2020, 1, 2), "LEGACY")
    assert len(rows) == 1
    row = rows.iloc[0]
    assert row["symbol"] == "RELIANCE"
    assert row["date"] == "2020-01-02"
    assert row["volume"] == 1000
    assert row["source"] == "LEGACY"


def test_fetch_bhav_falls_back_to_legacy_archive(monkeypatch):
    calls = []

    def fake_get_bytes(_session, url):
        calls.append(url)
        if "sec_bhavdata_full" in url or "BhavCopy_NSE_CM" in url:
            raise RuntimeError("source unavailable")
        return _legacy_zip()

    monkeypatch.setattr(tournament, "get_bytes", fake_get_bytes)
    rows = tournament.fetch_bhav(None, date(2020, 1, 2))
    assert len(rows) == 1
    assert rows.iloc[0]["source"] == "LEGACY"
    assert any("/2020/JAN/cm02JAN2020bhav.csv.zip" in url for url in calls)


def test_holdout_folds_never_start_before_2025_and_purge_horizon():
    dates=pd.date_range("2023-01-01",periods=1100,freq="B")
    folds=tournament.chronological_holdout_folds(dates,21,cutoff="2025-01-01",block_size=60)
    assert folds
    for fold in folds:
        assert fold["test_start"] >= "2025-01-01"
        assert fold["train_end_exclusive"] <= fold["test_indices"][0]-21
    assert folds[0]["test_start"] >= "2025-01-01"
    assert folds[-1]["test_end"] >= "2026-10-01"


def test_fred_empty_response_is_explicit_failure(monkeypatch,tmp_path):
    monkeypatch.setattr(tournament,"get_bytes",lambda *a,**k:b"DATE,DEXINUS\n")
    diagnostics=[]
    result=tournament.download_fred(None,"DEXINUS","2025-01-01","2025-02-01",tmp_path,diagnostics)
    assert result.empty and diagnostics[0]["status"]=="FAILED"


def test_fred_http_failure_is_explicit(monkeypatch,tmp_path):
    def fail(*a,**k): raise RuntimeError("HTTP 503")
    monkeypatch.setattr(tournament,"get_bytes",fail)
    diagnostics=[]
    result=tournament.download_fred(None,"DEXINUS","2025-01-01","2025-02-01",tmp_path,diagnostics)
    assert result.empty and diagnostics[0]["error_class"]=="RuntimeError"


def test_fred_valid_series_is_reported_as_fetched(monkeypatch,tmp_path):
    payload=b"DATE,DEXINUS\n2025-01-02,83.1\n2025-01-03,83.2\n"
    monkeypatch.setattr(tournament,"get_bytes",lambda *a,**k:payload)
    diagnostics=[]
    result=tournament.download_fred(None,"DEXINUS","2025-01-01","2025-02-01",tmp_path,diagnostics)
    assert len(result)==2
    assert diagnostics[0]["status"]=="FETCHED"
    assert diagnostics[0]["rows"]==2


def test_fred_malformed_series_is_reported_as_failure(monkeypatch,tmp_path):
    payload=b"unexpected\nnot-a-valid-series\n"
    monkeypatch.setattr(tournament,"get_bytes",lambda *a,**k:payload)
    diagnostics=[]
    result=tournament.download_fred(None,"DEXINUS","2025-01-01","2025-02-01",tmp_path,diagnostics)
    assert result.empty
    assert diagnostics[0]["status"]=="FAILED"


def test_advanced_models_fail_closed_without_official_nse_calendar():
    from scripts import marketintel_advanced_research as advanced
    result=advanced.advanced_forecasts()
    assert result["status"]=="BLOCKED_NO_VALIDATED_NSE_SESSION_CALENDAR"
    assert result["forecast_rows"]==0
    assert result["model_status"]["CHRONOS3_TINY"]=="NOT_RUN_NO_EXCHANGE_SESSION_FREQUENCY_CONTRACT"
    assert result["model_status"]["NBEATS"]=="NOT_RUN_NO_EXCHANGE_SESSION_CALENDAR"


def test_tournament_data_rights_gate_defaults_closed(monkeypatch):
    import sys
    monkeypatch.delenv("MARKETINTEL_NSE_DATA_RIGHTS_APPROVED",raising=False)
    monkeypatch.setattr(sys,"argv",["public_data_tournament.py"])
    def no_network(): raise AssertionError("No network session may be created before rights approval")
    monkeypatch.setattr(tournament,"session",no_network)
    with pytest.raises(SystemExit,match="BLOCKED_DATA_RIGHTS_REVIEW"):
        tournament.main()
