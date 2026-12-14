# OIDC live-preflight correction — 2026-12-14 10:55 IST

- PR #79 merged as `0d70d75a8df113f49cef7ab71a816b9ea052b47b` after three-barrier CI #378 and forecast integration CI #103 passed.
- Post-merge NSE workflow run `49217560100` acquired and masked a GitHub OIDC identity, but the preflight gate raised `NameError: urlencode is not defined` before calling the protected admin route. The job completed with ingestion skipped; no NSE ingestion POST occurred.
- Root cause: the OIDC token acquisition step imported `urlencode` in its own process, but the next Python step did not. Created branch `fix/oidc-preflight-live-verification-20261214` to import it in the gate step and to fail the workflow visibly on `BLOCKED_PREFLIGHT_*` errors rather than reporting a successful skip.
- The source-rights variable remained false, manual confirmation false, and schema v3. Even after this fix, the workflow must skip all ingestion until rights approval, schema v4 and explicit confirmation.
- Render service auto-deploy is configured, but at inspection the latest deployment was still the previous SHA `113276c27ce73c3c45fbf02882810235f654ef90`; OIDC runtime verification is pending actual Render deployment of the merged code. No database writes, migration, secret exposure, paid service or trading action.
