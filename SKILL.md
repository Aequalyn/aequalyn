---
name: aequalyn
description: Work on the Aequalyn core repo (Arch installer/desktop system): bin/ helpers, install.sh, migrations, per-compositor generators, settings/state, updates, and tests. For QuickShell UI work use the aequalyn-shell skill instead.
---

# Aequalyn core — development skill

Use this skill for the **system half** of Aequalyn: installable helpers,
configuration templates, compositor generators, migrations, and tests. Use
the `aequalyn-shell` skill for QuickShell QML, plugins, settings pages, bar,
docks, themes, and other shell UI. If the two skills disagree about sessions
or plugins, this skill plus `docs/sessions.md` is authoritative.

## Quick start

1. **Find the checkout.** Prefer `~/Projects/aequalyn` when it exists:
   `test -d ~/Projects/aequalyn && cd ~/Projects/aequalyn`.
2. **Confirm the tree.** A core checkout contains `bin/`, `config/`,
   `variants/`, `migrations/`, `docs/`, `tests/`, and `install.sh`. Do not
   edit `/usr/share/aequalyn` as the source of a permanent fix.
3. **Read before changing.** Read the target script's header and the relevant
   `docs/` or test file. Inventory scripts with:
   `ls bin/aequalyn-* variants/*/bin/*`.
4. **Make the smallest safe change.** Preserve user state, generated-file
   ownership, and existing compositor boundaries.
5. **Validate.** Run the focused test, help checks for changed scripts, and
   the relevant compositor validator. Run the full core suite when practical.
6. **Report scope and risk.** Mention changed paths, tests run, and anything
   requiring a live session, root, or hardware.

## Repository boundaries

The Aequalyn organisation contains these sibling repositories:

| Repository | Responsibility |
| --- | --- |
| `aequalyn` | Core commands, config, generators, migrations, install/update |
| `aequalyn-shell` | QuickShell desktop and UI |
| `aequalyn-installer` | Installer UI and detection |
| `aequalyn-pkgs` | Package lists and PKGBUILDs |
| `aequalyn-themes` | Theme data |
| `aequalyn-market` | Store catalogue |
| `aequalyn-iso` | archiso profile and ISO build/test scripts |
| `aequalyn-lockscreens` | Retired; update-only |
| `aequalyn-site` | Website |

### Two trees — do not mix them

**A core checkout** contains:
`bin/`, `variants/<runner>/bin/`, `variants/<runner>/config/`,
`variants/labwc/src/`, `config/`, `assets/`, `migrations/`, `scripts/`,
`docs/`, and `tests/`. It does **not** contain `shell/`, `installer/`,
`packages/`, or `iso/`.

**An assembled or installed tree** (`/opt/aequalyn` or
`/usr/share/aequalyn`) may place sibling repositories beside core files:
`shell/`, `installer/`, `packages/`, and `themes/`. `install.sh` locates the
shell through `$AEQUALYN_SHELL_DIR` or `$ROOT/shell`.

If no checkout exists, live copies under `~/.config` and `~/.local/bin` are
appropriate only for temporary diagnosis. Treat `/usr/share/aequalyn` as
read-only source; permanent fixes belong in git and are delivered by
`aequalyn-update`. Never overwrite an existing checkout or unrelated user
changes.

## Sessions and supervision

There is one long-running QuickShell process per session. It is started by
`aequalyn-session-start` under `aequalyn-watchdog`; never start standalone
`qs` instances for individual components. Restart with
`aequalyn-watchdog restart shell` or `aequalyn-shell-restart`.

Runners are `hyprland`, `niri`, `labwc`, and `gaming`. Gaming is a Hyprland
variant with `~/.config/aequalyn/gaming/hyprland.lua` and a console plugin;
hypridle is disabled and hyprbars are not used in that session.

Config directories:

- Hyprland: `~/.config/quickshell`
- niri: `~/.config/quickshell-niri`
- labwc: `~/.config/quickshell-labwc`

Useful diagnostics:

