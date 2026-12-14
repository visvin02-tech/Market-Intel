from pathlib import Path
import yaml


def test_independent_backup_workflow_is_single_manual_fail_closed_job():
    path = Path(__file__).resolve().parents[1] / ".github" / "workflows" / "independent-db-backup.yml"
    raw = path.read_text(encoding="utf-8")
    workflow = yaml.load(raw, Loader=yaml.BaseLoader)
    assert workflow["on"]["workflow_dispatch"]["inputs"]["confirm_backup"]["default"] == "false"
    assert list(workflow["jobs"]) == ["backup-restore"]
    job = workflow["jobs"]["backup-restore"]
    assert "confirm_backup == 'true'" in job["if"]
    assert "MARKETINTEL_DATABASE_URL" in job["env"]
    assert "MARKETINTEL_BACKUP_AGE_IDENTITY" in job["env"]
    assert "MARKETINTEL_BACKUP_AGE_RECIPIENT" in job["env"]
    assert raw.count("backup-restore:") == 1
    assert "MARKETINTEL_DATABASE_URL" in raw
    assert "print(dsn)" not in raw
    assert "echo $MARKETINTEL_DATABASE_URL" not in raw
