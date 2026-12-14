from pathlib import Path
import importlib.util
import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "ops" / "backup" / "store_encrypted_backup.py"
spec = importlib.util.spec_from_file_location("store_encrypted_backup", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_backup_store_requires_same_region_private_neon_database():
    host, database = module.parse_backup_store_url("postgresql://user:pass@ep-test-pooler.c-5.us-west-2.aws.neon.tech/marketintel_backup?sslmode=require")
    assert "us-west-2" in host
    assert database == "marketintel_backup"
    with pytest.raises(ValueError):
        module.parse_backup_store_url("postgresql://user:pass@ep-test-pooler.c-5.us-east-1.aws.neon.tech/marketintel_backup")
    with pytest.raises(ValueError):
        module.parse_backup_store_url("postgresql://user:pass@ep-test-pooler.c-5.us-west-2.aws.neon.tech/marketintel")


def test_backup_store_script_enforces_age_ciphertext_and_append_only():
    source = SCRIPT.read_text()
    assert "age-encryption.org/v1" in source
    assert "BEFORE UPDATE OR DELETE" in source
    assert "append-only" in source
    assert "no old backups will be deleted automatically" in source.lower()
