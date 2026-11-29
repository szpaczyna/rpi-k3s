# media-postgresql

PostgreSQL 17 instance for the *arr apps in namespace `media`, deployed with
the chart `groundhog2k/postgres` from `https://groundhog2k.github.io/helm-charts/`.
The Helm release and the Service are both named `media-postgresql`. The Service
is a LoadBalancer on `10.0.0.43`; the media apps connect by Service name.

## Files

| File | Description |
|---|---|
| `values-public.yaml` | Non-sensitive chart config (image, config, init script, exporter sidecar) |
| `values.enc.yaml` | Superuser password. SOPS encrypted |
| `users.enc.yaml` | Secret `media-postgresql-users`, one `<APP>_DB_PASSWORD` per app. SOPS encrypted |
| `pgpass.enc.yaml` | Secret `media-postgresql-pgpass` for the backup jobs. SOPS encrypted |
| `hba-configmap.yaml` | ConfigMap `media-postgresql-hba` with `pg_hba.conf` (host rules `scram-sha-256`), mounted at `/etc/postgresql-hba` |
| `deploy` | Deploy script (repo, ConfigMap and Secrets, helm install, backup jobs) |
| `backup-job.yaml` | CronJob `media-postgres-backup`, runs daily at 02:30. Dumps every app's main database and `bazarr` |
| `backup-full-job.yaml` | CronJob `media-postgres-full-backup`, runs daily at 01:30 |
| `run_client.sh` | Opens an interactive `psql` session from a throwaway pod |

## Roles and databases

`10-media-dbs.sh` in `customScripts` creates them on the first start, from the
passwords in `media-postgresql-users`. media-stack reads the same Secret.

| Role | Databases |
|---|---|
| `sonarr` | `sonarr-main`, `sonarr-log` |
| `radarr` | `radarr-main`, `radarr-log` |
| `prowlarr` | `prowlarr-main`, `prowlarr-log` |
| `lidarr` | `lidarr-main`, `lidarr-log` |
| `readarr` | `readarr-main`, `readarr-log`, `readarr-cache` |
| `bazarr` | `bazarr` |

Each role owns its databases and is the only role besides `postgres` with
`CONNECT` on them.

The init script runs only on an empty data directory. To change a password
later, update `users.enc.yaml`, run `ALTER ROLE <app> PASSWORD '...'` through
`run_client.sh`, then apply the Secret and restart the app.

## Architecture

- **Image**: `postgres:17.12` in `values-public.yaml`, `backup-job.yaml`,
  `backup-full-job.yaml`, and `run_client.sh`. Change all four together.
  PostgreSQL 17 because Lidarr's migration is not guaranteed on 18 and Readarr
  documents 15-17. Renovate ignores this directory.
- **Config**: `args` passes `config_file=/etc/postgresql/postgresql.conf`.
  Without it the chart's `customConfig` is written but never read.
- **Backups**: both CronJobs read `PGPASS` from Secret `media-postgresql-pgpass`
  (key `pgpass`) and write to `/data/nfs/postgres-backups` (`media/<db>/` and
  `full/media-postgresql-*.sql.gz`), 14 days retention.
- **Version pin**: `VERSION="1.6.8"` in `deploy`.

## Deployment

    cd cluster/helm/media-postgresql
    ./deploy

The script:
1. Adds the `groundhog2k` Helm repo only if it is not configured.
2. Applies `hba-configmap.yaml`, `users.enc.yaml` and `pgpass.enc.yaml`.
3. Runs `helm upgrade --install media-postgresql` with `values-public.yaml` and
   `values.enc.yaml` (via `sops -d`) into namespace `media`.
4. Applies `backup-job.yaml` and `backup-full-job.yaml`.

A change to `hba-configmap.yaml` alone needs `kubectl apply` and
`SELECT pg_reload_conf()`, no restart.

## Secrets

    sops ./values.enc.yaml
    sops ./users.enc.yaml
    sops ./pgpass.enc.yaml

The superuser password appears twice, in `values.enc.yaml` and in the `pgpass`
line. Change both together.

## Manual steps

Both backup jobs fail when `/data/nfs/postgres-backups/.backup-target` is
missing. `deploy` does not create it; see
[`cluster/backup`](../../backup/README.md#nfs-marker).

## Verification

    kubectl -n media get pods,svc,cronjob | grep -E 'media-postgres'
    helm list -n media
    ./run_client.sh

Check that:
- the `media-postgresql-0` pod is `Running` and `2/2` Ready
- `\l` lists the 12 databases above and `\du` the 6 roles
- `SHOW password_encryption` returns `scram-sha-256`
