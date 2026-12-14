#!/usr/bin/env python3
"""Create non-login role stubs for a local pg_restore validation target."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import psycopg
from psycopg import sql


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--inventory", required=True)
    parser.add_argument("--dsn-env", default="MARKETINTEL_RESTORE_URL")
    args = parser.parse_args()
    dsn = os.getenv(args.dsn_env, "")
    if not dsn:
        raise SystemExit(f"Required connection variable {args.dsn_env} is missing.")
    inventory = json.loads(Path(args.inventory).read_text(encoding="utf-8"))
    roles = inventory.get("role_names", [])
    with psycopg.connect(dsn) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT rolname FROM pg_roles")
            existing = {row[0] for row in cur.fetchall()}
            created = []
            for role in roles:
                if role not in existing and not role.startswith("pg_") and role != "postgres":
                    cur.execute(sql.SQL("CREATE ROLE {} NOLOGIN").format(sql.Identifier(role)))
                    created.append(role)
    print(json.dumps({"roles_required": len(roles), "role_stubs_created": len(created)}))
    

if __name__ == "__main__":
    main()
