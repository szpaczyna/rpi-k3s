# Traefik (external)

Public ingress controller for the cluster. Replaces `ingress-nginx`
(retired by the Kubernetes project, best-effort maintenance only until
March 2026, no releases/patches afterwards).

Routes are configured via the **Kubernetes Gateway API** (`HTTPRoute`)
rather than the legacy `Ingress` resource. A single shared `Gateway`
(`traefik-gateway`, namespace `traefik`) terminates TLS for every
hostname served by the cluster; per-application charts only need to
declare an `HTTPRoute` (or, for upstream charts that support it natively,
set `route.main.enabled` / `httpRoute.enabled` / `httproute.enabled` in
`values.yaml`).

A second instance serves `*.home` on the LAN only, from the same namespace,
under [`../traefik-internal`](../traefik-internal). The two are kept apart by
an `ingress-role` label on their `GatewayClass`, which each chart's
`providers.kubernetesGateway.labelSelector` matches. That README covers the
constraints a shared namespace imposes.

## Topology

- **Deployment** with 2 replicas (scaled to 2-5 by HPA) and
  `topologySpreadConstraints` for HA across nodes, scoped by
  `app.kubernetes.io/instance` so the LAN instance's pods are not counted
  against this one's spread.
- **Service type `LoadBalancer`**, pinned to `10.0.0.40` via
  `service.spec.loadBalancerIP` — this is the same IP `ingress-nginx`
  used, transferred during cutover with zero DNS/router changes.
- Chart: `traefik/traefik` at the `VERSION` pinned in `deploy`, image
  pinned to `v3.7.15`. The image pin is deliberate and moves independently
  of the chart's `appVersion`.
- Dashboard served by the chart's dashboard IngressRoute on `websecure` at
  `https://traefik.lan.shpaq.org/dashboard/`, with the `wildcard-lan-tls`
  certificate. `websecure` on this instance is reachable from the internet, so
  the route carries `lan-only` (ipAllowList `10.0.0.0/24`) before `authelia`.
  Port `8080` is off the LoadBalancer; the ClusterIP Service
  `traefik-external-dashboard` carries it for the homepage widget.

## Gateway listeners

| Listener | Port | Protocol | Notes |
|---|---|---|---|
| `web` | 80 | HTTP | Serves HTTP traffic. HTTP→HTTPS redirect is applied **per-route** via the `security-chain` middleware (see below), not at entrypoint level — this allows ACME HTTP-01 challenges to succeed on port 80. |
| `websecure` | 443 | HTTPS | `certificateRefs` lists every TLS Secret in use; all secrets live in this namespace (`traefik`). `mode: Terminate`. `ratelimit-global` + `fail2ban` + `hsts` + `compress` are applied entrypoint-wide; `geoblock` is per-route (see below). |

TLS Secrets must live in the `traefik` namespace because Gateway listener
`certificateRefs` may only reference same-namespace Secrets — cross-namespace
references are deprecated in Gateway API (GEP-1748) and rejected by
cert-manager's gateway-shim regardless of `ReferenceGrant`s.

**Each application's chart provisions its own certificate**: own charts
render a `Certificate` resource into `traefik`
(`templates/certificate.yaml`, derived from their HTTPRoute hostname), and
the upstream charts (`grafana`, `authelia`) do the same via `extraObjects`.
Secrets follow the `<hostname with dots as dashes>-tls` convention
(e.g. `gitea.shpaq.org` → `gitea-shpaq-org-tls`). Deploying an app issues
and renews its certificate automatically — no central file to maintain.
The only manual step per new app is adding its secret name to
`gateway.listeners.websecure.certificateRefs` here (see below).

When enabling a currently-disabled app (prometheus, longhorn — see their
respective `values.yaml`), add its secret to
`gateway.listeners.websecure.certificateRefs` in `values.yaml`. Retired
retired apps (calibre, kanboard, nextcloud, ...) live in `~/git/k3s-old-stuff`
and must be moved back to `cluster/helm/` first.

