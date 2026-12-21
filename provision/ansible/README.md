# Ansible Provisioning

Ansible playbooks and roles that provision the Raspberry Pi hosts: the k3s
cluster (master + workers) and the Pi-hole box. Everything here is meant to
be re-run safely (idempotent tasks), not just for first-time setup.

## Quick start

```bash
# From provision/ansible/, with a venv active and dependencies installed
# (see Requirements below):

# Base OS setup (system role + dotfiles) on the k3s cluster
ansible-playbook playbooks/base_setup.yml

# Base OS setup on the Pi-hole host
ansible-playbook playbooks/pihole_setup.yml

# Install k3s (server + agents) and fetch kubeconfig to ~/.kube/config-k3s
ansible-playbook playbooks/kubernetes/k3s-install.yml

# View/edit the encrypted inventory
sops -d inventory.enc.yaml      # view only
sops inventory.enc.yaml         # edit (re-encrypts on save)

# Opt-in full apt upgrade (not part of base_setup.yml)
ansible-playbook playbooks/apt.yaml
```

## Requirements

- `ansible-core`, `ansible-lint` and `PyYAML` are pinned in `requirements.txt`.
  PyYAML is what `inventory_transform.py` imports; it is listed explicitly
  because `ansible-lint` would otherwise pull it in only transitively, and
  the inventory would break again if that dependency disappeared.
- Ansible Galaxy collections (`ansible.posix`, `community.general`,
  `community.sops`) are pinned in `requirements.yml`. `community.general`
  supplies `portage`, `modprobe` and `timezone`; `ansible.posix` supplies
  `sysctl` and the `profile_tasks` callback; `community.sops` decrypts the
  `*.enc.sops.yml` group vars. Nothing else is imported, so nothing else is
  pinned.
- `sops` CLI installed locally, with the private half of the PGP key in the
  local keyring — needed to decrypt the inventory and any SOPS-encrypted
  `group_vars`. The recipient comes from the keyring, since the repo carries no
  `.sops.yaml`.

`setup-venv.sh` installs into whatever virtualenv is active, so it works with
the `autoswitch_virtualenv` zsh plugin as well as a manual activation:

```bash
. .venv/bin/activate   # or cd in and let autoswitch handle it
./setup-venv.sh
```

## Inventory (SOPS-encrypted)

The inventory isn't a plain `inventory.ini`/`.yml` file. It's fully
SOPS-encrypted so the file is safe to commit without exposing the home
network's IP topology:

- `inventory.enc.yaml` — the whole YAML tree (`all.children.{k3s_cluster,
  pihole}` etc., each group with `hosts:` and `ansible_host:`) encrypted at
  rest with `sops`.
