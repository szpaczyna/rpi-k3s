# Longhorn

Distributed block storage for the cluster, deployed with the upstream chart
`longhorn/longhorn` (`1.12.1`) from `https://charts.longhorn.io`.

## Files

| File | Description |
|---|---|
| `values.yaml` | Chart values, including `storageNodes.exclude` and `defaultSettings` |
| `deploy` | Deploy script (repo, auth Secret, helm install, node scheduling patch). Takes an optional chart version argument |
| `auth.enc.yaml` | Longhorn UI basic-auth Secret. SOPS encrypted |
| `decrypt` | Writes the decrypted auth Secret to `longhorn-auth.yaml` in the current directory |

## Architecture

- **Chart version**: `VERSION="1.12.1"` in `deploy` pins the chart. An argument
  overrides it for one run: `./deploy 1.12.2`.
- **Control-plane node**: `rpi-k3s-master-00` is listed under
  `storageNodes.exclude`. The chart cannot set `allowScheduling` per node, so
  `deploy` patches the `nodes.longhorn.io` CR after the install.
- **Auth**: the UI sits behind the `authelia` forwardAuth Middleware. The
  chart's `httproute` template has no filters hook, so `httproute.enabled` is
  false and the route lives in `extraObjects`, reading its hostname and parent
  from the `httproute` block. No object references the `longhorn-auth` basic-auth
  Secret from `auth.enc.yaml`.

## Deployment

    cd cluster/helm/longhorn
    ./deploy            # installs the VERSION pinned in deploy
    ./deploy 1.12.2     # installs a different chart version for this run

The script:
1. Resolves the chart version from the argument or the `VERSION` pin
2. Adds the `longhorn` Helm repo only if it is not configured. It does not run
   `helm repo update`.
3. Applies `auth.enc.yaml` (via `sops -d`) into `longhorn-system`, before Helm runs
4. Runs `helm upgrade --install` with `values.yaml` and `--version`
5. Patches `spec.allowScheduling: false` on each node in `storageNodes.exclude`

Step 5 is idempotent. It pins the field on each run.

To change the pinned version, edit `VERSION` in `deploy`, run `make helm-update`
from the repository root, then run `./deploy`.

## Uninstall

Follow the upstream procedure: <https://longhorn.io/docs/1.12.0/deploy/uninstall/>.

    kubectl -n longhorn-system patch -p '{"value": "true"}' --type=merge lhs deleting-confirmation-flag
    # delete the workloads, PVCs and StorageClasses that use Longhorn volumes first
    helm uninstall longhorn -n longhorn-system

Volume data under `/k3s/storage` on each node stays until removed by hand.
`auth.enc.yaml` is applied by `deploy`, outside Helm, and stays in the namespace.

## Secrets

`auth.enc.yaml` is SOPS encrypted. To edit:

    sops ./auth.enc.yaml

`decrypt` writes plaintext to `longhorn-auth.yaml` in the working directory.
Delete that file after use.

## Verification

    kubectl -n longhorn-system get pods
    kubectl -n longhorn-system get nodes.longhorn.io \
      -o custom-columns=NAME:.metadata.name,ALLOW:.spec.allowScheduling
    helm list -n longhorn-system

Check that:
- all pods in `longhorn-system` are `Running` or `Completed`
- `rpi-k3s-master-00` shows `ALLOW` `false`
- other nodes show `ALLOW` `true`
- `helm list` shows `longhorn` at chart `longhorn-1.12.1`
