# Pi-hole Exporter

Deploys `szpaczyn/pihole-exporter:v0.1.0` into namespace `monitoring`. The
exporter ([szpaczyna/pihole-exporter](https://github.com/szpaczyna/pihole-exporter),
written in Go) queries the Pi-hole v6 API and serves metrics on port `9617` at
`/metrics`. It keeps the metric names of
[nbx3/pihole-exporter](https://github.com/nbx3/pihole-exporter), which this
chart ran before, and adds a `port` label to the upstream series plus new
metric families. The image is published for `linux/amd64` and `linux/arm64`.

## How it reaches Pi-hole

Pi-hole runs on `10.0.0.2`, outside the cluster. The exporter calls
`http://10.0.0.2:80` directly. The Service in the [`pihole`](../pihole) chart
only backs the admin UI HTTPRoute.

## Scraping

The pod carries `prometheus.io/scrape`, `prometheus.io/port`, and
`prometheus.io/path` annotations. Prometheus's built-in `kubernetes-pods` job
consumes them, so the metrics carry `job="kubernetes-pods"` instead of
`job="pihole"`. No Service is rendered.

The probes call `/health`, which answers without contacting Pi-hole. The
exporter caches API responses for 30 seconds (`CACHE_TTL`), holds one API
session and logs it out when the pod stops.

## Secrets

`secret.enc.yaml` holds a Secret named `pihole-exporter` with the key
`PIHOLE_PASSWORD`. The `deploy` script decrypts and applies it, and the pod
passes the key to the exporter under the same name. Use a Pi-hole
application password (Settings > Web interface / API > Configure app
password).

Create the file once:

```sh
cd cluster/helm/pihole-exporter
read -rs PIHOLE_APP_PASSWORD
printf 'apiVersion: v1\nkind: Secret\nmetadata:\n  name: pihole-exporter\ntype: Opaque\nstringData:\n  PIHOLE_PASSWORD: %s\n' \
  "${PIHOLE_APP_PASSWORD}" | sops -e --input-type yaml --output-type yaml --filename-override secret.enc.yaml /dev/stdin > secret.enc.yaml
unset PIHOLE_APP_PASSWORD
```

CI applies the placeholder in `.github/ci-fixtures/pihole-exporter.yaml`
instead.

## Configuration

| Setting | Value |
|---|---|
| Image | `szpaczyn/pihole-exporter:v0.1.0` |
| Port | `9617` |
| Pi-hole target | `http://10.0.0.2:80` |
| Security context | `runAsNonRoot: true`, `runAsUser: 65534`, RuntimeDefault seccomp, read-only root filesystem |
| Requests / limits | CPU `10m` / `100m`, memory `32Mi` / `128Mi` |
| Node selector | `kubernetes.io/role: worker` |

## Grafana dashboard

Import the dashboard from the exporter repository,
[`dashboards/pihole-exporter.json`](https://github.com/szpaczyna/pihole-exporter/blob/v0.1.0/dashboards/pihole-exporter.json),
through **Dashboards > New > Import**. Select the Prometheus datasource when
Grafana asks for it. The dashboard has uid `pihole-exporter`, so it does not
replace a dashboard imported from the previous copy in this chart.

All panels read `pihole_*` metrics, including the CPU temperature. The DHCP
leases table stays empty while Pi-hole serves no leases.

Grafana's dashboard sidecar is not enabled in this repository, so the JSON is
for manual import.

## Deploying

```sh
cd cluster/helm/pihole-exporter
./deploy
```

Extra arguments are passed through to `helm upgrade --install`.

## Verifying

```sh
kubectl -n monitoring get pod -l app.kubernetes.io/name=pihole-exporter -o wide
kubectl -n monitoring logs deploy/pihole-exporter
```

Query `pihole_exporter_scrape_success` in Prometheus. It is `1` when every
Pi-hole API call of the last scrape succeeded.
`pihole_exporter_endpoint_up{endpoint}` shows which call failed.

## Cutover from the host exporter

1. Deploy this chart and confirm `up{job="kubernetes-pods",app_kubernetes_io_name="pihole-exporter"}` is `1`.
2. Compare `pihole_dns_queries_total` from both exporters.
3. Deploy `cluster/helm/prometheus`, which no longer carries the static `pihole` job for `10.0.0.2:9617`.
4. Stop and disable the exporter service on `10.0.0.2`.
