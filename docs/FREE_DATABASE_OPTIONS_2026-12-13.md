# Free PostgreSQL options for MarketIntel — 2026-12-13

## Requirements
- $0 operation cost; no card-backed paid overages or automatic paid conversion.
- Exact same region as the main Render app: Oregon / AWS us-west-2.
- PostgreSQL compatibility with the current FastAPI app.
- Explicit quota, suspension, backup and retention limits.
- No production cutover until a restore test and connection verification pass.

## Comparison

| Provider | Free limits / region | Recovery and availability constraints | Decision |
|---|---|---|---|
| Neon Free | $0; Oregon (AWS us-west-2); 1 GB per project; 100 compute-hours/month; 5 GB egress/month; no card required | Compute suspends after 5 minutes idle; 6-hour instant-restore window on Free; treat it as short-window recovery, not a long-term independent backup. Implement and verify an encrypted external pg_dump schedule. | **Best same-region candidate** for staging and a carefully controlled runtime pilot, with an independent backup plan. |
| Supabase Free | $0; Oregon (us-west-2); 500 MB DB; 5 GB egress | Pauses after low activity for 7 days; no automatic backups; manual export required. | Exact region match, but smaller and less suitable for always-on service. |
| Prisma Postgres Free | $0; 2 GB; 200k SQL operations/month; no card; 50 databases | No backups on Free. Available US West region is San Francisco (us-west-1), not Oregon. | Good free alternative if app region changes to match; not same-region today. |
| Render Free Postgres | $0; 1 GB; current workspace already has a Singapore DB | Expires 30 days after creation; no backups; one active Free DB per workspace. | Not acceptable as a durable system of record. |
| Self-managed PostgreSQL | Open-source; no SaaS subscription if an already-owned always-on host exists | Depends on existing hardware, network, power, firewall, monitoring and independent backups. No such host has been verified. | Fallback architecture only after verifying a suitable existing host. |

## Recommended route

1. Prefer Neon Free in `aws-us-west-2` because it matches the current main Render service region exactly and is PostgreSQL-compatible.
2. Use the free plan only; do not enable Neon AI Gateway or any paid model/compute feature. Do not add a payment card or select a paid plan.
3. Treat Neon as a candidate, not accepted production storage, until the account connection is confirmed, quota guardrails are checked, and an encrypted independent backup/restore process is demonstrated.
4. Use a pooled connection for application traffic and a direct connection for migrations/dumps; never commit either connection string.
5. Keep the current Singapore Render database untouched and read-only until a complete export, row-count/hash comparison, restore test and application cutover succeed.
6. If Neon is unavailable or the free limits prove inadequate, keep the version-controlled GitHub logbook and Parquet/DuckDB research store; mark runtime DB persistence as blocked rather than using ephemeral local SQLite.

## Current blocker and safe next action

The Neon connector is available but not yet connected to this conversation. The user must connect it through the ChatGPT app connection prompt. Once connected, the next safe sequence is: inspect account/project state, create a Free Oregon project only if it is available at $0 without card/payment activation, create schema on a non-production branch, test append-only audit writes, export/restore, and only then prepare the production environment variable update. No paid conversion is permitted.

## Source references
- Neon plan limits: https://neon.com/docs/introduction/plans
- Neon regions: https://neon.com/docs/introduction/regions
- Supabase pricing: https://supabase.com/pricing
- Supabase free project pausing: https://supabase.com/docs/guides/platform/free-project-pausing
- Prisma pricing: https://www.prisma.io/pricing
- Prisma regions: https://www.prisma.io/docs/postgres/faq
- Render free plan limits: https://render.com/docs/free
