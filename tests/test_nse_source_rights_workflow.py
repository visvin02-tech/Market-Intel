from pathlib import Path


def test_nse_backfill_is_disabled_without_documented_source_rights():
    workflow = (Path(__file__).resolve().parents[1] / ".github" / "workflows" / "nse-history-backfill.yml").read_text()
    assert "NSE_DATA_AUTOMATION_AUTHORIZED == 'true'" in workflow
    assert "NSE_DATA_AUTHORIZATION_REFERENCE != ''" in workflow
    assert "source_rights_approved:" in workflow
    assert "default: false" in workflow
    assert "github.event_name != 'workflow_dispatch' || inputs.source_rights_approved == 'true'" in workflow
