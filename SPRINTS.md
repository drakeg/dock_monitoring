# Sprints

## Current: reliable backup monitoring

- Delivered on main: Restic backup verification, scheduling wrapper, freshness checks and Prometheus alert rules.
- Delivered on main: readable atomic metrics, consistent opt-in gating, shell regression tests (PR #63).
- In progress: Prometheus alert-rule regression tests; isolated recovery drill.
- Acceptance: success/failure metrics readable by Node Exporter; disabled monitoring produces no backup alerts; CI passes.
- Release gate: isolated database and volume restore drill and verified alert delivery remain outstanding.

## Next: unified white-label portal

- Foundation: portable validated branding profile and documented acceptance criteria.
- In progress: SQLite-backed branding and atomic local owner bootstrap with regression tests.
- Delivered on main: authenticated GUI, branding administration and isolated Compose prototype (PR #69).
- Delivered on main: live Prometheus dashboard and opt-in integrated Compose deployment (PR #71).
- In progress: persistent session revocation and login throttling.
- Next: HTTPS integration, administrator recovery, roles and database portability.
- Release requires customer-facing branding, upstream license review and recovery validation.

## Recovery and SMB pilot

Validate isolated restore, document recovery time and limitations, then simplify trusted-LAN onboarding and pilot with small IT teams.