- `inventory.sh` — the executable dynamic inventory script Ansible actually
  calls (set via `ansible.cfg`'s `inventory = ./inventory.sh`). It decrypts
  `inventory.enc.yaml` with `sops --decrypt` and pipes the result into
  `inventory_transform.py`.
- `inventory_transform.py` — flattens the nested `children`/`hosts` YAML tree
  into the flat JSON schema (`{"group": {"hosts": [...], "children": [...]}
  , "_meta": {"hostvars": {...}}}`) that ansible-core expects from an
  executable inventory script.

To edit hosts/groups:

```bash
sops inventory.enc.yaml      # opens decrypted content in $EDITOR, re-encrypts on save
sops -d inventory.enc.yaml   # decrypt to stdout only, no edit
```

## SOPS secrets in group_vars

`group_vars/k3s_cluster/registries.enc.sops.yml` holds the Docker registry
credentials (`k3s_registries_docker_io_username`/`_password`) used to render
`/etc/rancher/k3s/registries.yaml` on every cluster node (role `k3s`, task
`registries.yml`). Unlike the inventory above, this file is decrypted
automatically by the `community.sops` vars plugin (enabled through
`vars_plugins_enabled` in `ansible.cfg`). Leave the plugin's stage at its
default: with `vars_stage = inventory`, the raw ciphertext that
`host_group_vars` loads from the same file at task time wins over the
decrypted values. The plugin only loads files ending in `.sops.yml`,
`.sops.yaml` or `.sops.json`, hence the `.enc.sops.yml` name: `.enc.` keeps
it under the repo's `ensure-sops` pre-commit check.

To edit:

```bash
sops group_vars/k3s_cluster/registries.enc.sops.yml
```

`group_vars/all/sshd.enc.sops.yml` follows the same pattern and holds the two
values that name this fleet's networks (see [`sshd`](#sshd)):
`sshd_password_allowed_cidrs`, who may log in as root with a password, and
`sshd_fail2ban_ignoreip_host`, the ranges fail2ban must never ban. Both name the
home subnet, and the second also a public IP, so they are the same kind of secret
as the inventory: network topology. They share one file on purpose, because a
subnet change should be one edit rather than two lists that can drift apart.
The MaxMind credentials for the country allowlist
(`sshd_geofilter_maxmind_account_id`, `sshd_geofilter_maxmind_license_key`) live
in the same file.

The non-secret fail2ban switch stays in plaintext in
`group_vars/pihole/sshd.yml`, so toggling it does not require the PGP key. A
change of ISP means editing this file and re-running the role:

```bash
sops group_vars/all/sshd.enc.sops.yml
```

## Roles

| Role | Applies to | What it does |
|------|------------|---------------|
| `system` | `k3s_cluster`, `pihole` | Base OS config: kernel modules (`br_netfilter`/`overlay`/`rbd` for k3s), smartd, inotify limits, locale/timezone, network sysctl for the container runtime, apt packages (`system_apt_install_packages` in `defaults/main.yml`), unattended-upgrades, chrony, `/etc/hosts` generated from the `k3s_cluster` and `pihole` inventory groups (template `templates/hosts.j2`), sysctl `99-local`, auditd rules, kernel module hardening, journald config, and zram swap. |
| `apt_upgrade` | opt-in only | Full `apt upgrade: full` + autoremove/autoclean. Only `playbooks/apt.yaml` includes it, see [apt_upgrade](#apt_upgrade-opt-in) below. |
| `k3s` | `k3s_cluster` | Installs k3s via the upstream `install.sh` script pinned to the k3s release tag (server on `k3s_master`, agent on `k3s_worker`), and renders `/etc/rancher/k3s/registries.yaml` from the SOPS secret above. |
| `pihole` | `pihole` | Manages only the Pi-hole v6 config *deviations* from default (via `pihole-FTL --config`), plus adlists in `gravity.db`. |
| `gentoo_portage` | `gentoo` | Portage config for Gentoo hosts: `make.conf`, `package.use`, `package.accept_keywords/old`, `package.mask`. |
| `gentoo_wifi` | `gentoo` | `/etc/modprobe.d/brcmfmac.conf` with `feature_disable=0x82000`: without it the Pi 3B+ firmware never finishes the WPA2 handshake and `wlan0` stays inactive. Takes effect after a reboot or a `brcmfmac` reload. |
| `dotfiles` | `k3s_cluster`, `pihole`, `gentoo` | Shared shell/editor setup: zsh (zshrc + plugins), tmux, fastfetch, neovim. |
| `sshd` | `k3s_cluster`, `pihole`, `gentoo`, `standalone` | One managed `/etc/ssh/sshd_config` for both distros (publickey-only, root password from the LAN), plus fail2ban jails on the internet-facing host. |
| `fail2ban_exporter` | `pihole` | fail2ban Prometheus exporter as a systemd service, scraped by the `fail2ban` job in the Prometheus chart. |

### `system`

Each task file in `roles/system/tasks/main.yml` is included under its own
tag:

| Tag | File | Purpose |
|-----|------|---------|
| `kernel` | `kernel.yml` | Kernel modules needed by k3s/containerd |
| `initramfs` | `initramfs.yml` | Boot payload size for the 256 MiB boot partition (see below) |
| `disks` | `disks.yml` | smartd disk monitoring |
| `locale` | `locale.yml` | Locale and timezone |
| `network` | `network.yml` | Network sysctl for the CRI |
| `packages` | `packages.yml` | Apt packages (install list) |
| `unattended-upgrades` | `unattended-upgrades.yml` | Unattended security upgrades |
| `chrony` | `chrony.yml` | NTP via chrony |
| `hosts` | `hosts.yml` | Static `/etc/hosts` (see below) |
| `sysctl` | `sysctl.yml` | `99-local.conf` sysctl overrides |
| `auditd` | `auditd.yml` | auditd rules (`files/auditd/*.rules`) |
| `hardening` | `hardening.yml` | Kernel module hardening |
| `journald` | `journald.yml` | journald config |
| `zram` | `zram.yml` | zram swap, via `StuartIanNaylor/zram-swap-config` |

The static `/etc/hosts` exists because k3s nodes join each other by DNS name
(`rpi-k3s-master-00`, not IP — see `roles/k3s/tasks/agent.yml`), and Pi-hole
itself doesn't use its own DNS for name resolution on the host it runs on.

Zram swap runs on every host, but `swappiness` differs by role: `0` on
`k3s_master`, `10` elsewhere, enforced via `expected_swappiness` in
`tasks/zram.yml` (the zram service starts after `systemd-sysctl`, so it has
the final say over the value).

### `initramfs`

The boot partition is 256 MiB and `piboot-try` stages a second full copy of the
boot payload into `new/` on every `flash-kernel` run, so the payload has to fit
twice over, on top of the bootloader files in the partition root. Ubuntu's
default `MODULES=most` initramfs is 84 MiB, which does not: every package
install that triggers `update-initramfs` dies with ENOSPC inside
`cp`, which fails the postinst of `initramfs-tools` and `piboot-try`, and
takes `unattended-upgrades` down with it.

The role sets `MODULES=dep` via `conf.d/99-boot-partition.conf`, keeps an
explicit module list in `/etc/initramfs-tools/modules` (`system_initramfs_modules`
plus per-host extras from `system_initramfs_extra_modules_by_host`), and installs
a pruning hook. Together that takes the initramfs from 84 MiB to 33 MiB, which
leaves about 44 MiB of headroom on the partition.

Anything left out of the initramfs is still loadable from `/lib/modules` once
the root filesystem is mounted, so the list only has to cover what is needed
before that point.

Two opt-in steps, both off by default:

```bash
# Rebuild a scratch image and check it against the partition budget
ansible-playbook playbooks/base_setup.yml --tags system,initramfs \
  -e system_initramfs_check=true

# Retry dpkg --configure -a and rebuild the payload for real
ansible-playbook playbooks/base_setup.yml --tags system,initramfs \
  -e system_initramfs_rebuild=true
```

The check builds into a scratch directory and asserts three things: every
configured module is in the image, there are no dangling symlinks (a pruning
hook that removes a symlink target looks fine to `lsinitramfs` and only fails
later in a boot script), and the staged peak fits 90% of the partition.

### `apt_upgrade` (opt-in)

Deliberately **not** wired into `base_setup.yml` or `pihole_setup.yml`.
Run it through its own playbook when you want a one-off full upgrade outside
routine provisioning:

```bash
ansible-playbook playbooks/apt.yaml
```

### `k3s`

Replaces the previous dependency on the `xanmanning.k3s` Galaxy role (no
longer in `requirements.yml`) with a thin role that calls the upstream
`install.sh` installer directly, fetched from the k3s release tag on
`raw.githubusercontent.com`:

- **Server** (`tasks/server.yml`, hosts in `k3s_master`): installs with
  `INSTALL_K3S_EXEC` matching flannel vxlan backend, `traefik`/`servicelb`/
  `local-path` disabled, `--write-kubeconfig-mode 644`, data dir `/k3s`
  (`k3s_server_exec_args` / `k3s_data_dir` in `defaults/main.yml`). After
  install it starts the server and waits for the join token in
  `{{ k3s_data_dir }}/server/token`. The installer runs with
  `INSTALL_K3S_SKIP_START=true`, so the first start already reads
  `config.yaml`.
- **Agent** (`tasks/agent.yml`, hosts in `k3s_worker`): joins the master by
  DNS name (`https://rpi-k3s-master-00:6443`, from
  `hostvars[groups['k3s_master'][0]].inventory_hostname`). The agent reads
  the join token and the running `k3s --version` from the master itself
  (`delegate_to`), so the master play does not have to run first and a new
  agent never comes up at a different version than the cluster, even after
  the system-upgrade-controller plan has moved past `k3s_version`. The
  installer runs with `INSTALL_K3S_SKIP_START=true`, so `config.yaml` and
  `net-conf.json` are in place before the agent first starts. The DNS join
  relies on `/etc/hosts` from the `system` role, which lists every
  `k3s_cluster` and `pihole` host from the inventory.
- **Role label** (`tasks/label.yml`, called from `k3s-install.yml` after the
  restart): sets `kubernetes.io/role=master|worker` through `k3s kubectl
  label` on the master. The charts select on it, and the kubelet refuses
  `kubernetes.io/*` labels in `--node-labels`, so it cannot go into
  `config.yaml`.
- **Registries** (`tasks/registries.yml`): always runs, before the
  server/agent install because k3s reads the file only at startup. Renders
  `/etc/rancher/k3s/registries.yaml` from `templates/registries.yaml.j2`
  using the credentials in `group_vars/k3s_cluster/registries.enc.sops.yml`
  (see [SOPS secrets](#sops-secrets-in-group_vars) above), and restarts
  `k3s`/`k3s-agent` through the `Restart k3s` handler when the file changes.

### `pihole`

Manages only the config keys that deviate from Pi-hole v6 defaults via
`pihole-FTL --config <dotted.key> <value>` — not the whole `pihole.toml`,
since FTL regenerates that file (with comments) on every upgrade and a full
template would drift. Each `tasks/*.yml` file (`dns-config.yml`,
`database-config.yml`, `webserver-config.yml`) first reads the current value
and only writes when it differs from the desired one in
`defaults/main.yml`.

Adlists are managed separately in `tasks/adlists.yml` via `sqlite3` upserts
into `gravity.db` (`pihole-FTL` has no idempotent "add adlist" subcommand in
v6), with the `Reload pihole gravity` handler (`pihole -g`) firing only when
an adlist actually changed.

### `gentoo_portage`

Manages Portage config on the Gentoo hosts (`make.conf`, `package.use/`,
`package.accept_keywords/old/`, `package.mask/`), each driven by a list in
`defaults/main.yml` (`gentoo_portage_package_use`,
`gentoo_portage_package_accept_keywords`) and copied from the matching
`files/` subdirectory. `package.accept_keywords` entries live under an
`old/` subdirectory, keeping them visually separate from any current
keyword unmasks that might get added later.

### `sshd`

Runs on every host group (`k3s_cluster`, `pihole`, `gentoo`, `standalone`) and
replaces both hand-maintained configs that used to live per distro. The policy is
publickey-only everywhere, with one exception:

```
Match Address <cidr> User root
    PermitRootLogin yes
    PasswordAuthentication yes
    AuthenticationMethods any
```

A port-forwarded public session arrives with the client's real source address, so
it never matches and root falls back to publickey. `KbdInteractiveAuthentication`
stays off, otherwise PAM keyboard-interactive routes around
`PasswordAuthentication`.

`sshd_password_allowed_cidrs` defaults to an empty list and comes from the
SOPS-encrypted `group_vars/all/sshd.enc.sops.yml`. It lives there because it
decides who gets password access to root, which is the most sensitive line in
the whole config, and because the CIDR is network topology. Empty is the safe
direction: a host without that file renders no `Match` block at all and stays
publickey-only.

Two distro differences are variables rather than separate templates:
`sshd_sftp_subsystem_path` (`/usr/lib/openssh/sftp-server` vs
`/usr/lib64/misc/sftp-server`) and `sshd_service_name` (`ssh` vs `sshd`).

Algorithms are pinned instead of left at the stock defaults, which also offer
`ecdh-sha2-nistp*` key exchange, CTR ciphers (and with them SHA-1 MACs),
RSA/ECDSA host keys and `rsa-sha2-*` user keys. The pinned lists are
`sshd_kex_algorithms` (post-quantum `mlkem768x25519-sha256` first),
`sshd_ciphers` (AEAD only, so MACs are never negotiated), `sshd_host_keys` (only
the listed files load, so RSA and ECDSA host keys are never offered) and
`sshd_pubkey_accepted_algorithms` (Ed25519, which covers the machine automation
keys, plus `sk-ssh-ed25519` for a FIDO2 hardware key). The Gentoo hosts, the
only ones with an `ssh_host_mldsa44_ed25519` key, add it through
`group_vars/gentoo/sshd.yml`.

`DisableForwarding yes` turns off agent, TCP, Unix socket and X11 forwarding,
and `AllowUsers root` limits SSH logins to the one account Ansible and the
operator use.

`tasks/sshd.yml` renders `/etc/ssh/sshd_config` with `validate: /usr/sbin/sshd -t
-f %s`, so a config sshd cannot parse is never installed. The handler reloads
rather than restarts, and the role never touches host keys. It uses the `service`
module, not `systemd`, because the Gentoo hosts run OpenRC.

`tasks/host_cert.yml` signs each host's Ed25519 key with the CA in
`roles/sshd/files/` (`ssh_host_ca.pub`, private key in `ssh_host_ca.enc.json`)
and installs `/etc/ssh/ssh_host_ed25519_key-cert.pub`. Principals are the short
name, the `lan.shpaq.org` FQDN and `ansible_host`; certificates do not expire.
The role re-signs only when the certificate is missing or no longer matches the
host key, the CA or the principals, so a reinstalled host gets a new one on its
first run. The CA key is decrypted into a throwaway `ssh-agent` on the
controller and never written to disk. Clients trust the CA through an
`@cert-authority` line in `~/.ssh/known_hosts_ca` from the dotfiles repo.

Tag `sshd` runs the whole role on a host: fail2ban is gated by
`sshd_fail2ban_enabled`, not by a second tag, since a separate
`sshd-fail2ban` tag would make `--tags sshd` skip it silently. Inner tasks carry
the tag explicitly, because a tag on `include_tasks` does not reach them.

One file, not a drop-in. The shipped configs disagree on whether
`sshd_config.d/` is read at all (Ubuntu comments the `Include` out, Gentoo ships
none), and first-obtained-value-wins means the stock `50-cloud-init.conf` would
beat any drop-in added here. Having no `Include` line makes that directory inert
by construction, so a `50-cloud-init.conf` that cloud-init recreates cannot
re-enable password auth; the role deletes it anyway to keep `sshd -T`
explainable.

#### fail2ban

Off by default (`sshd_fail2ban_enabled`), enabled only for `pihole` via
`group_vars/pihole/sshd.yml` — the internet-facing host. Debian family only, and
`tasks/fail2ban.yml` asserts that before writing anything, because the jails
hardcode Debian-style log paths. The role ships no Portage install path for
fail2ban, because nothing enables it off `pihole`.

Jails: `sshd`, `sshd-slow` and `recidive` (3 bans in a day -> a week), with
`bantime.increment` so repeat offenders get 2h, 4h, 8h instead of a flat 60m.
`banaction = nftables` is stated in `jail.local` rather than inherited, because
`jail.d/defaults-debian.conf` moves between fail2ban releases while the host
bans over nftables. The backend is `auto`, stated explicitly to override the
`systemd` that `defaults-debian.conf` sets for sshd: reading rsyslog's files
beats the journald backend here because the `system` role sets
`Storage=volatile`, which would empty the journal after every reboot and take
the `recidive` history with it. The role checks both log files exist before
templating, since a jail pointing at a missing log starts, matches nothing, and
still reports itself healthy.

`fail2ban-client -t` only parses the files: an unusable `backend` or a broken
action passes it and still leaves the daemon dead on startup. The role therefore
flushes handlers and then runs `fail2ban-client status` against the live server,
which is the check that catches it.

`ignoreip` combines loopback from `defaults/main.yml` with the house LAN and the
operator's public IP from the SOPS-encrypted `group_vars/all/sshd.enc.sops.yml`
(see [SOPS secrets](#sops-secrets-in-group_vars)).

The `sshd` jail runs in `aggressive` mode (`sshd_fail2ban_mode`). `normal` mode
ignores `Connection closed by authenticating user ...` and
`Disconnected from ... [preauth]`, which is most of what a scanner leaves
behind: `fail2ban-regex` over blueberry's auth.log matched 1671 of 10198 lines in
`normal` and 6615 of 10200 in `aggressive`. Aggressive mode also counts failed
key offers, so each remote client you use needs an `ignoreip` entry.

`sshd-slow` applies the same filter over a one-day window (10 failures, one-week
ban). It targets scanners that try once an hour and never reach 5 failures in
10 minutes. Both are switched by `sshd_fail2ban_slow_*` in `defaults/main.yml`.

#### Country allowlist

Gated by `sshd_geofilter_enabled`, set for `pihole` in
`group_vars/pihole/sshd.yml`. The role installs an nftables table `inet ssh-geo`
that hooks input at priority `filter - 2`, ahead of fail2ban's `f2b-table`
(`filter - 1`). Only `tcp dport 22 ct state new` is matched, so established
sessions keep working. A new connection passes when its source is in
`ignoreip`, `sshd_password_allowed_cidrs`, `sshd_geofilter_allow_extra`, IPv6
link-local, or a prefix of a country in `sshd_geofilter_countries` (default
`PL`). Everything else is logged with the prefix `ssh-geo-drop` (rate limited by
`sshd_geofilter_log_rate`) and dropped.

A dropped connection never reaches sshd, so it is absent from auth.log. The
kernel log line (`kern.log`) is the only record, and `log_shipper` forwards it
to Loki as `log_file="ssh-geo.log"`. It carries the source address, the port and
a country code, but no user name, because the login is read only after the
handshake.

Data comes from the GeoLite2 Country database. `geoipupdate` downloads it with
the credentials from the SOPS file, and the package's timer keeps it current. A
systemd drop-in on `geoipupdate.service` (`OnSuccess=`) starts
`ssh-geofilter-refresh.service` after each update. That unit runs
`/usr/local/sbin/ssh-geofilter-build`, which reads the database with
`python3-maxminddb`, writes `allow4.nft` and `allow6.nft` to
`/var/lib/ssh-geofilter`, and reloads the table only when their content changed.
The builder exits without writing when fewer than 500 IPv4 prefixes match, so a
wrong or truncated database keeps the previous allowlist. The table file
`include`s both element files, so it fails to load rather than installing an
empty allowlist.

Switching it off:

- `sshd_geofilter_enforce: false` and a re-run. The table stays, logs
  `ssh-geo-would-drop` and counts, but drops nothing.
- `systemctl disable --now ssh-geofilter` on the host removes the table at
  once. Setting `sshd_geofilter_enabled: false` only stops the role from
  managing it, so the running table stays.

Do not enable `nftables.service` on this host. Ubuntu's `/etc/nftables.conf`
starts with `flush ruleset`, which removes both `ssh-geo` and fail2ban's active
bans.

### `fail2ban_exporter`

Publishes fail2ban's state as Prometheus metrics, on the internet-facing `pihole`
host only. Gated on the same `sshd_fail2ban_enabled` switch (via
`fail2ban_exporter_enabled` in `defaults/main.yml`): an exporter with no
fail2ban to read has nothing to collect.

Upstream is a Go binary with no configuration files, only flags. The role pins
`fail2ban_exporter_version` and verifies the download against the sha256 from
that release's `checksums.txt`, keyed by architecture because the fleet is arm64.
Archives land in `fail2ban_exporter_version`-named directories with a symlink at
`/usr/local/bin/fail2ban_exporter`, so bumping the version is the whole upgrade
and a re-run extracts nothing.

The unit runs as root, unavoidably: fail2ban's socket is mode `0700 root:root`
and there is no `fail2ban` group to grant access through. It listens on
`0.0.0.0:9191` with no authentication, so that port must not be forwarded from
the router. Scraped by the `fail2ban` job in `cluster/helm/prometheus`.

### `log_shipper`

Host agent that ships `/var/log/auth.log` and `/var/log/fail2ban.log` to
Loki via `https://loki.lan.shpaq.org`. Runs on blueberry only (the `pihole` group), so
it is wired into `pihole_setup.yml` and nowhere else. No other host ships
logs to Loki.

The role mirrors `fail2ban_exporter`: pinned version, sha256 per arch,
`get_url` + `apt install ./file.deb`, idempotent re-run. The package comes
directly from `packages.fluentbit.io` (no apt repository) because the fleet
runs Ubuntu 26.04, which has no published repository yet; the noble `.deb`
installs cleanly on resolute. Configuration is classic-mode Fluent Bit,
templated from `templates/fluent-bit.conf.j2`, with `host` pinned through
`/etc/hosts`, which the `system` role renders with a
`loki.lan.shpaq.org loki.home` line on `pihole` hosts (blueberry is its own
resolver and does not resolve the Loki name through its upstream chain).

With the country allowlist enabled (`log_shipper_tail_ssh_geo`), the agent also
tails `/var/log/kern.log`, keeps only lines containing `ssh-geo-`, and ships
them as `log_file="ssh-geo.log"`. When `log_shipper_geoip_database` is set, a
`geoip2` filter adds `country_code` and `country_name` to every record that has a
`src_ip`. `extract_fields.lua` reads the address from the `SRC=` field of the
nftables line.

### `dotfiles`

Shared between `k3s_cluster`, `pihole`, and `gentoo`, with one config for
both distros:

- `templates/zshrc.j2` -> `~/.zshrc` (options, completion, key bindings,
  plugin loading, prompt). It sources `~/.zsh/zshenv` (`templates/zshenv.j2`,
  environment and `PATH`) and `~/.zsh/alias` (`templates/alias.j2`, every
  alias and shell function, including `dir_file_count` used by the prompt).
  Distro differences are Jinja conditionals on `group_names`.
- `files/init.vim` -> `~/.config/nvim/init.vim` (vim-plug, headless
  `PlugInstall`), with `vim` aliased to `nvim` and `~/.vimrc` symlinked to it.
- `files/tmux.conf`, `files/fastfetch-config.jsonc`.

Plugins: `dotfiles_zsh_plugins` in `defaults/main.yml` is the base set for
every host; `group_vars/k3s_cluster/dotfiles.yml` appends `kubectl`,
`kubetail` and `helm` through `dotfiles_zsh_plugins_extra`. The zshrc
template sources exactly the deployed list, followed by the distro's
`zsh-syntax-highlighting` (`dotfiles_zsh_syntax_highlighting_path`).
`k3s_cluster` vars live in a directory because `registries.enc.sops.yml`
sits next to them.

Packages (`tasks/packages.yml`, tag `dotfiles-packages`): on Ubuntu the role
installs `dotfiles_apt_packages` (`fzf`, `grc`, `neovim`, `pyenv`,
`ripgrep`, `zsh-syntax-highlighting`) via apt. On `gentoo` it installs only
`app-shells/zsh-syntax-highlighting` via Portage, preferring the binhost
package (`getbinpkg`/`usepkg`); everything else there stays with Portage /
`gentoo_portage`.

Ubuntu only: the `_pyenv` and `_ripgrep` completions from
`files/zsh-plugins/completion/` go to `~/.zsh/plugins/completion` (added to
`fpath` before `compinit`), and `zshenv` initialises pyenv when the binary
exists.

## Playbooks

| Playbook | Hosts | Roles called |
|----------|-------|---------------|
| `playbooks/base_setup.yml` | `k3s_cluster` | `system`, `sshd`, `dotfiles` |
| `playbooks/pihole_setup.yml` | `pihole` | `system`, `sshd`, `fail2ban_exporter`, `log_shipper`, `dotfiles`, `pihole` |
| `playbooks/gentoo_setup.yml` | `gentoo` | `gentoo_portage`, `sshd`, `dotfiles` |
| `playbooks/standalone_setup.yml` | `standalone` | `sshd`, `dotfiles` |
| `playbooks/dotfiles.yml` | `all` | `dotfiles` |
| `playbooks/apt.yaml` | `k3s_cluster` | `apt_upgrade` (opt-in, see above) |
| `playbooks/kubernetes/k3s-install.yml` | `k3s_cluster` | `k3s` |
| `playbooks/kubernetes/k3s-remove-worker.yml` | one `k3s_worker` (`--limit`) | — (drains and uninstalls one agent) |
| `playbooks/kubernetes/k3s-nuke.yml` | `k3s_cluster` (typed confirmation) | — (runs `k3s-killall.sh`/`k3s-uninstall.sh` directly) |

`k3s-install.yml` also fetches `/etc/rancher/k3s/k3s.yaml` from the master,
rewrites `cluster.name`/`context.name`/`current-context` from `default` to
`rpi-k3s` (the `user`/`users[0].name` entry stays `default`), and points
`server:` at `k3s_registration_address` instead of `127.0.0.1` — this is a
*local* kubeconfig for the operator's machine, so it uses the registration
IP rather than the DNS name agents use to join the cluster. The result is
written to `~/.kube/config-k3s`, backing up any existing file to
`~/.kube/config-k3s.bak` first.

`k3s_registration_address` (`10.0.0.9`) is set in
`group_vars/k3s_cluster/k3s.yml`. Under `--check` the kubeconfig steps are
skipped, because `fetch` does not run in check mode.

`k3s-nuke.yml` tears the cluster down (`k3s-killall.sh`, then the
`*-uninstall.sh` scripts, then removes leftover CNI files under
`/etc/cni/net.d` and `{{ k3s_data_dir }}/{server,agent,data}`). It keeps
`{{ k3s_data_dir }}/storage`, which holds the Longhorn volumes.

The playbook lists the targeted hosts and asks for `nuke-<N>`, where `<N>` is
the number of targeted hosts, so a `--limit` or a changed inventory changes the
word to type. Pass `-e k3s_nuke_confirm=nuke-<N>` to skip the prompt.

```bash
ansible-playbook playbooks/kubernetes/k3s-nuke.yml --limit rpi-k3s-worker-02
```

### Adding a worker

1. Add the host to `k3s_worker` in `inventory.enc.yaml` (`sops inventory.enc.yaml`).
2. Prepare the node outside Ansible: the NFS mounts from `rpi-k3s-worker-00`
   in `/etc/fstab` (`/data/nfs`, `/data/media`, `/data/cloud`) and enough disk
   under `/k3s/storage`, the Longhorn data path.
3. Base OS on the new host, then `/etc/hosts` everywhere else so the other
   nodes and the Pi-hole box resolve it:

   ```bash
   ansible-playbook playbooks/base_setup.yml --limit rpi-k3s-worker-03
   ansible-playbook playbooks/base_setup.yml --tags hosts
   ansible-playbook playbooks/pihole_setup.yml --tags hosts
   ```

4. Join it. The master play matches nothing and is skipped:

   ```bash
   ansible-playbook playbooks/kubernetes/k3s-install.yml --limit rpi-k3s-worker-03
   kubectl get node rpi-k3s-worker-03 -L kubernetes.io/role
   ```

5. Add its address where it is hardcoded: the node-exporter targets in the
   Prometheus chart and the `Servers` cards in the Homepage chart.

### Removing a worker

```bash
ansible-playbook playbooks/kubernetes/k3s-remove-worker.yml --limit rpi-k3s-worker-02
```

The playbook asserts that exactly one worker is targeted and refuses
`rpi-k3s-worker-00`, which exports the NFS shares (override with
`-e '{"k3s_remove_protected_hosts": []}'`). It stops while Longhorn still
keeps replicas on the node. With three storage nodes and
`defaultClassReplicaCount: 3`, eviction cannot place the replicas anywhere
else, so lower the replica count or add a node first. Override with
`-e k3s_remove_ignore_longhorn=true` only when degraded volumes are acceptable.

After you type the hostname at the prompt (or pass `-e k3s_remove_confirm=<host>`),
it drains the node, stops k3s, runs `k3s-agent-uninstall.sh`, and deletes the
Node, the Longhorn node and the `<host>.node-password.k3s` secret, so the same
hostname can join again later. `/k3s` on the host and the inventory entry stay
in place; remove the entry and re-run the `hosts` tag afterwards.

## Linting

`ansible-lint` runs as a pre-commit hook (`.pre-commit-config.yaml`, repo
root) against `provision/ansible/` with the `production` profile. Before
committing:

```bash
ansible-lint provision/ansible/ --profile production
ansible-playbook <playbook> --syntax-check
```

Don't run `--check --diff` against the live hosts as part of this flow —
that's a manual, deliberate step when you actually need it, not something to
automate.

### Known issue: `--check` false positive on first-time `zram-swap-config` install

`roles/system/tasks/zram.yml` detects whether `zram-swap-config` is already
installed by checking for `/opt/zram-swap-config/.git`. If that directory is
missing (e.g. the install script already ran once and the clone was cleaned
up afterwards, as on the Pi-hole host), `--check` simulates the `git clone`
step as "changed" without actually cloning anything, then the next task
(`chmod` on `install.sh`) fails because the file genuinely doesn't exist on
disk during a dry run. A real (non-`--check`) run doesn't hit this: the
clone actually happens, so the following steps have something to act on.
This is a limitation of `--check` with any task chain of
`clone → chmod → run`, not a bug in the role — zram-swap-config is already
`enabled`/active on the affected host regardless.

### Known issue: `--check` fails on a first-time `fail2ban_exporter` install

The role creates `/opt/fail2ban-exporter` before downloading into it. Under
`--check` that directory is never actually created, so `get_url` aborts with
`Destination /opt/fail2ban-exporter does not exist`, and the following
`unarchive` would fail the same way for want of a file that check mode never
placed. A real run works, and once the version directory exists the
`creates:` guard makes every later `--check` pass cleanly.

Same class as the `zram-swap-config` limitation above, and for the same reason:
a chain where one task creates what the next one writes into cannot be dry-run.
