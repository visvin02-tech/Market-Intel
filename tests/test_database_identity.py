from readiness import database_identity


def test_database_identity_detects_neon_oregon_without_exposing_host(monkeypatch):
    monkeypatch.delenv("MARKETINTEL_DATABASE_REGION", raising=False)
    result = database_identity("postgresql://user:secret@ep-example.us-west-2.aws.neon.tech/db?sslmode=require")
    assert result == {
        "provider": "Neon",
        "region": "oregon",
        "region_source": "hostname",
    }
    assert "ep-example" not in str(result)
    assert "secret" not in str(result)


def test_database_identity_prefers_explicit_region_for_supabase(monkeypatch):
    monkeypatch.setenv("MARKETINTEL_DATABASE_REGION", "oregon")
    result = database_identity("postgresql://user:secret@db.example.supabase.co/postgres")
    assert result["provider"] == "Supabase"
    assert result["region"] == "oregon"
    assert result["region_source"] == "environment_override"


def test_database_identity_reports_unknown_region_when_not_exposed(monkeypatch):
    monkeypatch.delenv("MARKETINTEL_DATABASE_REGION", raising=False)
    result = database_identity("postgresql://user:secret@db.example.supabase.co/postgres")
    assert result["provider"] == "Supabase"
    assert result["region"] == "UNKNOWN"
