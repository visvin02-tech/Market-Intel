#!/usr/bin/env python3
"""Read-only PostgreSQL inventory used to compare backup and restored databases."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import psycopg
from psycopg import sql


def inventory(dsn: str) -> dict:
    with psycopg.connect(dsn, connect_timeout=20) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT current_database(), current_setting('server_version'), current_user")
            database, server_version, current_user = cur.fetchone()
            cur.execute("""
                SELECT n.nspname, c.relname
                FROM pg_class c
                JOIN pg_namespace n ON n.oid=c.relnamespace
                WHERE c.relkind IN ('r','p')
                  AND n.nspname NOT IN ('pg_catalog','information_schema')
                  AND n.nspname NOT LIKE 'pg_toast%'
                  AND n.nspname NOT LIKE 'pg_temp_%'
                ORDER BY n.nspname, c.relname
            """)
            tables = cur.fetchall()
            counts = {}
            owners = {}
            for schema, table in tables:
                cur.execute("""
                    SELECT pg_get_userbyid(c.relowner)
                    FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace
                    WHERE n.nspname=%s AND c.relname=%s
                """, (schema, table))
                owner = cur.fetchone()[0]
                cur.execute(sql.SQL("SELECT count(*) FROM {}.{}").format(
                    sql.Identifier(schema), sql.Identifier(table)
                ))
                counts[f"{schema}.{table}"] = int(cur.fetchone()[0])
                owners[f"{schema}.{table}"] = owner
            cur.execute("""
                SELECT count(*)
                FROM pg_trigger t
                JOIN pg_class c ON c.oid=t.tgrelid
                JOIN pg_namespace n ON n.oid=c.relnamespace
                WHERE NOT t.tgisinternal
                  AND n.nspname NOT IN ('pg_catalog','information_schema')
            """)
            triggers = int(cur.fetchone()[0])
            cur.execute("""
                SELECT count(*)
                FROM pg_indexes
                WHERE schemaname NOT IN ('pg_catalog','information_schema')
            """)
            indexes = int(cur.fetchone()[0])
            cur.execute("""
                SELECT count(*)
                FROM pg_constraint con
                JOIN pg_class c ON c.oid=con.conrelid
                JOIN pg_namespace n ON n.oid=c.relnamespace
                WHERE n.nspname NOT IN ('pg_catalog','information_schema')
            """)
            constraints = int(cur.fetchone()[0])
            cur.execute("SELECT extname FROM pg_extension ORDER BY extname")
            extensions = [row[0] for row in cur.fetchall()]
            cur.execute("""
                SELECT rolname FROM pg_roles
                WHERE rolname NOT LIKE 'pg_%' AND rolname <> 'postgres'
                ORDER BY rolname
            """)
            role_names = [row[0] for row in cur.fetchall()]
            cur.execute("""
                SELECT count(*) FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace
                WHERE c.relkind='S' AND n.nspname NOT IN ('pg_catalog','information_schema')
            """)
            sequence_count = int(cur.fetchone()[0])
            cur.execute("""
                SELECT count(*) FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace
                WHERE c.relkind IN ('v','m') AND n.nspname NOT IN ('pg_catalog','information_schema')
            """)
            view_count = int(cur.fetchone()[0])
            cur.execute("""
                SELECT count(*) FROM pg_proc p JOIN pg_namespace n ON n.oid=p.pronamespace
                WHERE n.nspname NOT IN ('pg_catalog','information_schema')
            """)
            function_count = int(cur.fetchone()[0])
            cur.execute("SELECT count(*) FROM pg_default_acl")
            default_acl_count = int(cur.fetchone()[0])
            cur.execute("""
                SELECT count(*) FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace
                WHERE n.nspname NOT IN ('pg_catalog','information_schema') AND c.relacl IS NOT NULL
            """)
            object_acl_count = int(cur.fetchone()[0])
            migration_version = None
            if "public.schema_migrations" in counts:
                cur.execute("SELECT COALESCE(MAX(version),0) FROM public.schema_migrations")
                migration_version = int(cur.fetchone()[0])
    return {
        "database": database,
        "server_version": server_version,
        "current_user": current_user,
        "table_count": len(counts),
        "table_rows": counts,
        "table_owners": owners,
        "role_names": role_names,
        "sequence_count": sequence_count,
        "view_count": view_count,
        "function_count": function_count,
        "default_acl_count": default_acl_count,
        "object_acl_count": object_acl_count,
        "total_rows": sum(counts.values()),
        "trigger_count": triggers,
        "index_count": indexes,
        "constraint_count": constraints,
        "extensions": extensions,
        "migration_version": migration_version,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dsn-env", default="MARKETINTEL_DATABASE_URL")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    dsn = os.getenv(args.dsn_env, "")
    if not dsn:
        raise SystemExit(f"Required connection variable {args.dsn_env} is missing.")
    result = inventory(dsn)
    Path(args.output).write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps({
        "database": result["database"],
        "server_version": result["server_version"],
        "current_user": result["current_user"],
        "table_count": result["table_count"],
        "total_rows": result["total_rows"],
        "trigger_count": result["trigger_count"],
        "index_count": result["index_count"],
        "constraint_count": result["constraint_count"],
        "migration_version": result["migration_version"],
    }, sort_keys=True))


if __name__ == "__main__":
    main()