## Security Middlewares

### Entrypoint-level (websecure only, all routes)

Applied via `ports.websecure.http.middlewares`:

1. **`ratelimit-global`** — per-source-IP throttle (`average: 100`, `burst:
   300`), returns `429` on bursts.
2. **`fail2ban`** (`tomMoulard/fail2ban` plugin) — bans source IPs after
   repeated failures (`findtime: 10m`, `maxretry: 5`, `bantime: 1h`,
   `statuscode: 400,401,403`). 404 does not count, so a page with missing
   assets or an app retrying an expired token does not ban a real user.
   Probes for root-level dotfiles (`/.env`, `/.git/`) and PHP paths
   (`/wp-login.php`, `/index.php`) match `urlregexps` in `block` mode, which
   bans the IP on the first request. The patterns are anchored at `/`, so
   Gitea paths such as `/user/repo.git` or `/user/repo/raw/.../.env.example`
   do not match. `10.0.0.0/8` is allowlisted, which
   exempts the LAN, the MetalLB pool and the k3s pod/service CIDRs.

### Per-route (security-chain, HTTPRoutes only)

Applied via `extensionRef` on each HTTPRoute rule. The `security-chain`
Chain middleware (one copy per namespace, rendered by
[`cluster/helm/middlewares`](../middlewares); the members live in `extraObjects`)
combines:

1. **`redirect-https`** — permanent redirect from HTTP to HTTPS.
2. **`geoblock`** — Poland-only allowlist (`allowedCountries: [PL]`,
   `defaultAllow: false`). Private/LAN traffic is always allowed via
   `allowPrivate: true`; everything else gets `418`.
3. **`hsts`** — `Strict-Transport-Security` header (`stsSeconds: 31536000`,
   `stsIncludeSubdomains: true`, `stsPreload: true`).
4. **`compress`** — Brotli/gzip response compression.
   `text/event-stream` is excluded (SSE needs raw stream).

`geoblock` is per-route (not entrypoint) because cert-manager's ACME
HTTP-01 solver creates its own HTTPRoute without the security chain —
entrypoint-level geoblock would block Let's Encrypt validation servers
(non-PL IPs) and prevent certificate issuance.

The `redirect-https` middleware is also per-route for the same reason:
ACME challenges need port 80 without a redirect.

Client IPs are reliable because the Service is `externalTrafficPolicy:
Local` — real source IPs reach Traefik instead of being SNATed.

The geoblock plugin reads an IP2Location LITE DB1 database. The path
Traefik gives plugin sources (`/plugins-storage/sources/gop-*/...`)
contains a random hash, so the `geodb` initContainer downloads the `.BIN`
file from the plugin's GitHub repo into a stable path (`/data/geodb/`).
Keep the download URL in `deployment.initContainers` in sync with
`experimental.plugins.geoblock.version` when bumping the plugin.

Not affected by the chain: ACME/Let's Encrypt HTTP-01 challenges (port 80,
`web` entrypoint), the in-cluster API (`traefik` entrypoint, port 8080) and
kubelet healthchecks.

## Adding a new application with TLS

Step-by-step guide for deploying a new app with HTTPS via the shared
Gateway.

### 1. Create the application namespace (if new)

```bash
kubectl create namespace <namespace> --dry-run=client -o yaml | kubectl apply -f -
```

### 2. Ship the Certificate with the chart

