# Contributing

Select a ready item in BACKLOG.md and use a focused branch and PR. Update SPRINTS.md and documentation. Run `docker compose config --quiet` with local configuration, `bash -n` on changed scripts, and the checks in `.github/workflows/validate.yml`. Test deployments on an isolated Docker host; never run volume deletion against production. Keep README badges accurate using the central standards badge policy. Required checks must pass before merge. Never commit credentials or backup artifacts.
