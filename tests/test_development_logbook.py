import sqlite3

import pytest

# Runtime production persistence is PostgreSQL; SQLite is isolated test coverage only.


def test_development_logbook_is_append_only_and_persisted(tmp_path, monkeypatch):
    import main

    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setattr(main, "DB_PATH", str(tmp_path / "marketintel-test.db"))
    main.initialize_database_schema()
    with main.connect() as conn:
        versions = {row["version"] for row in conn.execute("SELECT version FROM schema_migrations").fetchall()}
    assert 1 in versions and 2 in versions

    entry = main.DevelopmentLogEntry(
        event_type="TEST_EVENT",
        branch="test",
        commit_sha="abc123",
        status="PASS",
        details={"test": "database logbook", "note": "no credential values included"},
    )
    result = main.append_development_log(entry)
    assert result["id"] == 1
    assert result["status"] == "PASS"

    items = main.read_development_log()["items"]
    assert len(items) == 1
    assert items[0]["event_type"] == "TEST_EVENT"
    assert items[0]["details"]["test"] == "database logbook"

    with main.connect() as conn:
        with pytest.raises(sqlite3.IntegrityError):
            conn.execute("UPDATE development_logbook SET status='FAIL' WHERE id=1")
        with pytest.raises(sqlite3.IntegrityError):
            conn.execute("DELETE FROM development_logbook WHERE id=1")

    # The append survives closing and reopening a separate database connection.
    with main.connect() as conn:
        row = conn.execute("SELECT status FROM development_logbook WHERE id=?", (1,)).fetchone()
    assert row["status"] == "PASS"


def test_development_logbook_status_is_constrained():
    import pytest
    from pydantic import ValidationError
    from main import DevelopmentLogEntry

    with pytest.raises(ValidationError):
        DevelopmentLogEntry(event_type="BAD", status="SUCCESS")



def test_development_logbook_rejects_secret_like_fields_and_values(tmp_path, monkeypatch):
    from fastapi import HTTPException
    import main

    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setattr(main, "DB_PATH", str(tmp_path / "marketintel-secret-test.db"))
    main.initialize_database_schema()

    bad_entries = [
        main.DevelopmentLogEntry(event_type="SECRET_TEST", status="PASS", details={"api_token": "hidden"}),
        main.DevelopmentLogEntry(event_type="SECRET_TEST", status="PASS", details={"note": "Authorization: Bearer abcdefghijklmnopqrstuvwxyz123456"}),
        main.DevelopmentLogEntry(event_type="SECRET_TEST", status="PASS", details={"note": "postgresql://user:password@host/db"}),
    ]
    for entry in bad_entries:
        with pytest.raises(HTTPException) as exc:
            main.append_development_log(entry)
        assert exc.value.status_code == 422


def test_postgres_logbook_trigger_uses_valid_dollar_quoting():
    from pathlib import Path

    source = Path("main.py").read_text()
    assert "LANGUAGE plpgsql AS $$" in source
    assert "END; $$" in source



def test_admin_logbook_api_requires_bearer_token(tmp_path, monkeypatch):
    import importlib
    from fastapi.testclient import TestClient

    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setenv("MARKETINTEL_API_TOKEN", "test-marketintel-token")
    monkeypatch.setattr("main.DB_PATH", str(tmp_path / "marketintel-admin-api.db"), raising=False)
    import main
    main = importlib.reload(main)
    monkeypatch.setattr(main, "DB_PATH", str(tmp_path / "marketintel-admin-api.db"))
    main.initialize_database_schema()

    client = TestClient(main.app)
    assert client.get("/api/admin/development-logbook").status_code == 401
    assert client.post("/api/admin/development-logbook", json={"event_type": "TEST", "status": "PASS"}).status_code == 401

    headers = {"Authorization": "Bearer test-marketintel-token"}
    read_response = client.get("/api/admin/development-logbook", headers=headers)
    assert read_response.status_code == 200
    assert "items" in read_response.json()
