# White-label MVP

A single customer-controlled brand is a release acceptance criterion. Preserve existing monitoring engines and data. Customer-facing workflows must use one authenticated portal, with configurable company/product name, logo, colors, domain, support details, notifications and reports. Upstream administrative consoles remain restricted to trusted operators, not ordinary customers. Preserve required notices and attribution; do not remove upstream trademarks or assume redistribution rights. Review licenses, trademarks and supported APIs for the exact distributed versions before commercial packaging. Grafana, Uptime Kuma, Request Tracker, BookStack and Dockge require individual review; no paid white-label features are assumed.

## Delivery sequence

1. Persistent validated branding settings and authenticated administrator setup.
2. Branded read-only monitoring dashboard using server-side Prometheus queries.
3. Central permissions and service adapters for availability, tickets and documentation.
4. Branded notifications, reports and status pages; upgrade and backup tests.
5. Pilot with an SMB/MSP; verify no upstream branding leaks in ordinary workflows, while license notices remain accessible.

No public exposure of administrative consoles or raw service credentials. One Compose deployment; no new paid dependencies. Multi-tenant MSP isolation is a separate security milestone, not implied by branding.

## Persistent foundation

For isolated development, create a private directory and run `python3 portal/manage.py --database /private/path/portal.db create-owner owner`, then `python3 portal/manage.py --database /private/path/portal.db import-branding portal/branding.example.json`. Export with `export-branding`. These commands require trusted filesystem access. SQLite is the initial single-installation development backend; other database adapters and GUI administration remain pending. Do not expose this database or commands to untrusted users. Back up the database using SQLite-aware tooling before upgrades.

## Portal prototype

Run `docker compose -f portal/compose.yml up -d --build` then `docker compose -f portal/compose.yml exec portal python manage.py --database /data/portal.db create-owner owner`. The port defaults to loopback 8090. Use a trusted HTTPS reverse proxy before signing in; secure session cookies are mandatory. Do not publish the raw HTTP port to a LAN or Internet. Branding is editable after login. The dashboard deliberately shows no fabricated monitoring data. This prototype is single-owner only; rate limiting, TLS integration, session revocation, role management and backup coverage are release gates.

## Integrated monitoring preview

Use `docker compose --profile portal up -d --build portal` to attach the portal to the existing monitoring network. Initialize the owner with `docker compose exec portal python manage.py --database /data/portal.db create-owner owner`. Keep the default loopback binding and use trusted HTTPS. The integrated portal uses a separate Compose-managed volume; do not assume it shares the standalone prototype database. Back up or migrate existing portal data explicitly before switching. The dashboard uses fixed read-only Prometheus queries; scrape reachability is not application availability. Missing data is not reported as healthy.

## Session security

Sessions expire after eight hours and logout revokes the server-side token. Existing prototype cookies require a fresh login. Login attempts are limited to ten per minute across the single installation, including successful attempts; this conservative global limit can temporarily deny legitimate login during abuse. Keep the portal behind trusted HTTPS and restricted network access. Distributed rate limiting and administrator recovery remain pending.
