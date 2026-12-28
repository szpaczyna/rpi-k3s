<img src="assets/rpi.png" alt="Raspberry Pi logo" align="left" width="144px" height="144px"/>

<br>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span style="font-size: 2em; font-weight: bold;">rpi-k3s</span>
<br>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span style="font-size: 1.3em; font-weight: normal;">Home Cloud on Raspberry Pi(s)</span>
<br>
<br>
<br>
<p>
  <a href="https://github.com/szpaczyna/rpi-k3s/actions/workflows/continuous-integration.yml">
    <img src="https://github.com/szpaczyna/rpi-k3s/actions/workflows/continuous-integration.yml/badge.svg" alt="Continuous Integration" />
  </a>
  <a href="https://github.com/szpaczyna/rpi-k3s/actions/workflows/release.yml">
    <img src="https://github.com/szpaczyna/rpi-k3s/actions/workflows/release.yml/badge.svg" alt="Release Please" />
  </a>
  <a href="https://buymeacoffee.com/shpaq">
    <img src="https://img.shields.io/badge/Buy%20Me%20a%20Coffee-shpaq-FFDD00?logo=buymeacoffee&logoColor=black" alt="Buy Me a Coffee" />
  </a>
</p>

<!--START_SECTION_PROFILE_VIEWS:readme-info-->

<!--END_SECTION_PROFILE_VIEWS:readme-info-->

* * *

## Cluster

| | |
|---|---|
| **K3s** | v1.37.1+k3s1 |
| **OS** | Ubuntu 24.04.4 LTS (arm64) |
| **Nodes** | 1 master + 3 workers |

* * *

## Workloads

### Helm Installed Apps

| App | Description |
|-----|-------------|
| [authelia](cluster/helm/authelia) | Authentication and SSO portal |
| [bitwarden](cluster/helm/bitwarden) | Password management (Vaultwarden) |
| [booklore](cluster/helm/booklore) | Book library management |
| [gitea](cluster/helm/gitea) | Self-hosted Git service |
| [homepage](cluster/helm/homepage) | Service dashboard at `homepage.lan.shpaq.org` |
| [media-stack](cluster/helm/media-stack) | Radarr, Sonarr, Lidarr, Prowlarr, Readarr, Bazarr, Transmission |
| [pihole](cluster/helm/pihole) | DNS ad-blocker |
| [shpaq-org](cluster/helm/shpaq-org) | Personal website |
| [speedtest](cluster/helm/speedtest) | Prometheus speedtest exporter |
| [whoops](cluster/helm/whoops) | Whoop fitness data dashboards |
| [apps-postgresql](cluster/helm/apps-postgresql) | PostgreSQL database (HA) |
| [media-postgresql](cluster/helm/media-postgresql) | PostgreSQL 17 for the *arr apps |

### Retired / Not Currently Deployed

Retired charts moved to the separate repository
[`k3s-old-stuff`](https://github.com/szpaczyna/k3s-old-stuff). `gentoo`
(distcc build node) was promoted back to an active chart.

### Monitoring & Observability

| App | Description |
|-----|-------------|
| [prometheus](cluster/helm/prometheus) | Monitoring and alerting |
| [grafana](cluster/helm/grafana) | Dashboards and visualization |
| [loki](cluster/helm/loki) | Log aggregation (+ Fluent Bit) |
| [x509-certificate-exporter](cluster/helm/x509-certificate-exporter) | TLS certificate expiry monitoring |
| [unifipoller](cluster/helm/unifipoller) | UniFi network metrics exporter |
| [version-checker](cluster/helm/version-checker) | Deployed image version monitoring |
| [dockerhub-exporter](cluster/helm/dockerhub-exporter) | Docker Hub repository metrics exporter |
| [pihole-exporter](cluster/helm/pihole-exporter) | Pi-hole v6 metrics exporter |

### System / Infrastructure

| Component | Description |
|-----------|-------------|
| [cert-manager](cluster/helm/cert-manager) | Automated Let's Encrypt certificates (ACME HTTP-01 via Gateway API) |
| [lan-cert](cluster/helm/lan-cert) | Let's Encrypt wildcard for `*.lan.shpaq.org` (lego, DNS-01 at dns.he.net) |
| [defaultbackend](cluster/helm/defaultbackend) | Catch-all backend for Traefik (bare-IP / unknown host) |
| [gentoo](cluster/helm/gentoo) | Gentoo distcc build node (cross-compiles on behalf of other hosts) |
| [metallb](cluster/helm/metallb) | Bare-metal load balancer (L2) |
| [middlewares](cluster/helm/middlewares) | Traefik middlewares (security chain, authelia) |
| [traefik](cluster/helm/traefik-external) | Ingress controller (Gateway API / HTTPRoute) |
| [traefik-internal](cluster/helm/traefik-internal) | Internal Traefik instance for the *.lan.shpaq.org LAN domain |
| [longhorn](cluster/helm/longhorn) | Distributed block storage |
| [local-path-provisioner](cluster/helm/local-path-provisioner) | Local HostPath storage provisioner |
| [system-upgrade-controller](cluster/helm/system-upgrade-controller) | Automated K3s upgrades |

* * *

## Repository Structure

```text
cluster/
  backup/        # Backup CronJobs and Velero config
  helm/          # Helm charts and deploy scripts
scripts/         # Deploy template and SOPS check helper
assets/          # Logos and images
.github/         # CI workflows (continuous-integration, release-please)
```

### Secrets

Sensitive values are SOPS-encrypted and live **next to each application** in
its own chart directory (e.g. `cluster/helm/<app>/*.enc.yaml`) rather than in
a central location. Each chart's `deploy` script decrypts and applies its own
secrets (`sops -d ./<file>.enc.yaml`) before running the Helm upgrade. To work
with a secret, decrypt/encrypt in place with `sops` inside that directory:

```bash
cd cluster/helm/<app>
sops ./<file>.enc.yaml        # edit
sops -d ./<file>.enc.yaml     # view without editing
```

* * *

## CI/CD

| Workflow | Purpose |
|----------|---------|
| [continuous-integration](.github/workflows/continuous-integration.yml) | YAML lint, Markdown lint, ShellCheck, Kubeconform, Kube-linter, Chart Testing |
| [release](.github/workflows/release.yml) | Release Please (automated versioning) |
| [readme_append](.github/workflows/readme_append.yml) | README metadata updates |

* * *

<!--START_SECTION_LINES_OF_CODE:readme-info-->

<!--END_SECTION_LINES_OF_CODE:readme-info-->

## :handshake: Thanks

A lot of inspiration for my cluster came from the people that have shared their
clusters over at [awesome-home-kubernetes].

[awesome-home-kubernetes]: https://github.com/k8s-at-home/awesome-home-kubernetes