Own charts: add a `certificate.yaml` template rendering a `Certificate`
into `traefik`, derived from the app's hostname (see any existing chart,
e.g. `cluster/helm/bitwarden/templates/certificate.yaml`). Upstream charts:
add the same manifest via their `extraObjects` value (see
`grafana`/`authelia` `values*.yaml`). The secret must live in `traefik`
(see [Gateway listeners](#gateway-listeners)):

```yaml
apiVersion: cert-manager.io/v1
kind: Certificate
metadata:
  name: <app>-shpaq-org-tls
  namespace: traefik
spec:
  dnsNames:
    - <app>.shpaq.org
  issuerRef:
    group: cert-manager.io
    kind: ClusterIssuer
    name: letsencrypt-prod
  secretName: <app>-shpaq-org-tls
  usages:
    - digital signature
    - key encipherment
```

### 3. Add the TLS secret to the Gateway

Add the new secret to `gateway.listeners.websecure.certificateRefs` in
`values.yaml` (no `namespace:` field — same-namespace reference):

```yaml
certificateRefs:
  # ... existing entries ...
  - name: <app>-shpaq-org-tls
```

### 4. Create an HTTPRoute

The HTTPRoute must reference `traefik-gateway` and include the
`security-chain` middleware via `extensionRef` on every rule. If the app
needs Authelia authentication, also create a per-namespace `authelia`
middleware (see [Authelia forwardAuth](#authelia-forwardauth)):

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: <app>
  namespace: <namespace>
spec:
  parentRefs:
    - name: traefik-gateway
      namespace: traefik
      kind: Gateway
      sectionName: websecure
  hostnames:
    - "<app>.shpaq.org"
  rules:
    - matches:
        - path:
            type: PathPrefix
            value: /
      filters:
        - type: ExtensionRef
          extensionRef:
            group: traefik.io
            kind: Middleware
            name: security-chain
        - type: ExtensionRef
          extensionRef:
            group: traefik.io
            kind: Middleware
            name: <namespace>-authelia
      backendRefs:
        - name: <service-name>
          port: <port>
```

If the app also needs an HTTPRoute for a different hostname (e.g.
`auth.shpaq.org`), repeat the same pattern with a separate HTTPRoute.

For Helm charts, add `parentRefs` and `httpRoute` to `values.yaml`:

```yaml
httpRoute:
  enabled: true
  parentRefs:
    - name: traefik-gateway
      namespace: traefik
      kind: Gateway
      sectionName: websecure
```

### 5. Deploy

```bash
# Deploys the app (Service, Deployment, HTTPRoute) and applies the
# Certificate resources from certificates.yaml before the chart
bash deploy

# Verify
kubectl get gateway -n traefik traefik-gateway -o jsonpath='{.status.conditions[*].type}{"\n"}'
kubectl get httproute -n <namespace> <app> -o jsonpath='{.status.parents[*].conditions[*].type}{"\n"}'
kubectl get certificate -n traefik <app>-shpaq-org-tls
```

### Checklist

- [ ] Namespace exists
- [ ] `Certificate` shipped with the app's chart (renders into namespace `traefik`)
- [ ] TLS secret added to `gateway.listeners.websecure.certificateRefs` (no `namespace:` field)
- [ ] HTTPRoute with `security-chain` extensionRef on every rule
- [ ] HTTPRoute with `<namespace>-authelia` extensionRef (if auth needed)
- [ ] HTTPRoute `parentRefs` points to `traefik-gateway` in `traefik` namespace
- [ ] Redeploy traefik after changing `certificateRefs`
- [ ] Wait for certificate to be `Ready` before the Gateway can serve HTTPS

## Migration from ingress-nginx — annotation mapping

| nginx annotation | Gateway API / Traefik equivalent |
|---|---|
| `nginx.ingress.kubernetes.io/ssl-redirect: "true"` | Per-route, via `security-chain` middleware (contains `redirect-https`) |
| `ingressClassName: nginx` | `HTTPRoute.spec.parentRefs` → `traefik-gateway` |
| `nginx.ingress.kubernetes.io/auth-type: basic` + `auth-secret` | Traefik `Middleware` (`traefik.io/v1alpha1`) with `forwardAuth` pointing to Authelia, attached via `HTTPRoute` `filters[].extensionRef` (see [Authelia forwardAuth](#authelia-forwardauth) section) |
| `nginx.ingress.kubernetes.io/whitelist-source-range` | Traefik `Middleware` with `ipAllowList.sourceRange`, attached the same way |
| `nginx.ingress.kubernetes.io/app-root` | `HTTPRoute` rule with exact-match `/` and a `RequestRedirect` filter (`ReplaceFullPath`) |
| ExternalName Service backend | **Not supported** by Traefik's Gateway API provider (unlike its Ingress provider). Use a `ClusterIP` Service + manually managed `Endpoints` instead (see [`cluster/helm/pihole`](../pihole)). |

### Known gaps (not ported, accepted)

- **ModSecurity / OWASP CRS (WAF)** — no built-in equivalent in Traefik
  OSS; would require a third-party plugin.

None of these affect auth, redirect, or cert-issuance behavior — only
response compression and defense-in-depth headers.

## Catch-all subdomain redirect

A wildcard HTTPRoute (`*.shpaq.org`) in `extraObjects` redirects any
unrecognized subdomain to `https://shpaq.org` (302). Gateway API
matches by hostname specificity — explicit routes (e.g. `booklore.shpaq.org`)
always take priority over the wildcard.

There is deliberately no such catch-all for `*.lan.shpaq.org` on
`traefik-internal`: an unknown name there gets Traefik's default 404. Its only
wildcard route is the `*.home` redirect to `*.lan.shpaq.org`.

## Authelia forwardAuth

Services previously protected by `basicAuth` now use Authelia's
`forwardAuth` middleware. Each namespace that needs Authelia creates its
own middleware CRD (`<namespace>-authelia`) pointing to
`http://authelia.auth.svc.cluster.local/api/authz/forward-auth`.

The middleware is defined in each application's HTTPRoute template (not
Traefik's `extraObjects`) because Traefik's CRD provider can't resolve
middlewares across namespaces via `extensionRef`.

Pattern in HTTPRoute templates:

```yaml
# Per-namespace authelia middleware
apiVersion: traefik.io/v1alpha1
kind: Middleware
metadata:
  name: authelia
  namespace: {{ .Release.Namespace }}
spec:
  forwardAuth:
    address: "http://authelia.auth.svc.cluster.local/api/authz/forward-auth"
    trustForwardHeader: true
    authResponseHeaders:
      - Remote-User
      - Remote-Groups
      - Remote-Email
---
# HTTPRoute filter reference
- type: ExtensionRef
  extensionRef:
    group: traefik.io
    kind: Middleware
    name: {{ .Release.Namespace }}-authelia
```

## Gateway API CRDs

Traefik's Helm chart no longer bundles Gateway API CRDs (removed
upstream since chart v40.2.0). k3s v1.37 and later installs them through its
packaged `gateway-api-crd` chart (`kube-system`), so nothing in this repo
applies them.

## cert-manager integration

Both `letsencrypt-prod` and `letsencrypt-stage` `ClusterIssuer`s use the
`http01.gatewayHTTPRoute` solver (instead of `http01.ingress`), pointing
at `traefik-gateway` in the `traefik` namespace. See
[`cluster/helm/cert-manager`](../cert-manager).

Certificate resources are shipped **with each application's chart**, not
managed centrally or via Gateway annotations. Every chart renders its own
`Certificate` (own charts: `templates/certificate.yaml`; upstream
`grafana`/`authelia`: `extraObjects`) into the `traefik` namespace, named
after the hostname (`<hostname with dots as dashes>-tls`). Two reasons for
this layout:

1. The Gateway's `websecure` listener uses `hostname: ""`, which prevents
   cert-manager's gateway-shim from auto-determining hostnames.
2. Listener `certificateRefs` may only reference same-namespace Secrets:
   cross-namespace references are deprecated in Gateway API (GEP-1748) and
   rejected by cert-manager's gateway-shim with `BadConfig`
   ("Skipped a listener block") events regardless of `ReferenceGrant`s.

The Gateway therefore carries **no** `cert-manager.io/*` annotation — the
shim must not process it — and only the secret-name list in
`gateway.listeners.websecure.certificateRefs` is maintained here.
