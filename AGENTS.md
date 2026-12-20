Infrastructure-as-code for a Raspberry Pi k3s homelab. Treat it as a Kubernetes, Helm, YAML, shell, and Ansible repository first.

## Scope and priorities

- Prefer the smallest change that satisfies the request.
- Follow the structure and conventions of the target directory.
- Do not introduce new tooling, frameworks, directory layouts, or naming schemes unless asked.
- Do not refactor unrelated files during a localized infrastructure change.

## Repository layout

- `cluster/helm/<app>`: one directory per component, with values, a `deploy` script, and SOPS-encrypted secrets. A directory without `Chart.yaml` wraps an upstream chart, and its `deploy` script holds the pinned `VERSION`. The component list and deploy order are in `Makefile`.
- `cluster/backup`: backup CronJobs and related config.
- `scripts`: `deploy_template.sh` (template for chart `deploy` scripts) and `sops-check.sh`.
- `provision/ansible`: node provisioning and cluster bootstrap. It holds the only Python in the repo.
- `docs`: GitHub Pages site. `assets`: logos and images.
- `.github`: workflows, CI config (`ct.yaml`, `.yamllint.config.yaml`, `.kube-linter.yaml`, `ci-stub-values/`, `ci-fixtures/`), and `renovate.json5`.
- `release-please-config.json`, `.release-please-manifest.json`, `package.json`, `package-lock.json`: Release Please state. `CHANGELOG.md` is generated.
- `WiP/` is local and gitignored. Do not read or edit it.

## Commands to prefer

- `make help` lists targets and components. `make yamllint` and `make jsonlint` lint locally.
- `pre-commit run --all-files` (or a named hook) runs yamllint, shellcheck, detect-secrets, the SOPS check, and ansible-lint.
- `helm lint <chart-dir>` and `helm template <release-name> <chart-dir>` validate chart changes without touching the cluster.
- `scripts/sops-check.sh <files>` confirms `.enc.*` files are encrypted.
- `ansible-lint --profile production .` runs from `provision/ansible`.
- `make helm-update` refreshes local Helm repository indexes.
- Ask before `make <component>`, `make all`, `make backup`, or a chart `deploy` script. They change the live cluster. Ask before `kubectl`, `helm install` or `upgrade`, and `ansible-playbook` runs as well.
- Do not rely on `npm` scripts. `package.json` only feeds Release Please.

## CI and validation rules

- `.github/workflows/continuous-integration.yml` is the source of truth for validation. It runs on pull requests, pushes to `main`, and manual dispatch.
- Jobs: YAML Lint, Markdown Lint, ShellCheck, Kubeconform (renders local charts with `helm template`), Kube Linter, and Chart Testing (`ct lint`, then `helm install` on a kind cluster on an arm64 runner).
- Markdown Lint and Kube Linter are informational (`continue-on-error`). Some kube-linter findings are excluded on purpose; do not "fix" them unless asked.
- `ansible-lint` runs through pre-commit only, not in CI.
- Chart Testing fails when files in a chart change without a higher `version` in its `Chart.yaml`. `*.md`, `deploy`, and `decrypt` are exempt, and `renovate/` branches skip the check.
- Charts that keep secrets in `values.enc.yaml` render in CI from `values-public.yaml` plus a placeholder file in `.github/ci-stub-values/<chart>.yaml`. When a chart needs a new key that only `values.enc.yaml` provides, add a placeholder to the stub.
- Keep existing yamllint ignores and conventions. Do not normalize unrelated YAML.
- Do not change workflows or linter configs unless the task is about CI or linting. When a workflow is added, renamed, or removed, update the CI/CD table in `README.md`.
- Do not edit text between the `<!--START_SECTION_...-->` and `<!--END_SECTION_...-->` markers in `README.md`. The Readme append workflow writes it.
- Say plainly when validation cannot run locally because secrets, tools, or cluster access are missing.

## Release and commits

- Release Please (`.github/workflows/release.yml`, on push to `main`) reads Conventional Commits and keeps a `chore(main): release X` pull request open. `feat:` raises the minor version and `fix:` the patch version. `chore:`, `ci:`, `docs:`, and `refactor:` appear in the changelog.
- Renovate titles dependency updates `fix(deps): ...` and labels them `dependencies` and `patch`, so they release as patch versions.
- Do not edit `CHANGELOG.md`, `.release-please-manifest.json`, or the `version` in `package.json` by hand.
- Ask before committing, and show the commit message first. Do not add AI attribution (for example `Co-Authored-By`) to commits, PRs, or messages.
- Do not stash, reset, or overwrite unrelated local changes; ask how to preserve them.

## Secrets rules

- Do not expose secrets or write them in plaintext.
- Treat `*secret.yaml` and `*.enc.*` (including `*.enc.yaml`, `*.enc.sql`, `*.enc.sh`) as sensitive. They are SOPS ciphertext: do not reformat, lint, or edit them as plain text.
- Keep the existing secret workflow: secrets live next to each chart, and the chart's `deploy` script decrypts and applies them. Do not move values between `values.yaml`, `values-public.yaml`, `values.enc.yaml`, and templates unless asked.
- Do not copy secret values into public values files, templates, README files, comments, or examples.
- Do not regenerate `.secrets.baseline` unless asked.
- If a change depends on secret content you cannot read, state the limitation instead of inventing values.

## YAML and manifest rules

- Keep the existing style, key order, and 2-space indentation. Avoid formatting churn in unrelated keys or files.
- Prefer consistency with neighboring manifests over generic Kubernetes advice.
- Do not add labels, annotations, probes, affinities, security settings, or resource limits unless the task needs them or the neighboring manifests have them.
- Do not remove existing fields unless the change requires it.

## Helm rules

- Keep chart structure, values names, helper names, and template layout.
- Prefer simple templates over complex conditionals or indirection.
- Some charts have no `values.yaml` on purpose. Do not add one to satisfy tooling.
- When changing a chart, follow the patterns of that chart, not those of other charts.
- Chart `deploy` scripts follow `scripts/deploy_template.sh`: keep `set -euo pipefail`, the `HELM_ARGS` array, and namespace creation before Helm runs. Deploys do not refresh repo indexes, so run `make helm-update` after changing a version pin.
- The `whoops` and `speedtest` charts pull images built in the `szpaczyna/whoops` and `szpaczyna/speedtest-exporter` repositories. Change only the image tag here.

## Shell rules

- Keep shell changes minimal and in the existing script style. Use portable patterns unless a script already relies on bash features.
- Quote explicitly, and avoid risky command substitution or broad globbing changes.
- Do not rewrite shell scripts in another language.
- ShellCheck skips `*.enc.*` and the vendored `provision/ansible/roles/dotfiles/files/zsh-plugins/`.

## Ansible rules

- Provisioning lives under `provision/ansible`. Respect `.ansible-lint` and the existing role structure.
- Do not add roles or change inventory handling unless asked.

## What to avoid

- Do not mass-reformat YAML or make opportunistic "best practice" changes across manifests.
- Do not assume the cluster, secrets, or external services are available for validation.
- Inspect nearby files first and copy the local pattern. When in doubt, keep the existing approach.
