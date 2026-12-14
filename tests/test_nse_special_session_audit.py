from datetime import date
from pathlib import Path
import importlib.util

SCRIPT = Path(__file__).resolve().parents[1] / "ops" / "nse_special_session_audit.py"
spec = importlib.util.spec_from_file_location("nse_special_session_audit", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_candidate_calendar_includes_weekend_special_sessions():
    days = module.candidate_dates()
    assert date(2020, 2, 1) in days
    assert date(2023, 11, 12) in days
    assert date(2024, 3, 2) in days
    assert date(2025, 2, 1) in days
    assert date(2026, 2, 1) in days
    assert date(2026, 11, 8) in days
    assert all(day.weekday() >= 5 for day in days if day.isoformat() != "2020-07-13")


def test_dataset_revision_is_pinned():
    assert module.DATASET_REVISION == "da5774afd590492578716554982c499fccd10a58"
