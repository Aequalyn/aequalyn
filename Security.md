# Security notes for Aequalyn

This document collects security concerns identified during a review of the
Aequalyn codebase and installer. It is intended as a working checklist for
hardening. Findings are grouped by severity.

## High

### Plugin code could reach for root on its own (addressed)

Any plugin -- sandboxed or not -- could spawn `sudo`/`pkexec` through
QuickShell's `Process`, and the shared askpass (`aequalyn-askpass`) showed a
generic "Aequalyn" password box, so a third-party plugin could ask for the
user's password looking exactly like the system asking. On machines with
passwordless sudo it was worse: no prompt at all.

Mitigation now in the tree (see `tools/watchdog/README.md`, "Root: one
gate, declared up front"):

* root actions must be **declared** in the plugin's manifest, command
  pinned, and the Store prints them before installing anything;
* the only door is `aequalyn-watchdog exec-root`, pinned to the caller by
  `SO_PEERCRED`, approved in a window that names the plugin and the exact
  command, run as `sudo -S` with the password on stdin;
* the supervisor watches every plugin's process tree for
  sudo/pkexec/su/doas outside the gate, kills the attempt, and turns the
  plugin off after three;
* `aequalyn-askpass` names the process asking for the password;
* the supervisor refuses to run as root.

Honest limits: the tripwire samples every few seconds (a fast run can slip
between samples), and same-user code can do anything the user can -- this
is explicit, audited consent, not a hard sandbox. A hard wall would need
bubblewrap/seccomp around every plugin process.

### Community plugins can read and change the home folder (open)

A Store plugin runs as the user. "screen" and "key" plugins are loaded inside the
shell's own process; "background" ones run in a separate process with a memory
budget, still as the user, with no file or network limit. Either can read
`~/.ssh`, browser profiles and documents, reach the network, and write itself
into start-up configs. The check (`scan_code`) is a list of text patterns:
code built from pieces gets past it.

Mitigation now in the tree (step A, disclosure): `aequalyn-store check` and
`aequalyn-store powers` read what a plugin can do from its code -- files,
programs (fixed or picked while running), the internet, servers on this
computer, saved logins, code built from text, clipboard, screen, input,
windows -- and flag words glued out of tiny pieces as hiding. The Store shows
that list before it installs a plugin, always with the plain warning that it
runs as the user whatever the list says. The list is a guide, not a wall.

Mitigation now in the tree (step B, the wall): a `background` Store plugin's
own process runs inside bubblewrap -- an empty home with only its own folders,
its own pid namespace and session, no network, no D-Bus, no Hyprland socket,
none of the main shell's IPC, a filtered environment, all capabilities dropped,
and a seccomp filter (new namespaces, ptrace, keyrings, bpf, io_uring, mounts,
TIOCSTI). Only what `plugin.json` declares in `needs` is let through: network,
notifications (through `xdg-dbus-proxy`, Notifications only) and folders under
the home, never keys, logins, browsers or Aequalyn's own. `aequalyn-store`
checks `needs` and the Store shows them before installing.

Step C, split plugins: a `key` or `screen` Store plugin may name a worker
(`"worker": "Worker.qml"`). The worker runs walled, with its `needs`; the display
half stays in the shell and `aequalyn-store` checks it only shows things (an
allowlist of imports, no processes, files, network, environment, code from text or
addresses built at run time). The halves talk through `KitChannel`. Checked, not
walled: static checks can be fooled, which the Store says.

Still open: a `key`/`screen` plugin that is not split runs inside the shell with
the shell's rights. The Store badges it Full access and installs or updates it only
after an explicit yes. (Found on the way and fixed: `KitStore`/`KitChannel` took any
id or file name, so a path like `../../.config/hypr` could write outside the plugin's
folder; they take plain ids and names only now.) Inside the wall the Wayland socket
remains, so a plugin can use what the compositor offers every client.

### Installed system autologins into the desktop

**Status: mitigated.** On a disk that is not encrypted the session locks itself at once (`aequalyn-session-start`); with LUKS the passphrase is the login.

`/etc/sddm.conf.d/aequalyn-autologin.conf` logs the installed user in with no
password. Combined with the fact that the installer sets the same password for
the user and root, anyone who can boot an unencrypted system gets a shell as a
sudo-capable user. This is acceptable only with LUKS plus a boot password.

### Unverified update path can overwrite system code

**Status: open** (deferred by the maintainer, 2026-12-10). Next: signed commits or tags, checked by `aequalyn-update` before anything is installed, against a key installed with Aequalyn.

`aequalyn-update` runs `git fetch`/`reset --hard` from GitHub, then
`sudo cp -a "$AQ_ROOT/bin/." /usr/local/bin/`. There is no signature, hash, or
allow-list check, so a compromised repo account or a TLS bypass can replace
`/usr/local/bin/aequalyn-*` and the user's dotfiles. The same concern applies
to `aequalyn-live-update`, which extracts tarballs as root into `/opt/aequalyn`.

### First-boot AUR bootstrap is unverified and automatic

**Status: open** (by design for now: AUR builds are unverified code).

`aequalyn-first-boot` clones `https://aur.archlinux.org/yay-bin.git` and runs
`makepkg -si --noconfirm`, then installs AUR packages through `yay` with
`--noconfirm`. No PKGBUILD review or signature verification is performed.

`yay-bin` is now also shipped in the ISO's offline repository and installed
during setup (see `installer/lib/apply.sh`), so an AUR client (`yay`) is
present on every installed system, including offline installs. The Store's
AUR route depends on that client. Installing or updating AUR packages through
`yay` still builds and runs unverified PKGBUILDs with `makepkg`, so the
presence of `yay` does not make those builds trusted; it only removes the
need to bootstrap the client from the AUR on first boot. Treat any package
installed through `yay` as unverified code, and gate or disable AUR
bootstrapping where the machine's trust requirements demand it.

## Medium

### Offline package repository disables signatures

**Status: open.** Next: sign the offline repository when the ISO is built.

The bundled offline repo is configured with `SigLevel = Never`. If the ISO or
repo media is tampered with, pacman will install unverified packages. Online
installs correctly use `SigLevel = Required DatabaseOptional`.

### Password is passed as a command-line argument

**Status: fixed** (aequalyn-installer `f48f131`): the password reaches `apply.sh` on stdin, from the wizard and the CLI.

`aequalyn-install` invokes `lib/apply.sh "$CONFIG" "$PASSWORD" "$LOGFILE"`, so
the password is visible in the process list during installation and may be
captured by audit tools or logs. Prefer `--password-file` with `chmod 600` and
avoid exporting `AEQUALYN_PASSWORD`.

### Arbitrary Git theme installation (supply chain)

**Status: reduced.** A theme's palette is worn only when every colour is a plain hex value (aequalyn-shell `68d7800`), so a theme cannot put text into the commands its colours go to. The CLI install itself is still unverified; the Store checks themes first.

`aequalyn-themes install <url>` clones any URL into
`~/.config/aequalyn/themes` and then triggers `qs ipc call theme reload`. There
is no verification. A malicious theme can ship executable hooks or exploit the
QML/shell side.

### Path traversal in theme removal

**Status: fixed** (`d336756`): an id is one folder name, never `..`, a path or a link.

`aequalyn-themes remove <id>` does `rm -rf "${USER_DIR:?}/$id"` after only
checking that `$USER_DIR/$id` is a directory. An id such as `../something` can
delete files outside the user theme directory. Add strict id validation
(`^[A-Za-z0-9._-]+$`).

### Installer placeholder injection

**Status: fixed** (aequalyn-installer `5c917d8`): values reach `setup.sh` in an env file quoted with `printf %q`, never as script text.

`apply.sh` substitutes values into `setup.sh` with
`sed "s|__KEY__|${v}|g"`. Values such as hostname, timezone, disk, and cmdline
are not strictly validated or escaped, so a crafted config can inject shell lines
into the chroot setup script.

### Autologin plus optional encryption

**Status: mitigated**, as above: without encryption the session locks at once.

LUKS encryption is optional and the installer does not strongly warn when it is
disabled. On a non-encrypted disk the contents are readable offline, and
autologin then gives immediate access.

## Low

### Command injection in `aequalyn-dpms`

**Status: fixed** (`59f0402`): a monitor name with anything but letters, digits, `. _ : -` and spaces is refused.

`monitor="${2:-}"` is interpolated directly into
`hyprctl dispatch "hl.dsp.dpms({..., monitor = \"$monitor\"})"`. A monitor
name containing quotes can inject a Lua expression. Monitor names normally come
from Hyprland, so impact is low, but the value should be escaped or validated.

### QML shell strings built from palette values

**Status: fixed** (aequalyn-shell `68d7800`): palettes from theme folders are checked to `#rrggbb(aa)` before any command sees them.

`Theme.qml` interpolates colors (`t.bgSurface`, etc.) directly into
`kwriteconfig6 ... '...'` shell commands. Colors are expected to be hex, but
there is no validation. A malformed theme could break out of the quoted
argument. Sanitize to `^#[0-9A-Fa-f]{6}$`.

### Nothing filtered incoming connections

nftables was installed but off: any service a program opened (a dev server, a game
host, a file share) could be reached by everyone on the same network, café Wi-Fi
included.

**Status: fixed** (`34a51d6`, shell `54b53bb`, installer `17a511c`). `aequalyn-firewall`
loads Aequalyn's own table, `inet aequalyn`: incoming connections are dropped, but for
replies, loopback, ICMP, DHCPv6 and the bridges of VMs and containers; the installed
apps that need it (mDNS, LocalSend, Steam, KDE Connect) are let in from private and
link-local addresses only. Forwarding is left alone (Docker, Podman, VMs, Waydroid), and
turning it off never stops `nftables.service` (its stop flushes every table). New
installs have it on; existing ones turn it on in Control Center -> System -> Firewall,
through the approval window. An nftables set up by hand is left as it is.

### Any program can capture the screen or add a keyboard

Hyprland lets every Wayland client use screencopy and the virtual-keyboard
protocol unless `ecosystem.enforce_permissions` is on with `hl.permission`
rules. A walled plugin keeps the Wayland socket, so this reaches inside the wall
too (and its rules go by program path: plugin hosts run the same `quickshell` as
the shell, and `/usr/bin/grim` is visible inside the wall).

**Status: fixed for plugins** (`5eebf9a`, `d48b046`, shell `c531839`). Every walled
plugin's only Wayland connection is its gatekeeper, `aequalyn-wayland-wall`: it offers
only what the compositor offers sandboxed apps (asked through security-context-v1, a
fixed allow list otherwise) -- no screen capture, typing or clicking for you, clipboard
managers, lock, other apps' windows -- and layer shell held to rules (top layer at most,
no exclusive keyboard, never stretched both ways, never reserving space). Tested live: a
full-screen overlay asking for the keyboard became a 400x300 panel; screen capture got
nothing. Still open for other apps (below).

