#!/usr/bin/env python3
"""Verify TejHQ-only NSE EQ dates against official NSE archive files.

Only aggregate counts, source-file hashes and mismatch rates are written. Raw files
remain in memory or an ephemeral runner directory and are never uploaded.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import tempfile
from datetime import date
from pathlib import Path

CANDIDATE_DATES = (
    "2020-02-01", "2020-07-13", "2023-11-12", "2024-03-02",
    "2025-02-01", "2026-02-01", "2026-11-08",
)
DATASET_REVISION = "da5774afd590492578716554982c499fccd10a58"


def load_official_parser():
    path = Path("scripts/public_data_tournament.py")
    spec = importlib.util.spec_from_file_location("marketintel_nse_public_parser", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def candidate_dates() -> tuple[date, ...]:
    return tuple(date.fromisoformat(value) for value in CANDIDATE_DATES)


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fetch_official(parser, session, day):
    attempts = (
        ("FULL_BHAVCOPY", parser.NSE_FULL.format(d=day.strftime("%d%m%Y"))),
        ("UDIFF", parser.NSE_UDIFF.format(d=day.strftime("%Y%m%d"))),
        ("LEGACY", parser.NSE_LEGACY.format(year=day.year, month=day.strftime("%b").upper(), day=day.strftime("%d"))),
    )
    errors = []
    for source, url in attempts:
        try:
            raw = parser.get_bytes(session, url)
            frame = parser.parse_nse(raw, day, source)
            return frame, source, _sha256(raw)
        except Exception as exc:
            errors.append(type(exc).__name__)
    raise RuntimeError("All official NSE archive variants failed: " + ",".join(errors))


def run_audit(output_dir: Path) -> dict:
    import duckdb

    parser = load_official_parser()
    session = parser.session()
    records = []
    with tempfile.TemporaryDirectory(prefix="marketintel-nse-special-audit-") as temp:
        root = Path(temp)
        parquet_files = []
        for year in sorted({day.year for day in candidate_dates()}):
            relative = f"nse/year={year}/nse_{year}.parquet"
            destination = root / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            import requests
            url = f"https://huggingface.co/datasets/tejhq/indian-markets/resolve/{DATASET_REVISION}/{relative}?download=true"
            response = requests.get(url, timeout=(30, 180), headers={"User-Agent": "MarketIntel-NSE-Source-Audit/1.0", "Accept-Encoding": "identity"})
            response.raise_for_status()
            destination.write_bytes(response.content)
            parquet_files.append(destination)

        con = duckdb.connect(database=":memory:")
        try:
            paths = "[" + ",".join("'" + str(path).replace("'", "''") + "'" for path in parquet_files) + "]"
            con.execute(f"""
              CREATE VIEW tejhq AS
              SELECT CAST(date AS DATE) AS date, upper(symbol) AS symbol, upper(series) AS series,
                     CAST(open AS DOUBLE) AS open, CAST(high AS DOUBLE) AS high,
                     CAST(low AS DOUBLE) AS low, CAST(close AS DOUBLE) AS close,
                     CAST(volume AS BIGINT) AS volume
              FROM read_parquet({paths}, union_by_name=true)
              WHERE series='EQ'
            """)
            for day in candidate_dates():
                record = {"date": day.isoformat(), "weekend": day.weekday() >= 5}
                try:
                    official, source_name, source_hash = fetch_official(parser, session, day)
                    raw_rows = official[["symbol","series","open","high","low","close","volume"]].to_dict("records")
                    record["official_status"] = "HTTP_FETCH_AND_PARSE_PASS"
                    record["official_source"] = source_name
                    record["official_source_sha256"] = source_hash
                    record["official_rows"] = len(raw_rows)
                    official_map = {
                        (str(row["symbol"]).strip().upper(), str(row["series"]).strip().upper()): row
                        for row in raw_rows
                    }
                    tej_rows = con.execute("""
                      SELECT symbol, series, open, high, low, close, volume
                      FROM tejhq WHERE date = ? AND series='EQ'
                    """, [day]).fetchall()
                    tej_map = {(str(row[0]).upper(), str(row[1]).upper()): {
                        "open": row[2], "high": row[3], "low": row[4], "close": row[5], "volume": row[6]
                    } for row in tej_rows}
                    common = set(official_map) & set(tej_map)
                    official_only = set(official_map) - set(tej_map)
                    tej_only = set(tej_map) - set(official_map)
                    ohlc_mismatches = 0
                    volume_mismatches = 0
                    for key in common:
                        o = official_map[key]
                        t = tej_map[key]
                        if any(abs(float(o[field]) - float(t[field])) > 0.01 for field in ("open","high","low","close")):
                            ohlc_mismatches += 1
                        if int(float(o["volume"])) != int(t["volume"]):
                            volume_mismatches += 1
                    record.update({
                        "tejhq_rows": len(tej_map),
                        "matched_keys": len(common),
                        "official_only_keys": len(official_only),
                        "tejhq_only_keys": len(tej_only),
                        "ohlc_mismatches": ohlc_mismatches,
                        "volume_mismatches": volume_mismatches,
                        "official_coverage": len(common) / len(official_map) if official_map else 0.0,
                    })
                    if day.isoformat() == "2020-07-13":
                        key = ("GTLINFRA", "EQ")
                        record["gtlinfra_volume_match"] = key in common and int(float(official_map[key]["volume"])) == int(tej_map[key]["volume"])
                    record["status"] = "PASS" if len(common) == len(official_map) and ohlc_mismatches == 0 else "PARTIAL"
                except Exception as exc:
                    record.update({"official_status": "FETCH_OR_PARSE_FAILED", "error_class": type(exc).__name__, "status": "BLOCKED"})
                records.append(record)
        finally:
            con.close()

    weekend_pass = all(
        next((r for r in records if r["date"] == day.isoformat()), {}).get("official_rows", 0) > 0
        for day in candidate_dates() if day.weekday() >= 5
    )
    gtlinfra = next((r for r in records if r["date"] == "2020-07-13"), {})
    all_ohlc_match = all(row.get("ohlc_mismatches", 0) == 0 for row in records if row.get("official_status") == "HTTP_FETCH_AND_PARSE_PASS")
    all_volume_match = all(row.get("volume_mismatches", 0) == 0 for row in records if row.get("official_status") == "HTTP_FETCH_AND_PARSE_PASS")
    report = {
        "dataset_revision": DATASET_REVISION,
        "candidate_dates": list(CANDIDATE_DATES),
        "records": records,
        "weekend_sessions_verified_from_official_archive": weekend_pass,
        "gtlinfra_2020_07_13_volume_match": gtlinfra.get("gtlinfra_volume_match"),
        "all_ohlc_match": all_ohlc_match,
        "all_volume_match": all_volume_match,
        "volume_data_status": "PASS" if all_volume_match else "PARTIAL",
        "status": "PASS" if weekend_pass and all_ohlc_match and all_volume_match else "PARTIAL",
        "raw_data_policy": "No raw source file or row-level record is written to the artifact; only aggregate counts and mismatch flags are retained.",
        "source_rights": "Official NSE public archive used for internal verification only; no raw data redistribution.",
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "special_session_audit.json").write_text(json.dumps(report, indent=2, sort_keys=True), encoding="utf-8")
    with (output_dir / "summary.csv").open("w", encoding="utf-8") as stream:
        stream.write("date,weekend,official_status,official_source,official_rows,tejhq_rows,matched_keys,official_only_keys,tejhq_only_keys,ohlc_mismatches,volume_mismatches,status\n")
        for row in records:
            stream.write(",".join(str(row.get(key, "")) for key in (
                "date","weekend","official_status","official_source","official_rows","tejhq_rows",
                "matched_keys","official_only_keys","tejhq_only_keys","ohlc_mismatches","volume_mismatches","status"
            )) + "\n")
    if not weekend_pass or gtlinfra.get("official_status") != "HTTP_FETCH_AND_PARSE_PASS" or not all_ohlc_match:
        raise RuntimeError("Official NSE source retrieval or OHLC reconciliation incomplete; inspect aggregate report")
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=Path("reports/nse-special-session-audit"))
    args = parser.parse_args()
    result = run_audit(args.output_dir)
    print(json.dumps({"status": result["status"], "weekend_sessions_verified": result["weekend_sessions_verified_from_official_archive"], "gtlinfra_volume_match": result["gtlinfra_2020_07_13_volume_match"}, "dates": len(result["records"])}, sort_keys=True))


if __name__ == "__main__":
    main()