- `aequalyn-watchdog status`
- `~/.local/state/aequalyn/watchdog.log`
- `~/.local/state/aequalyn/logs/`
- `docs/sessions.md`

For supervisor fault injection, use
`aequalyn-watchdog test <id> leak|hang|crash`.

## Install, update, and migrations

`./install.sh [--target DIR] [--skel] [--skip-hypr]` installs core commands
and compositor helpers to `$HOME/.local/bin`, the matching shell variant to
`~/.config/quickshell*`, templates to `~/.config`, fonts, and session entries.
It preserves settings and user state; updates back up state under
`~/.local/state/aequalyn/backups`.

`aequalyn-update` runs as the user (with sudo only for system copies). It
syncs the core and shell clones, using `main` for the edge channel and the
newest `vA.B.C.D` tag for stable, then installs, refreshes system commands,
runs pending migrations, and restarts the shell/watchdog. The channel is
`updateChannel` in settings and defaults to `stable`.

ISO commands (`aequalyn-iso-make`, `aequalyn-iso-test`,
`aequalyn-iso-build`, `aequalyn-sign-iso` and `aequalyn-iso-publish`) belong to `aequalyn-iso`, not
this repository.

### Adding a migration

1. Add `migrations/YYYYMMDD-N.sh`; never edit a migration that may already
   have run.
2. Make it idempotent, preserve user files, and check state before changing it.
3. Remember it runs once, as root, in filename order.
4. Return `0` when complete, `3` when it should retry next update, and any
   other nonzero status to stop the update.
5. Add a `tests/test_migration_*.py` case covering application and a second
   idempotent run.

Completion is recorded in `/var/lib/aequalyn/migrations.done`.

### An update never leaves a machine broken

This is a rule of the system, not a feature with a switch. `aequalyn-update` keeps the version that
works before it changes anything (`aequalyn-safe save`), and puts every file back when a step fails,
when it is stopped, or when the shell doesn't come up and stay up on the new version. An update that
was cut off, or that the desktop never came up on, is taken back at the next login
(`aequalyn-session`) or start of the computer (`aequalyn-safe.service`), with the copy of
`aequalyn-safe` kept in root's own folder, which an update can't break.

When you change the updater, `install.sh` or anything they write:

- A file an update writes outside what is kept goes into `system_parts` or `home_parts` in
  `bin/aequalyn-safe`. `tests/test_safe_update.py` runs the real updater, breaks it in every way, and
  fails when one file is not as it was. Run it; it takes a few minutes (`SHOW=1` prints as it goes).
- Nothing is changed before `safe home save`, and nothing leaves `aequalyn-update` except through its
  `ended` trap. Never add an option, a setting or a variable that skips any of it.
- A migration may run again after an update was taken back, so each has to be safe to run twice.
- Themes and wallpapers are not kept: an older shell has to read newer ones.

By hand: `aequalyn-update --back` (or the Updates page) returns to the version before and leaves the
settings as they are; `aequalyn-safe status` says what is kept and how the last update went. Channel
state is in `~/.local/state/aequalyn/channel`; older copies of the settings are in
`~/.local/state/aequalyn/backups`. System packages are not part of it: pacman has its own snapshots
(snap-pac, in the boot menu), and `aequalyn-safe packages` says after an update what no longer starts.

## Scripts and root work

Every script must handle `-h` and `--help` before doing any work, exit 0,
and print its header/usage. The header docstring is the authoritative
interface and must be updated with argument changes. Help must have no side
effects.

Place new scripts in the owning tree:

- Shared tools: `bin/`
- niri/labwc generators: `variants/<runner>/bin/`, with the exact
  `aequalyn-<runner>-...` prefix
- Shell helpers: the `aequalyn-shell` `tools/` directory or plugin `bin/`

Root operations must use the watchdog gate or established `askpass`
patterns; never add ad-hoc `sudo` strings. For a changed script, verify
`<script> --help`, `<script> -h`, one normal run where safe, and a matching
`tests/test_*.py` suite when behavior is testable.

