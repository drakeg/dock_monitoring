# Sprints

## Current: reliable backup monitoring

- Delivered on main: Restic backup verification, scheduling wrapper, freshness checks and Prometheus alert rules.
- In progress: readable atomic metrics, consistent opt-in gating, regression tests.
- Acceptance: success/failure metrics readable by Node Exporter; disabled monitoring produces no backup alerts; CI passes.
- Release gate: isolated database and volume restore drill and verified alert delivery remain outstanding.

## Next: recovery and SMB pilot

Validate isolated restore, document recovery time and limitations, then simplify trusted-LAN onboarding and pilot with small IT teams.
