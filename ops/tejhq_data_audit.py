#!/usr/bin/env python3
"""Audit TejHQ's pinned NSE/BSE Parquet snapshot for MarketIntel research use.

Raw Parquet is downloaded only to a temporary runner directory and is never uploaded,
committed, or copied to production. Only hashes and aggregate quality metrics are emitted.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import tempfile
import time
from datetime import date
from pathlib import Path
from urllib.parse import quote

DATASET = "tejhq/indian-markets"
REVISION = "da5774afd590492578716554982c499fccd10a58"
CUTOFF = date(2026, 11, 11)
DATA_TERMS = "https://github.com/tejhq/tej-bazaar#license"
DATASET_URL = "https://huggingface.co/datasets/tejhq/indian-markets"


def hf_url(path: str, revision: str = REVISION) -> str:
    return f"https://huggingface.co/datasets/{DATASET}/resolve/{revision}/{quote(path, safe='/=')}?download=true"


def sha256_file(path: Path) -> tuple[str, int]:
    digest = hashlib.sha256()
    size = 0
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
            size += len(chunk)
    return digest.hexdigest(), size


def ohlc_is_valid(open_price: float, high: float, low: float, close: float, volume: int) -> bool:
    values = (open_price, high, low, close)
    if any(value is None or value <= 0 for value in values) or volume is None or volume < 0:
        return False
    return high >= max(open_price, close, low) and low <= min(open_price, close, high)


def adjusted_close_is_consistent(close: float, factor: float, adjusted: float, tolerance: float = 0.02) -> bool:
    if close is None or factor is None or adjusted is None or factor <= 0:
        return False
    return abs(adjusted - close * factor) <= tolerance


def download_file(url: str, destination: Path, required: bool) -> dict:
    import requests

    destination.parent.mkdir(parents=True, exist_ok=True)
    last_error = None
    for attempt in range(1, 4):
        try:
            with requests.get(
                url,
                stream=True,
                timeout=(30, 180),
                headers={"User-Agent": "MarketIntel-TejHQ-Research-Audit/1.0", "Accept-Encoding": "identity"},
            ) as response:
                if response.status_code == 404:
                    if required:
                        raise RuntimeError(f"Required pinned dataset file missing: {destination.name}")
                    return {"status": "MISSING_OPTIONAL", "path": str(destination)}
                response.raise_for_status()
                digest = hashlib.sha256()
                size = 0
                with destination.open("wb") as output:
                    for chunk in response.iter_content(chunk_size=1024 * 1024):
                        if chunk:
                            output.write(chunk)
                            digest.update(chunk)
                            size += len(chunk)
                if size == 0:
                    raise RuntimeError(f"Empty dataset file: {destination.name}")
                return {
                    "status": "DOWNLOADED",
                    "path": str(destination),
                    "bytes": size,
                    "sha256": digest.hexdigest(),
                    "etag": response.headers.get("ETag"),
                    "last_modified": response.headers.get("Last-Modified"),
                }
        except Exception as exc:
            last_error = exc
            if attempt < 3:
                time.sleep(attempt * 3)
    raise RuntimeError(f"Download failed after bounded retries for {destination.name}: {type(last_error).__name__}") from last_error


def _parquet_view(con, view_name: str, files: list[Path]) -> bool:
    if not files:
        return False
    paths = "[" + ",".join("'" + str(path).replace("'", "''") + "'" for path in files) + "]"
    con.execute(f"CREATE VIEW {view_name} AS SELECT * FROM read_parquet({paths}, union_by_name=true)")
    return True


def _one(con, sql: str) -> dict:
    cursor = con.execute(sql)
    columns = [item[0] for item in cursor.description]
    row = cursor.fetchone()
    return dict(zip(columns, row)) if row else {}


def audit_exchange(con, exchange: str, root: Path, cutoff: date) -> dict:
    raw_files = sorted((root / exchange).glob("year=*/" + exchange + "_*.parquet"))
    adjusted_files = sorted((root / "prices_adjusted").glob(exchange + "_*.parquet"))
    action_files = sorted((root / "actions").glob(exchange + "_*.parquet"))
    if not _parquet_view(con, exchange + "_raw", raw_files):
        return {"status": "BLOCKED_NO_RAW_FILES", "raw_files": 0}

    raw = _one(con, f"""
      SELECT COUNT(*) AS rows,
             COUNT(DISTINCT symbol) AS symbols,
             COUNT(DISTINCT date) AS dates,
             CAST(MIN(date) AS VARCHAR) AS min_date,
             CAST(MAX(date) AS VARCHAR) AS max_date,
             CAST(MAX(date) FILTER (WHERE date <= DATE '{cutoff}') AS VARCHAR) AS max_date_at_cutoff,
             COUNT(*) FILTER (WHERE date = DATE '{cutoff}') AS rows_on_cutoff,
             COUNT(DISTINCT symbol) FILTER (WHERE date = DATE '{cutoff}') AS symbols_on_cutoff,
             COUNT(*) FILTER (WHERE date > DATE '{cutoff}') AS post_cutoff_rows,
             COUNT(*) FILTER (WHERE date >= DATE '2012-01-01' AND isin IS NULL) AS missing_isin_after_2012,
             COUNT(*) FILTER (
               WHERE open <= 0 OR high < greatest(open, close, low)
                  OR low > least(open, close, high) OR close <= 0 OR volume < 0
             ) AS ohlc_violations
      FROM {exchange}_raw
    """)
    duplicate_keys = _one(con, f"""
      SELECT COUNT(*) AS duplicate_groups FROM (
        SELECT date, symbol, series, COUNT(*) AS n
        FROM {exchange}_raw GROUP BY date, symbol, series HAVING COUNT(*) > 1
      )
    """)["duplicate_groups"]

    adjusted = {"status": "MISSING", "files": len(adjusted_files)}
    if _parquet_view(con, exchange + "_adjusted", adjusted_files):
        adjusted = _one(con, f"""
          SELECT COUNT(*) AS rows,
                 CAST(MIN(date) AS VARCHAR) AS min_date,
                 CAST(MAX(date) AS VARCHAR) AS max_date,
                 COUNT(*) FILTER (WHERE adj_factor_cumulative IS NULL OR adj_factor_cumulative <= 0) AS invalid_factors,
                 COUNT(*) FILTER (
                   WHERE adj_close IS NULL OR abs(adj_close - close * adj_factor_cumulative) > 0.02
                 ) AS adjusted_close_mismatches
          FROM {exchange}_adjusted
        """)
        adjusted["status"] = "AVAILABLE"

    actions = {"status": "MISSING", "files": len(action_files)}
    if _parquet_view(con, exchange + "_actions", action_files):
        actions = _one(con, f"""
          SELECT COUNT(*) AS rows,
                 CAST(MIN(ex_date) AS VARCHAR) AS min_ex_date,
                 CAST(MAX(ex_date) AS VARCHAR) AS max_ex_date,
                 COUNT(*) FILTER (WHERE ex_date > DATE '{cutoff}') AS post_cutoff_actions,
                 COUNT(*) FILTER (WHERE type IN ('demerger','rights','buyback','merger')) AS non_price_scaled_actions
          FROM {exchange}_actions
        """)
        actions["status"] = "AVAILABLE"

    symbol_path = root / "symbol_history" / f"{exchange}.parquet"
    symbol_history = {"status": "MISSING"}
    if symbol_path.exists():
        _parquet_view(con, exchange + "_symbols", [symbol_path])
        symbol_history = _one(con, f"""
          WITH intervals AS (
            SELECT *, lag(valid_to) OVER (PARTITION BY isin, symbol ORDER BY valid_from) AS previous_valid_to
            FROM {exchange}_symbols WHERE valid_from <= DATE '{cutoff}'
          )
          SELECT COUNT(*) AS rows,
                 COUNT(*) FILTER (WHERE isin IS NULL) AS missing_isin,
                 COUNT(*) FILTER (WHERE previous_valid_to >= valid_from) AS overlapping_intervals
          FROM intervals
        """)
        symbol_history["status"] = "AVAILABLE"

    universe_path = root / "universe" / f"{exchange}_liquid.parquet"
    universe = {"status": "MISSING"}
    if universe_path.exists():
        _parquet_view(con, exchange + "_universe", [universe_path])
        universe = _one(con, f"""
          SELECT COUNT(*) FILTER (WHERE rebalance_date <= DATE '{cutoff}') AS rows,
                 COUNT(DISTINCT rebalance_date) FILTER (WHERE rebalance_date <= DATE '{cutoff}') AS rebalance_dates,
                 COUNT(DISTINCT symbol) FILTER (WHERE rebalance_date <= DATE '{cutoff}') AS symbols,
                 MAX(rank) FILTER (WHERE rebalance_date <= DATE '{cutoff}') AS max_rank
          FROM {exchange}_universe
        """)
        universe["status"] = "AVAILABLE"
        universe["over_500_rebalance_groups"] = _one(con, f"""
          SELECT COUNT(*) AS n FROM (
            SELECT rebalance_date FROM {exchange}_universe
            WHERE rebalance_date <= DATE '{cutoff}'
            GROUP BY rebalance_date HAVING COUNT(*) > 500
          )
        """)["n"]
        universe["duplicate_memberships"] = _one(con, f"""
          SELECT COUNT(*) AS n FROM (
            SELECT rebalance_date, symbol, COUNT(*) AS n
            FROM {exchange}_universe WHERE rebalance_date <= DATE '{cutoff}'
            GROUP BY rebalance_date, symbol HAVING COUNT(*) > 1
          )
        """)["n"]

    return {
        "status": "AUDITED",
        "raw_files": len(raw_files),
        "raw": raw,
        "duplicate_key_groups": duplicate_keys,
        "adjusted_files": len(adjusted_files),
        "adjusted": adjusted,
        "action_files": len(action_files),
        "actions": actions,
        "symbol_history": symbol_history,
        "point_in_time_liquidity_universe": universe,
    }


def research_data_quality_passes(reports: dict, cutoff: date = CUTOFF) -> bool:
    for exchange in ("nse", "bse"):
        report = reports.get(exchange) or {}
        raw = report.get("raw") or {}
        adjusted = report.get("adjusted") or {}
        actions = report.get("actions") or {}
        symbols = report.get("symbol_history") or {}
        universe = report.get("point_in_time_liquidity_universe") or {}
        if raw.get("max_date_at_cutoff") != str(cutoff):
            return False
        if raw.get("ohlc_violations") != 0 or report.get("duplicate_key_groups") != 0:
            return False
        if adjusted.get("status") != "AVAILABLE" or adjusted.get("invalid_factors") != 0 or adjusted.get("adjusted_close_mismatches") != 0:
            return False
        if actions.get("status") != "AVAILABLE":
            return False
        if symbols.get("status") != "AVAILABLE" or symbols.get("overlapping_intervals") != 0:
            return False
        if universe.get("status") != "AVAILABLE" or universe.get("over_500_rebalance_groups") != 0 or universe.get("duplicate_memberships") != 0:
            return False
    return True


def run_audit(output_dir: Path, cutoff: date = CUTOFF, revision: str = REVISION) -> dict:
    import duckdb

    output_dir.mkdir(parents=True, exist_ok=True)
    downloaded: list[dict] = []
    exchange_files: dict[str, list[Path]] = {"nse": [], "bse": []}
    with tempfile.TemporaryDirectory(prefix="marketintel-tejhq-") as temporary:
        root = Path(temporary)
        for exchange, first_year in (("nse", 2010), ("bse", 2024)):
            for year in range(first_year, 2027):
                for relative, required in (
                    (f"{exchange}/year={year}/{exchange}_{year}.parquet", True),
                    (f"prices_adjusted/{exchange}_{year}.parquet", True),
                    (f"actions/{exchange}_{year}.parquet", True),
                    (f"delivery/{exchange}/year={year}/{exchange}_{year}.parquet", False),
                    (f"metrics/{exchange}_{year}.parquet", False),
                ):
                    destination = root / relative
                    record = download_file(hf_url(relative, revision), destination, required)
                    record["dataset_path"] = relative
                    downloaded.append(record)
                    if relative.startswith(exchange + "/") and record["status"] == "DOWNLOADED":
                        exchange_files[exchange].append(destination)
                    if record["status"] == "DOWNLOADED":
                        if relative.startswith("prices_adjusted/"):
                            pass
        for relative in ("symbol_history/nse.parquet", "symbol_history/bse.parquet", "universe/nse_liquid.parquet", "universe/bse_liquid.parquet"):
            destination = root / relative
            record = download_file(hf_url(relative, revision), destination, True)
            record["dataset_path"] = relative
            downloaded.append(record)
            if record["status"] == "DOWNLOADED":
                exchange = relative.split("/")[1].split(".")[0] if relative.startswith("symbol_history") else relative.split("/")[1].split("_")[0]
                exchange_files.setdefault(exchange, []).append(destination)

        con = duckdb.connect(database=":memory:")
        try:
            reports = {
                exchange: audit_exchange(con, exchange, root, cutoff)
                for exchange in ("nse", "bse")
            }
        finally:
            con.close()

    required_missing = [item["dataset_path"] for item in downloaded if item["status"] == "MISSING_OPTIONAL" and item["dataset_path"].startswith(("nse/year=", "bse/year=", "prices_adjusted/"))]
    cutoff_covered = all(
        reports.get(exchange, {}).get("raw", {}).get("max_date_at_cutoff") == str(cutoff)
        for exchange in ("nse", "bse")
    )
    nse = reports["nse"]
    quality_pass = cutoff_covered and research_data_quality_passes(reports, cutoff)
    quality = {
        "status": "PASS" if quality_pass else "FAIL",
        "production_acceptance": "BLOCKED_RESEARCH_SOURCE_ONLY",
        "model_promotion": "BLOCKED_PENDING_PIT_ACTIONS_FUNDAMENTALS_MACRO_AND_NET_OF_COST_HOLDOUT",
        "cutoff": str(cutoff),
        "cutoff_covered": cutoff_covered,
        "exchange_reports": reports,
        "missing_required_files": required_missing,
        "rights": {
            "data_license": "exchange-public-data (custom, not OSI)",
            "code_license": "MIT (pipeline only; does not license the data)",
            "permitted_scope": "personal and research use; no raw-data redistribution",
            "exchange_rights": "TejHQ states it holds no NSE/BSE exchange licence; exchange terms remain independently applicable",
            "operational_status": "RESEARCH_ONLY; not accepted for production ingestion or redistribution",
        },
        "limitations": [
            "The pinned adjusted-price tree is back-adjusted using actions beyond each observation date; do not use it directly as point-in-time features.",
            "Recompute per-origin adjustment factors using only actions whose ex_date is no later than the evaluation origin; use target-window actions only for realized target returns.",
            "The source does not provide action publication timestamps; ex_date is only an availability proxy, not full publication-time PIT evidence.",
            "Demerger, rights, buyback and merger actions use factor 1.0 in the source convention and require separate treatment.",
            "No fundamentals, macro vintages, F&O/OI or intraday data are included in this public Parquet release.",
            "Pre-2012 NSE rows may not contain ISIN or trade counts; BSE coverage begins 2024-07-08.",
        ],
        "raw_data_policy": "Raw Parquet files were kept in an ephemeral runner directory and were not uploaded or committed.",
    }
    manifest = {
        "dataset": DATASET,
        "dataset_url": DATASET_URL,
        "revision": revision,
        "data_terms_url": DATA_TERMS,
        "retrieved_at_utc": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat(),
        "cutoff": str(cutoff),
        "files": downloaded,
    }
    (output_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True), encoding="utf-8")
    (output_dir / "quality_report.json").write_text(json.dumps(quality, indent=2, sort_keys=True), encoding="utf-8")
    with (output_dir / "summary.csv").open("w", encoding="utf-8") as stream:
        stream.write("exchange,rows,symbols,dates,min_date,max_date,max_date_at_cutoff,rows_on_cutoff,ohlc_violations,duplicate_key_groups\n")
        for exchange, report in reports.items():
            raw = report.get("raw", {})
            stream.write(",".join(str(value if value is not None else "") for value in (
                exchange, raw.get("rows", 0), raw.get("symbols", 0), raw.get("dates", 0),
                raw.get("min_date", ""), raw.get("max_date", ""), raw.get("max_date_at_cutoff", ""),
                raw.get("rows_on_cutoff", 0), raw.get("ohlc_violations", 0), report.get("duplicate_key_groups", 0)
            )) + "\n")
    if quality["status"] != "PASS":
        raise RuntimeError("TejHQ data-quality acceptance failed; inspect quality_report.json before any model use")
    return quality


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=Path("reports/tejhq-audit"))
    parser.add_argument("--cutoff", type=date.fromisoformat, default=CUTOFF)
    parser.add_argument("--revision", default=REVISION)
    args = parser.parse_args()
    report = run_audit(args.output_dir, args.cutoff, args.revision)
    print(json.dumps({"status": report["status"], "cutoff": report["cutoff"], "output_dir": str(args.output_dir)}, sort_keys=True))


if __name__ == "__main__":
    main()