Other apps: tried on Hyprland 0.57.2 (Lua config): `hl.permission` accepts
the rules, but neither an allow nor a deny for an exact program path was applied
to screencopy -- every client got the "ask" dialog, so enforcing would prompt for
screenshots, the lock screen, screen sharing and the shell's previews each time.
Not shipped. Next: retest on a newer Hyprland; for the wall, a filtered Wayland
socket (wp-security-context-v1) instead of the real one.

### Clipboard history trust

**Status: open** (low).

`ClipboardService.qml` pastes entries from
`~/.local/state/aequalyn/clipboard-history.json`. If that file is tampered with,
an image entry can point at an arbitrary local path and be copied as an image.
Impact is low, but untrusted local data is being fed to `wl-copy`.

### Global git config modification

**Status: fixed**: `aequalyn-update` passes `safe.directory` per command (`git -c`), the global config is left alone.

`aequalyn-update` runs `git config --global --add safe.directory ...`,
mutating the user's global Git config. Minor integrity/hygiene issue.

### `aequalyn-settings` accepts arbitrary jq filters

**Status: open** (low).

The path argument is passed directly to `jq` as a filter. This is not shell
injection, but it allows arbitrary jq expressions. Restrict input to a validated
path grammar.

## Recommendations

1. Enable LUKS2 on any machine that leaves your desk; keep SDDM autologin only
   behind full-disk encryption.
2. Harden the update flow: pin a known Git commit/tag, verify tags with GPG or at
   least compare hashes, and never `reset --hard` from an untrusted remote
   without review. Consider disabling automatic helper overwrite
   (`sudo cp ... /usr/local/bin`).
3. Disable or gate AUR bootstrapping; require explicit user approval and show the
   PKGBUILD.
4. Re-enable signature verification for offline repos or document clearly that
   offline installs are only as trustworthy as the ISO media.
5. Pass secrets via files, not argv; chmod 600 password files; scrub logs.
6. Validate all ids and inputs in `aequalyn-themes` and installer config
   (hostname, timezone, disk, monitor names, colors).
7. Escape interpolated values in QML-generated shell commands and
   `aequalyn-dpms`.
8. Treat themes as untrusted: install from Git only from trusted sources;
   consider a checksum/manifest.