from pathlib import Path
import importlib.util

SCRIPT = Path(__file__).resolve().parents[1] / "ops" / "tejhq_official_crosscheck.py"
spec = importlib.util.spec_from_file_location("tejhq_official_crosscheck", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_crosscheck_revision_and_official_artifact_are_pinned():
    assert module.REVISION == "da5774afd590492578716554982c499fccd10a58"
    assert module.OFFICIAL_ARTIFACT_ID == 16679207520
    assert module.CUTOFF == "2026-11-11"
    assert module.OFFICIAL_ARTIFACT_SHA256 == "849c675790fb356cd529af7afe5296e8a9d2f84bd6296f09ef615a9ba43cc649"


def test_match_rate_is_safe_for_empty_and_full_matches():
    assert module.match_rate(0, 0) == 1.0
    assert module.match_rate(0, 100) == 1.0
    assert module.match_rate(1, 100) == 0.99
    assert module.OFFICIAL_ARTIFACT_ID == 16679207520


def test_workflow_uploads_only_aggregate_reports():
    workflow = (Path(__file__).resolve().parents[1] / ".github" / "workflows" / "tejhq-official-crosscheck.yml").read_text()
    assert "never raw data" in workflow.lower()
    assert "reports/tejhq-crosscheck/" in workflow
    assert "actions: read" in workflow
