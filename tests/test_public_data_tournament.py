import io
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
