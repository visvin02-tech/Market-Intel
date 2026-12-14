from datetime import date
from pathlib import Path
import importlib.util

SCRIPT = Path(__file__).resolve().parents[1] / "ops" / "tejhq_data_audit.py"
spec = importlib.util.spec_from_file_location("tejhq_data_audit", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_dataset_revision_is_pinned_and_cutoff_is_frozen():
    assert module.REVISION == "da5774afd590492578716554982c499fccd10a58"
    assert module.CUTOFF == date(2026, 11, 11)
    assert "/resolve/" + module.REVISION + "/" in module.hf_url("nse/year=2026/nse_2026.parquet")


def test_ohlc_envelope_validation():
    assert module.ohlc_is_valid(10, 12, 9, 11, 100)
    assert not module.ohlc_is_valid(10, 9, 8, 11, 100)
    assert not module.ohlc_is_valid(10, 12, 9, 11, -1)


def test_adjusted_close_factor_validation():
    assert module.adjusted_close_is_consistent(100, 0.5, 50)
    assert not module.adjusted_close_is_consistent(100, 0.5, 51)


def test_audit_policy_forbids_raw_data_publication():
    workflow = (Path(__file__).resolve().parents[1] / ".github" / "workflows" / "tejhq-data-audit.yml").read_text()
    doc = (Path(__file__).resolve().parents[1] / "docs" / "TEJHQ_DATA_SOURCE_REVIEW.md").read_text()
    assert "aggregate audit only (never raw Parquet)" in workflow
    assert "no raw data will be committed" in doc.lower()
    assert "exchange terms remain independently applicable" in doc.lower()
