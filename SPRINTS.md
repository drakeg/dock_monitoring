# Sprints

## Current: reliable backup monitoring

- Delivered on main: Restic backup verification, scheduling wrapper, freshness checks and Prometheus alert rules.
- Delivered on main: readable atomic metrics, consistent opt-in gating, shell regression tests (PR #63).
- In progress: Prometheus alert-rule regression tests; isolated recovery drill.
- Acceptance: success/failure metrics readable by Node Exporter; disabled monitoring produces no backup alerts; CI passes.
- Release gate: isolated database and volume restore drill and verified alert delivery remain outstanding.

## Next: unified white-label portal

- Foundation: portable validated branding profile and documented acceptance criteria.
- Next: persistent settings, secure first administrator setup and branded monitoring dashboard.
- Release requires customer-facing branding, upstream license review and recovery validation.

## Recovery and SMB pilot

Validate isolated restore, document recovery time and limitations, then simplify trusted-LAN onboarding and pilot with small IT teams.