Load-bearing core scripts include `aequalyn-session`,
`aequalyn-session-start`, `aequalyn-startup` (the user's start-up apps), `aequalyn-windows` (the open apps, for the next login), `aequalyn-today`,
`aequalyn-lost-check`, `aequalyn-safe` (the version an update goes back to), `aequalyn-calendar`, `aequalyn-plugged`, `aequalyn-tidy`,
`aequalyn-terminal-cursor` (the light around the terminals' text cursor),
`aequalyn-compositor`, `aequalyn-update`,
`aequalyn-settings`, `aequalyn-theme-resolve`, `aequalyn-layout`,
`aequalyn-webapp`, `aequalyn-web-notifications` (a browser kept receiving with no window), `aequalyn-game`, `aequalyn-store`,
`aequalyn-snapshot*`, `aequalyn-firewall`, `aequalyn-printing` (printers, through CUPS),
`aequalyn-pkg-updates` (Arch + AUR, Flatpak, Snap and AppImages: `check` changes nothing, not even
pacman's lists),
`aequalyn-firmware` (firmware updates, through fwupd: never forced, never by itself),
`aequalyn-report` (a problem report without personal details; it never sends anything itself),
`aequalyn-sound` (the equaliser and the microphone's noise removal, through PipeWire),
`aequalyn-window-border` (live window borders, in every session),
`aequalyn-provision-user`, and
`aequalyn-boot`.

Per-runner generators include:

- niri: `aequalyn-niri-{apply,look,layout,rules,layer-rules,keys,binds,cursor,monitors}`,
  `aequalyn-idle-niri`
- labwc: `aequalyn-labwc-{apply,binds,cursor,monitors,theme,workspace,workspaces}`,
  `aequalyn-idle-labwc`, `aequalyn-gestures`, `aequalyn-pointer`
- Hyprland: `aequalyn-hypr-apply` in core; `aequalyn-shell-hyprland` is
  the shell wrapper

Read each target's header before invoking it, especially interactive or
root-gated tools such as askpass, firewall, snapshots, SDDM, and Store
installation.

## Settings and generated configuration

The shared state file is `~/.config/aequalyn/settings.json`. Writes are
atomic (`tmp` then `mv`). Use `aequalyn-settings get|set <dotted.path> <json>`
for scripted edits.

The shell owns its keys in the on-disk section and preserves helper-tool
keys. External edits are watched and reapplied for look, idle, and
appearance. Generators may read a foreign compositor section only before
their own section exists; afterwards missing values use their own defaults.
Do not flip ownership or drop unknown keys.

Generated outputs:

- Hyprland: `aequalyn-hypr-apply` renders Lua fragments for
  `~/.config/hypr/hyprland.lua`
- niri: apply/look/input and rules generators render KDL under
  `~/.config/niri/aequalyn/`
- labwc: `aequalyn-labwc-apply` renders `rc.xml` while preserving user
  keybinds through `keybinds-sync`

Validate after generator changes with `hyprctl reload`,
`niri validate -c ~/.config/niri/config.kdl`, or an appropriate labwc
configuration parse. See the `aequalyn-shell` skill for the full settings
model and UI-side ownership rules.

## Testing

Run the focused suite first:

```sh
python3 tests/test_<area>.py
```

Then run all core Python suites when practical:

```sh
for t in tests/test_*.py; do python3 "$t"; done
```

Shell suites (`tests/*.test.js` and per-variant QuickShell load checks) belong
to `aequalyn-shell`; ISO tests belong to `aequalyn-iso`. Do not claim either
as a core test result.

## Documentation map

- `docs/sessions.md` — runners, including gaming
- `docs/architecture.md` — system structure
- `docs/boot.md` — boot targets and tuning
- `docs/lock.md`, `docs/login-screens.md`, `docs/floating.md` — behavior
- `docs/layouts/` — layout catalogue
- `VERSIONING.md` — release/version rules
- `PLUGINS.md`, `THEMES.md` — system-level plugin/theme integration

When behavior changes, update the nearest authoritative documentation and
the focused tests in the same change.
