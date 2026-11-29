#!/usr/bin/env bash
# Ad-hoc run of the integrations sync that the chart's post-upgrade hook does:
# Prowlarr app connections and Bazarr's Sonarr/Radarr settings from values.yaml
# and the media-exporter Secret, through port-forwards. Keys are never printed.
set -euo pipefail

cd "$(dirname "$0")"
NAMESPACE="${NAMESPACE:-media}"

for cmd in kubectl yq jq python3; do
  command -v "${cmd}" >/dev/null || { echo "Missing required command: ${cmd}" >&2; exit 1; }
done

CONFIG="$(yq -o json -I0 '{
  "integrations": (.integrations | del(.enabled) | del(.image)),
  "apps": (.media | with_entries(select(.value.enable)) | map_values({"port": .service.port}))
}' values.yaml)"
export CONFIG

pids=()
cleanup() { kill "${pids[@]}" 2>/dev/null || true; }
trap cleanup EXIT

forward() {
  local app="$1" local_port="$2" port
  port="$(yq ".media.${app}.service.port" values.yaml)"
  kubectl -n "${NAMESPACE}" port-forward "deploy/${app}" "${local_port}:${port}" >/dev/null 2>&1 &
  pids+=("$!")
}
forward prowlarr 19696
forward bazarr 16767
export PROWLARR_API="http://127.0.0.1:19696/prowlarr"
export BAZARR_API="http://127.0.0.1:16767/bazarr"
sleep 3

secret="$(kubectl -n "${NAMESPACE}" get secret media-exporter -o json)"
for app in $(yq '.media | with_entries(select(.value.enable)) | keys | .[]' values.yaml); do
  var="$(printf %s "${app}" | tr '[:lower:]' '[:upper:]')_APIKEY"
  export "${var}=$(jq -r --arg k "${var}" '.data[$k] // empty | @base64d' <<<"${secret}")"
done
unset secret

python3 files/sync_integrations.py
