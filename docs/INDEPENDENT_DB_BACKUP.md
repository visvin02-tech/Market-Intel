# MarketIntel independent encrypted PostgreSQL backup

## Purpose and safety

This is a manual-only, read-only production export followed by an isolated PostgreSQL 16 restore test. It does not migrate, delete, overwrite or cut over the production database. The workflow is disabled unless the operator explicitly selects `confirm_backup=true`.

It uses:
- Direct Neon Oregon PostgreSQL connection (not the pooled endpoint).
- PostgreSQL 16 client binaries run inside the `postgres:16` service container, matching the PostgreSQL 16.16 source/restore major version.
- `pg_dump` custom-format export.
- SHA-256 of the plaintext dump and verification after decryption.
- `age` public-key encryption.
- A temporary PostgreSQL 16 service container for restore testing.
- Exact comparison of table names/row counts, table owners, non-system role names, triggers, indexes, constraints, sequences, views, functions, extensions, ACL counts and schema migration version.
- Encrypted dump and encrypted manifest published as a GitHub Release asset. The repository is public, so the release assets are ciphertext only; the private age identity is never committed or uploaded.

The logical dump preserves object ownership and ACLs. Role passwords and provider-level role attributes are not exported; role names are recreated as NOLOGIN stubs only in the isolated restore test. A production restore must use the existing Neon role or recreate its login/permissions separately. The restore test is not a production cutover.

## Owner setup required

In GitHub repository Settings → Secrets and variables → Actions, configure:

**Secrets**
- `MARKETINTEL_DATABASE_URL`: direct (non-pooler) Neon connection string for database `marketintel`, Oregon region `us-west-2`, application role `marketintel_app`. Do not paste it into chat.
- `MARKETINTEL_BACKUP_AGE_IDENTITY`: private age identity key line beginning `AGE-SECRET-KEY-1`. Keep the private key outside the repository.

**Variable**
- `MARKETINTEL_BACKUP_AGE_RECIPIENT`: public age recipient beginning `age1`.

Generate a key pair on a trusted local machine with `age-keygen -o age-key.txt`. The file contains a public recipient comment and a private identity line. Copy only the public `age1...` recipient into the repository variable and only the `AGE-SECRET-KEY-1...` private line into the repository secret. Never share either key in chat. Retain a separate offline copy of the private identity.

## Run procedure

1. Add the two secrets and one variable above.
2. Open Actions → **MarketIntel independent encrypted PostgreSQL backup and restore**.
3. Run workflow with `confirm_backup=false` first only to confirm it is skipped. Then, when ready, dispatch with `confirm_backup=true`.
4. Confirm the workflow reports a source inventory, SHA-256 verification, isolated restore PASS and release tag.
5. Download the encrypted release assets and retain them in a second secure location. Keep the private age identity separately.
6. For a future recovery, decrypt with the private age identity, restore into a separate Neon branch/database, compare the encrypted manifest's table counts/schema objects, verify append-only triggers, and only then plan any cutover with rollback.

GitHub release assets allow up to 1000 assets per release, each under 2 GiB, with no total release size limit. The workflow enforces the per-file limit and publishes only encrypted files. GitHub Actions artifacts are not used for long-term retention.

## Current status

BLOCKED until the owner configures the direct Oregon database URL and age keys and explicitly runs the workflow. No production export, database write, migration or cutover has been performed by this change.
