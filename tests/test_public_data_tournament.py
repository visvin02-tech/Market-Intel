import io
from pathlib import Path
import zipfile
from datetime import date

import pandas as pd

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

def test_holdout_origins_never_precede_2025_and_cover_forward_blocks():
    work = pd.DataFrame({"date": pd.bdate_range("2023-01-02", "2026-11-11").strftime("%Y-%m-%d")})
    starts = tournament.build_holdout_test_starts(work, horizon=5)
    assert starts
    assert all(pd.Timestamp(work.iloc[i]["date"]) >= pd.Timestamp("2025-01-01") for i in starts)
    assert starts[0] == next(i for i, d in enumerate(work.date) if d >= "2025-01-01")
    assert starts[-1] < len(work) - 5


def test_fred_download_exposes_success_and_failure(monkeypatch, tmp_path):
    monkeypatch.setattr(tournament, "get_bytes", lambda *_: b"observation_date,DEXINUS\n2025-01-01,83.1\n2025-01-02,83.2\n")
    frame, status = tournament.download_fred(None, "DEXINUS", "2025-01-01", "2025-01-03", tmp_path)
    assert status["status"] == "FETCHED"
    assert len(frame) == 2
    monkeypatch.setattr(tournament, "get_bytes", lambda *_: (_ for _ in ()).throw(RuntimeError("upstream unavailable")))
    frame, status = tournament.download_fred(None, "DEXINUS", "2025-01-01", "2025-01-03", tmp_path)
    assert status["status"] == "FAILED"
    assert status["error_class"] == "RuntimeError"
    assert frame.empty


def test_baseline_models_are_not_labelled_as_probability_models():
    source = (Path(__file__).resolve().parents[1] / "scripts" / "public_data_tournament.py").read_text()
    assert "TRAINING_PREVALENCE_BASELINE" not in source
    assert '"probability_method": probability_method' in source
    assert '"brier":brier' in source

def test_public_market_collection_requires_explicit_source_rights_approval():
    workflow = (Path(__file__).resolve().parents[1] / ".github" / "workflows" / "public-data-tournament.yml").read_text()
    assert "source_rights_approved:" in workflow
    assert "default: false" in workflow
    assert "vars.NSE_DATA_AUTOMATION_AUTHORIZED == 'true'" in workflow
    assert "NSE_DATA_AUTHORIZATION_REFERENCE != ''" in workflow
    assert "if: github.event_name == 'workflow_dispatch'" in workflow
