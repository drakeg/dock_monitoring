#!/usr/bin/env bash
set -euo pipefail
root="$(mktemp -d)"
trap 'rm -rf "$root"' EXIT
mkdir -p "$root/scripts" "$root/backup-metrics"
cp scripts/run-scheduled-backup.sh "$root/scripts/"
touch "$root/.env"
printf 'exit 0\n' > "$root/scripts/restic-backup.sh"
cd "$root"
bash scripts/run-scheduled-backup.sh
test ! -e backup-metrics/backup-status.prom
printf 'dock_backup_monitoring_enabled 1\n' > backup-metrics/backup-monitoring.enabled.prom
bash scripts/run-scheduled-backup.sh
grep -qx 'dock_backup_last_run_success 1' backup-metrics/backup-status.prom
test "$(stat -c %a backup-metrics/backup-status.prom)" = 644
grep -E '^dock_backup_last_success_timestamp_seconds [1-9][0-9]+$' backup-metrics/backup-status.prom
printf 'exit 7\n' > scripts/restic-backup.sh
rc=0
bash scripts/run-scheduled-backup.sh || rc=$?
test "$rc" = 7
grep -qx 'dock_backup_last_run_success 0' backup-metrics/backup-status.prom
test -s backup-status/last-failure.txt
printf 'exit 0\n' > scripts/restic-backup.sh
bash scripts/run-scheduled-backup.sh
grep -qx 'dock_backup_last_run_success 1' backup-metrics/backup-status.prom
test ! -e backup-status/last-failure.txt
