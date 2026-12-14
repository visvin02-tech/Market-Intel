#!/usr/bin/env python3
"""Cross-check pinned TejHQ NSE Parquet against an immutable official-NSE research artifact.

Raw files remain in the ephemeral runner. The output contains only aggregate counts,
field mismatch rates and checksums; no source rows or prices are published.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import tempfile
import time
from pathlib import Path
from urllib.parse import quote

REVISION = "da5774afd590492578716554982c499fccd10a58"
CUTOFF = "2026-11-11"
DATASET = "tejhq/indian-markets"
OFFICIAL_ARTIFACT_ID = 16679207520
OFFICIAL_ARTIFACT_SHA256 = "849c675790fb356cd529af7afe5296e8a9d2f84bd6296f09ef615a9ba43cc649"


def hf_url(path: str) -> str:
    return f"https://huggingface.co/datasets/{DATASET}/resolve/{REVISION}/{quote(path, safe='/=')}?download=true"


def match_rate(mismatches: int, matched_rows: int) -> float:
    return 1.0 if matched_rows == 0 and mismatches == 0 else (matched_rows - mismatches) / matched_rows if matched_rows else 0.0


def download_parquet(path: str, destination: Path) -> dict:
    import requests

    destination.parent.mkdir(parents=True, exist_ok=True)
    last_error = None
    for attempt in range(1, 4):
        try:
            with requests.get(hf_url(path), stream=True, timeout=(30, 180), headers={"User-Agent": "MarketIntel-Research-Crosscheck/1.0", "Accept-Encoding": "identity"}) as response:
                response.raise_for_status()
                digest = hashlib.sha256()
                size = 0
                with destination.open("wb") as output:
                    for chunk in response.iter_content(1024 * 1024):
                        if chunk:
                            output.write(chunk)
                            digest.update(chunk)
                            size += len(chunk)
                if not size:
                    raise RuntimeError("Empty Parquet download")
                return {"path": path, "bytes": size, "sha256": digest.hexdigest()}
        except Exception as exc:
            last_error = exc
            if attempt < 3:
                time.sleep(attempt * 3)
    raise RuntimeError(f"Failed to download pinned TejHQ file {path}: {type(last_error).__name__}") from last_error


def run_crosscheck(official_csv: Path, output_dir: Path, official_failures: Path | None = None) -> dict:
    import duckdb

    if not official_csv.is_file():
        raise FileNotFoundError("Official NSE artifact is missing nse_equity_bhavcopy.csv")
    downloaded = []
    with tempfile.TemporaryDirectory(prefix="marketintel-tejhq-crosscheck-") as temp:
        root = Path(temp)
        parquet_files = []
        for year in range(2020, 2027):
            relative = f"nse/year={year}/nse_{year}.parquet"
            destination = root / relative
            downloaded.append(download_parquet(relative, destination))
            parquet_files.append(destination)

        con = duckdb.connect(database=":memory:")
        try:
            paths_sql = "[" + ",".join("'" + str(path).replace("'", "''") + "'" for path in parquet_files) + "]"
            con.execute(f"""
              CREATE VIEW tejhq AS
              SELECT CAST(date AS DATE) AS date, upper(symbol) AS symbol, upper(series) AS series,
                     CAST(open AS DOUBLE) AS open, CAST(high AS DOUBLE) AS high,
                     CAST(low AS DOUBLE) AS low, CAST(close AS DOUBLE) AS close,
                     CAST(volume AS BIGINT) AS volume
              FROM read_parquet({paths_sql}, union_by_name=true)
              WHERE date <= DATE '{CUTOFF}'
            """)
            con.execute(f"""
              CREATE VIEW official AS
              SELECT CAST(date AS DATE) AS date, upper(symbol) AS symbol, upper(series) AS series,
                     CAST(open AS DOUBLE) AS open, CAST(high AS DOUBLE) AS high,
                     CAST(low AS DOUBLE) AS low, CAST(close AS DOUBLE) AS close,
                     CAST(volume AS BIGINT) AS volume, source, source_date
              FROM read_csv_auto('{str(official_csv).replace("'", "''")}', header=true)
              WHERE date <= DATE '{CUTOFF}'
            """)
            counts = con.execute("""
              SELECT
                (SELECT COUNT(*) FROM official) AS official_rows,
                (SELECT COUNT(*) FROM tejhq) AS tejhq_rows,
                COUNT(*) FILTER (WHERE o.symbol IS NOT NULL AND t.symbol IS NOT NULL) AS matched_rows,
                COUNT(*) FILTER (WHERE o.symbol IS NOT NULL AND t.symbol IS NULL) AS official_only_rows,
                COUNT(*) FILTER (WHERE o.symbol IS NULL AND t.symbol IS NOT NULL) AS tejhq_only_rows,
                COUNT(*) FILTER (WHERE o.symbol IS NOT NULL AND t.symbol IS NOT NULL AND abs(o.open-t.open)>0.01) AS open_mismatches,
                COUNT(*) FILTER (WHERE o.symbol IS NOT NULL AND t.symbol IS NOT NULL AND abs(o.high-t.high)>0.01) AS high_mismatches,
                COUNT(*) FILTER (WHERE o.symbol IS NOT NULL AND t.symbol IS NOT NULL AND abs(o.low-t.low)>0.01) AS low_mismatches,
                COUNT(*) FILTER (WHERE o.symbol IS NOT NULL AND t.symbol IS NOT NULL AND abs(o.close-t.close)>0.01) AS close_mismatches,
                COUNT(*) FILTER (WHERE o.symbol IS NOT NULL AND t.symbol IS NOT NULL AND o.volume<>t.volume) AS volume_mismatches
              FROM official o FULL OUTER JOIN tejhq t USING(date,symbol,series)
            """).fetchone()
            names = ["official_rows","tejhq_rows","matched_rows","official_only_rows","tejhq_only_rows","open_mismatches","high_mismatches","low_mismatches","close_mismatches","volume_mismatches"]
            result = dict(zip(names, counts))
            official_series = con.execute("SELECT series, COUNT(*) FROM official GROUP BY series ORDER BY series").fetchall()
            tejhq_series = con.execute("SELECT series, COUNT(*) FROM tejhq GROUP BY series ORDER BY series").fetchall()
            result["official_series_distribution"] = {str(k): int(v) for k, v in official_series}
            result["tejhq_series_distribution"] = {str(k): int(v) for k, v in tejhq_series}
            result["official_eq_rows"] = int(con.execute("SELECT COUNT(*) FROM official WHERE series='EQ'").fetchone()[0])
            result["tejhq_eq_rows"] = int(con.execute("SELECT COUNT(*) FROM tejhq WHERE series='EQ'").fetchone()[0])
            result["tejhq_non_eq_rows"] = int(con.execute("SELECT COUNT(*) FROM tejhq WHERE series<>'EQ'").fetchone()[0])
            extra_eq_dates = con.execute("""
              SELECT CAST(t.date AS VARCHAR) AS date, COUNT(*) AS rows
              FROM tejhq t LEFT JOIN official o USING(date,symbol,series)
              WHERE t.series='EQ' AND o.symbol IS NULL
              GROUP BY t.date ORDER BY t.date
            """).fetchall()
            result["tejhq_eq_only_dates"] = [{"date": str(day), "rows": int(rows)} for day, rows in extra_eq_dates]
            mismatch_row = con.execute("""
              SELECT CAST(o.date AS VARCHAR), o.symbol, o.series, o.source,
                     CAST(o.source_date AS VARCHAR),
                     abs(o.volume - t.volume),
                     abs(o.volume - t.volume) / greatest(abs(o.volume), 1) * 100
              FROM official o JOIN tejhq t USING(date,symbol,series)
              WHERE o.volume <> t.volume
              ORDER BY o.date, o.symbol, o.series LIMIT 1
            """).fetchone()
            if mismatch_row:
                mismatch_key = "|".join(str(value) for value in mismatch_row[:3])
                result["volume_mismatch_key_sha256"] = hashlib.sha256(mismatch_key.encode()).hexdigest()
                result["volume_mismatch_official_source"] = mismatch_row[3]
                result["volume_mismatch_source_date"] = mismatch_row[4]
                result["volume_mismatch_relative_pct"] = float(mismatch_row[6])
            volume_delta = con.execute("""
              SELECT MAX(abs(o.volume - t.volume)) AS max_abs_delta,
                     MAX(abs(o.volume - t.volume) / greatest(abs(o.volume), 1)) AS max_relative_delta
              FROM official o JOIN tejhq t USING(date,symbol,series)
              WHERE o.volume <> t.volume
            """).fetchone()
            result["volume_mismatch_max_abs_delta"] = int(volume_delta[0] or 0)
            result["volume_mismatch_max_relative_pct"] = float((volume_delta[1] or 0) * 100)
            result["field_match_rates"] = {
                field: match_rate(result[field + "_mismatches"], result["matched_rows"])
                for field in ("open","high","low","close","volume")
            }
            result["official_date_range"] = con.execute("SELECT CAST(MIN(date) AS VARCHAR), CAST(MAX(date) AS VARCHAR) FROM official").fetchone()
            result["tejhq_date_range"] = con.execute("SELECT CAST(MIN(date) AS VARCHAR), CAST(MAX(date) AS VARCHAR) FROM tejhq").fetchone()
        finally:
            con.close()

    row_coverage = result["matched_rows"] / result["official_rows"] if result["official_rows"] else 0.0
    tejhq_eq_coverage = result["matched_rows"] / result["tejhq_eq_rows"] if result["tejhq_eq_rows"] else 0.0
    max_field_mismatch = max(
        (result[field + "_mismatches"] / result["matched_rows"] if result["matched_rows"] else 1.0)
        for field in ("open","high","low","close","volume")
    )
    result["official_row_coverage"] = row_coverage
    result["tejhq_eq_coverage"] = tejhq_eq_coverage
    result["max_field_mismatch_rate"] = max_field_mismatch
    failure_dates = []
    if official_failures and official_failures.is_file():
        failures = json.loads(official_failures.read_text(encoding="utf-8"))
        failure_dates = sorted({item["date"] for item in failures if item.get("source") == "NSE_BHAVCOPY"})
    extra_by_date = {item["date"]: item["rows"] for item in result.get("tejhq_eq_only_dates", [])}
    result["official_nse_bhavcopy_failed_dates"] = failure_dates
    result["tejhq_eq_only_rows_on_official_failed_dates"] = sum(extra_by_date.get(day, 0) for day in failure_dates)
    result["tejhq_eq_only_rows_on_other_dates"] = sum(count for day, count in extra_by_date.items() if day not in failure_dates)
    price_mismatch_rate = max(
        (result[field + "_mismatches"] / result["matched_rows"] if result["matched_rows"] else 1.0)
        for field in ("open","high","low","close")
    )
    result["price_data_status"] = "PASS" if row_coverage >= 0.995 and price_mismatch_rate == 0 else "FAIL"
    result["volume_data_status"] = "PASS" if result["volume_mismatches"] == 0 else "PARTIAL"
    result["official_artifact_id"] = OFFICIAL_ARTIFACT_ID
    result["official_artifact_sha256"] = OFFICIAL_ARTIFACT_SHA256
    result["tejhq_revision"] = REVISION
    result["cutoff"] = CUTOFF
    result["downloaded_files"] = downloaded
    result["status"] = "PASS" if result["price_data_status"] == "PASS" and result["volume_data_status"] == "PASS" else "PARTIAL"
    result["production_acceptance"] = "BLOCKED_RESEARCH_DATA_ONLY"
    result["raw_data_policy"] = "Official CSV and TejHQ Parquet remained in the ephemeral runner; only aggregate results are uploaded."

    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "crosscheck.json").write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    (output_dir / "summary.csv").write_text(
        "official_rows,tejhq_rows,matched_rows,official_only_rows,tejhq_only_rows,official_row_coverage,max_field_mismatch_rate,status\n"
        + ",".join(str(result[key]) for key in ("official_rows","tejhq_rows","matched_rows","official_only_rows","tejhq_only_rows","official_row_coverage","tejhq_eq_coverage","price_data_status","volume_data_status","status")) + "\n",
        encoding="utf-8",
    )
    if result["price_data_status"] != "PASS":
        raise RuntimeError("Official-NSE/TejHQ price reconciliation failed; inspect aggregate crosscheck before use")
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--official-csv", type=Path, required=True)
    parser.add_argument("--official-failures", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("reports/tejhq-crosscheck"))
    args = parser.parse_args()
    result = run_crosscheck(args.official_csv, args.output_dir, args.official_failures)
    print(json.dumps({key: result[key] for key in ("status","price_data_status","volume_data_status","official_rows","tejhq_rows","matched_rows","official_row_coverage","tejhq_eq_coverage","tejhq_non_eq_rows","tejhq_eq_only_rows_on_official_failed_dates","tejhq_eq_only_rows_on_other_dates","volume_mismatch_max_abs_delta","volume_mismatch_relative_pct","max_field_mismatch_rate")}, sort_keys=True))


if __name__ == "__main__":
    main()
