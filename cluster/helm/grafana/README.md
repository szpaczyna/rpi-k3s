# Grafana

Dashboards for the cluster, deployed with the chart `grafana-community/grafana`
(`14.6.1`) from `https://grafana-community.github.io/helm-charts`. The old
`grafana/grafana` chart stopped at `10.5.x`.

## Files

| File | Description |
|---|---|
| `values.yaml` | Chart values: image, persistence on Longhorn, probes, deployment strategy, admin Secret reference |
| `values.enc.yaml` | `grafana.ini` `auth.generic_oauth` settings for Authelia. SOPS encrypted |
| `deploy` | Deploy script (repo, namespace, secrets, backup CronJob, helm install) |
| `admin-creds.enc.yaml` | Admin credentials Secret, referenced as `grafana-admin-creds`. SOPS encrypted |
| `oidc-secret.enc.yaml` | Secret `grafana-oidc` with the Authelia OIDC client secret (key `client-secret`). SOPS encrypted |
| `backup-secret.enc.yaml` | Secret used by the backup CronJob. SOPS encrypted |
| `backup-cronjob.yaml` | CronJob `grafana-backup-tool` in `monitoring`, runs daily at 04:03 |

## Architecture

- **Image**: `grafana/grafana:13.3.2`, set in `values.yaml`. The chart version
  (`14.6.1`) and the image tag are separate values. The default tag keeps a
  shell in the pod for maintenance; the distroless tag has none.
- **Database**: SQLite on the PVC with `[database] wal = true`. Without WAL,
  13.x logs `database is locked (SQLITE_BUSY)` about once a minute and fails the
  readiness probe.
- **Storage**: PVC on `storageClassName: longhorn`.
- **Rollout**: `deploymentStrategy: Recreate`, so the old pod stops before the
  new one starts on the same PVC.
- **Admin credentials**: `admin.existingSecret` points to `grafana-admin-creds`.
- **SSO**: `auth.generic_oauth` (in `values.enc.yaml`) signs users in through Authelia (client
  `grafana`, see [`cluster/helm/authelia`](../authelia/README.md#openid-connect-provider)).
  The client secret reaches the pod as `GF_AUTH_GENERIC_OAUTH_CLIENT_SECRET`
  from Secret `grafana-oidc`. `role_attribute_path` maps the Authelia group
  `admin` to `Admin`; members of `home` and everyone else get `Viewer`. The
  login form stays enabled, so the local `admin` account still works when
  Authelia is down.
- **Backups**: CronJob `grafana-backup-tool` runs
  `szpaczyn/grafana-backup-tool:1.4.3` as UID 1337. The init container
  `fix-permissions` runs before it and fails the job when
  `/data/nfs/grafana-backups/.backup-target` is missing (see
  [`cluster/backup`](../../backup/README.md#nfs-marker)).
- **Backup limits**: the CronJob sets `API_AUTH_CHECK=false`, because the
  tool's auth pre-check calls `/api/auth/keys`, which Grafana 12 removed. Two
  sections fail on 13 and the job still exits 0: dashboard versions (404, the
  numeric-ID versions API is gone) and legacy alert channels (unused).
- **Probes**: liveness uses `/healthz` with a 300 s initial delay, because
  `/api/health` returns 503 while a first-start migration runs. Readiness uses
  `/api/health` with a 5 s timeout.
- **Datasources**: provisioned from `values.yaml`. `deleteDatasources` removes
  retired sources by name; the API refuses to delete provisioned ones.

## Deployment

    cd cluster/helm/grafana
    ./deploy

The script:
1. Adds the `grafana-community` Helm repo only if it is not configured. It does not run
   `helm repo update`.
2. Creates namespace `monitoring` if it is missing.
3. Applies `admin-creds.enc.yaml`, `oidc-secret.enc.yaml` and
   `backup-secret.enc.yaml` (via `sops -d`) into `monitoring`, before Helm runs.
4. Applies `backup-cronjob.yaml`.
5. Runs `helm upgrade --install` with `values.yaml` and `--version 14.6.1`.

To change the chart version, edit `VERSION` in `deploy`, run `make helm-update`
from the repository root, then run `./deploy`.

## Secrets

The three `*.enc.yaml` files live next to the chart. To edit:

    sops ./admin-creds.enc.yaml
    sops ./oidc-secret.enc.yaml
    sops ./backup-secret.enc.yaml

To view without editing:

    sops -d ./admin-creds.enc.yaml

## Verification

    kubectl -n monitoring rollout status deploy/grafana
    kubectl -n monitoring get cronjob grafana-backup-tool
    helm list -n monitoring

Check that:
- `rollout status` reports `successfully rolled out`
- the CronJob shows `SCHEDULE` `3 4 * * *` and `SUSPEND` `False`
- `helm list` shows `grafana` at chart `grafana-14.6.1`

## Upgrade from 10.x to 13

This database had already met Grafana 13 once (2026-10-05) and was rolled back
to 10.4. The rollback left two traps for the next 13.x start:

- `unifiedstorage_migration_log` marks the dashboard migration as done, so 13
  skips it and serves the October copies instead of the legacy `dashboard` table.
- `star` and `dashboard_tag` rows written by 10.4 after the rollback have NULL
  in the columns that the October run added, and 13 fails to scan them
  (`Scan error on column index 2, name "dashboard_uid"`).

Run the fix with Grafana scaled to 0, against a copy saved first
(`cp grafana.db grafana.db.pre-13`), from a helper pod that mounts the PVC:

    DELETE FROM unifiedstorage_migration_log WHERE migration_id = 'folders and dashboards migration';
    UPDATE star SET
      dashboard_uid = (SELECT uid FROM dashboard WHERE dashboard.id = star.dashboard_id),
      org_id = (SELECT org_id FROM dashboard WHERE dashboard.id = star.dashboard_id),
      updated = CURRENT_TIMESTAMP
    WHERE dashboard_uid IS NULL;
    DELETE FROM star WHERE dashboard_uid IS NULL;
    UPDATE dashboard_tag SET
      dashboard_uid = (SELECT uid FROM dashboard WHERE dashboard.id = dashboard_tag.dashboard_id)
    WHERE dashboard_uid IS NULL;
    DELETE FROM dashboard_tag WHERE dashboard_uid IS NULL;

On start, 13 re-runs the migration (about 20 s on a Pi) and logs a count
validation of legacy against unified dashboards. If search later lists
dashboards that return 404, restart the pod: the bleve index lives in an
`emptyDir` and rebuilds from storage.

Angular plugins (`farski-blendstat-panel`, `grafana-singlestat-panel`) and the
unsigned `btplc-status-dot-panel` do not load on 13. Grafana 13 converts
singlestat panels to Stat when a dashboard loads.

Rollback: `helm rollback grafana <revision> -n monitoring`, then, with Grafana
scaled to 0, restore `grafana.db.pre-13` and move the plugins back from
`plugins.removed/`.
