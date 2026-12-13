import sqlite3

import pytest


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
        details={"test": "database logbook", "secret_values": "never"},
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
