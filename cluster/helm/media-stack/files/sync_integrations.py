"""Reconcile Prowlarr's app connections and Bazarr's Sonarr/Radarr settings.

Prowlarr and Bazarr keep copies of the other apps' URLs and API keys in their
own databases, so they drift whenever a key changes. This script sets them
from the chart's values and the media-exporter Secret.

Environment:
  CONFIG          JSON: {"integrations": {...}, "apps": {"<app>": {"port": N}}}
  PROWLARR_API    Prowlarr base URL including UrlBase, e.g. http://prowlarr:9696/prowlarr
  BAZARR_API      Bazarr base URL including base_url, e.g. http://bazarr:6767/bazarr
  <APP>_APIKEY    API key of every app named in CONFIG
  WAIT_SECONDS    how long to wait for an API to answer (default 300)

Only the standard library is used, so the same file runs in python:alpine and
on a workstation. Keys are never printed.
"""

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

IMPLEMENTATIONS = {"sonarr": "Sonarr", "radarr": "Radarr", "lidarr": "Lidarr", "readarr": "Readarr"}


def key(app):
    value = os.environ.get(f"{app.upper()}_APIKEY", "")
    if not value:
        sys.exit(f"{app.upper()}_APIKEY is not set")
    return value


def request(method, url, api_key, body=None, form=None, header="X-Api-Key"):
    headers = {header: api_key, "Accept": "application/json"}
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
    elif form is not None:
        data = urllib.parse.urlencode(form).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = resp.read()
        return json.loads(raw) if raw.strip() else None


def wait_for(name, url, api_key, header="X-Api-Key"):
    deadline = time.monotonic() + int(os.environ.get("WAIT_SECONDS", "300"))
    while True:
        try:
            request("GET", url, api_key, header=header)
            return
        except urllib.error.HTTPError as exc:
            if exc.code in (401, 403):
                sys.exit(f"{name} rejected the API key ({exc.code})")
            last = exc
        except (urllib.error.URLError, ConnectionError, TimeoutError) as exc:
            last = exc
        if time.monotonic() > deadline:
            sys.exit(f"{name} did not answer at {url}: {last}")
        time.sleep(10)


def set_field(definition, name, value):
    for field in definition["fields"]:
        if field["name"] == name:
            field["value"] = value
            return
    sys.exit(f"{definition['implementation']} has no field {name}")


def save(impl, method, url, api_key, definition):
    # Prowlarr tests the app before saving; right after a rollout the app may
    # still be starting, which Prowlarr reports as a 400.
    deadline = time.monotonic() + int(os.environ.get("WAIT_SECONDS", "300"))
    while True:
        try:
            return request(method, url, api_key, body=definition)
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode(errors="replace")
            if exc.code != 400 or "cannot connect" not in detail or time.monotonic() > deadline:
                sys.exit(f"prowlarr: saving {impl} failed ({exc.code}): {detail[:500]}")
            print(f"prowlarr: {impl} not reachable yet, retrying")
            time.sleep(15)


def sync_prowlarr(cfg, apps, api):
    pk = key("prowlarr")
    wait_for("prowlarr", f"{api}/api/v1/system/status", pk)
    existing = {a["implementation"]: a for a in request("GET", f"{api}/api/v1/applications", pk)}
    schema = {s["implementation"]: s for s in request("GET", f"{api}/api/v1/applications/schema", pk)}

    for app, wanted in cfg["apps"].items():
        impl = IMPLEMENTATIONS[app]
        if app not in apps:
            sys.exit(f"{app} is listed under integrations.prowlarr.apps but not enabled in media")
        definition = existing.get(impl) or dict(schema[impl], name=impl)
        definition["syncLevel"] = cfg.get("syncLevel", "fullSync")
        set_field(definition, "prowlarrUrl", api_internal("prowlarr", apps))
        set_field(definition, "baseUrl", api_internal(app, apps))
        set_field(definition, "apiKey", key(app))
        for name, value in wanted.items():
            set_field(definition, name, value)

        if "id" in definition:
            save(impl, "PUT", f"{api}/api/v1/applications/{definition['id']}", pk, definition)
            print(f"prowlarr: updated {impl}")
        else:
            save(impl, "POST", f"{api}/api/v1/applications", pk, definition)
            print(f"prowlarr: added {impl}")

    results = request("POST", f"{api}/api/v1/applications/testall", pk, body={})
    failed = [r for r in results if not r.get("isValid")]
    for r in failed:
        print(f"prowlarr: application {r.get('id')} test failed: "
              + "; ".join(v.get("errorMessage", "") for v in r.get("validationFailures", [])))
    request("POST", f"{api}/api/v1/command", pk, body={"name": "ApplicationIndexerSync"})
    print("prowlarr: indexer sync started")
    return not failed


def sync_bazarr(cfg, apps, api):
    bk = key("bazarr")
    wait_for("bazarr", f"{api}/api/system/status", bk, header="X-API-KEY")
    form = {}
    for app in ("sonarr", "radarr"):
        if not cfg.get(app):
            continue
        form.update({
            f"settings-general-use_{app}": "true",
            f"settings-{app}-ip": app,
            f"settings-{app}-port": str(apps[app]["port"]),
            f"settings-{app}-base_url": f"/{app}",
            f"settings-{app}-ssl": "false",
            f"settings-{app}-apikey": key(app),
        })
    if form:
        request("POST", f"{api}/api/system/settings", bk, form=form, header="X-API-KEY")
        print("bazarr: updated " + ", ".join(a for a in ("sonarr", "radarr") if cfg.get(a)))
    return True


def api_internal(app, apps):
    return f"http://{app}:{apps[app]['port']}/{app}"


def main():
    try:
        run()
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode(errors="replace")[:500]
        sys.exit(f"{exc.url} -> {exc.code}: {detail}")


def run():
    config = json.loads(os.environ["CONFIG"])
    integrations = config["integrations"]
    apps = config["apps"]
    ok = True
    if integrations.get("prowlarr"):
        ok &= sync_prowlarr(integrations["prowlarr"], apps, os.environ["PROWLARR_API"].rstrip("/"))
    if integrations.get("bazarr"):
        ok &= sync_bazarr(integrations["bazarr"], apps, os.environ["BAZARR_API"].rstrip("/"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
