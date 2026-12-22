---
name: aequalyn
description: Work on the Aequalyn core repo (Arch installer/desktop system): bin/ helpers, install.sh, migrations, per-compositor generators, settings/state, updates, and tests. For QuickShell UI work use the aequalyn-shell skill instead.
---

# Aequalyn core — development skill (router)

This repo is the **system half** of Aequalyn: installable helpers, config
templates, per-compositor generators, migrations, and tests. The desktop
shell itself lives in the sibling `aequalyn-shell` repo — for QML, plugins,
settings pages, and compositor-variant UI work, load the **aequalyn-shell**
skill and follow it; where the two could disagree (session model, plugin
system), that skill + `docs/sessions.md` here win. This file only routes.

## Repositories and trees

Siblings under `github.com/Aequalyn`: `aequalyn` (this repo: `bin/`,
`config/`, `variants/`, `install.sh`, `migrations/`, `docs/`, `tests/`),
`aequalyn-shell` (QuickShell desktop, `variants/<runner>/` trees),
`aequalyn-installer`, `aequalyn-pkgs`, `aequalyn-themes`, `aequalyn-market`,
`aequalyn-lockscreens` (retired, update-only), `aequalyn-site`,
`aequalyn-iso` (archiso profile + build/test scripts).

Paths belong to one of two trees — do not confuse them:

- **A checkout** (this repo): `bin/`, `variants/<runner>/bin/`,
  `variants/<runner>/config/`, `variants/labwc/src/` (C helpers + build
  scripts), `config/`, `assets/`, `migrations/`, `scripts/`, `docs/`,
  `tests/`. There is **no** `shell/`, `installer/`, `packages/` or `iso/`
  directory here.
- **The assembled tree** (ISO `/opt/aequalyn`, installed
  `/usr/share/aequalyn`): the sibling repos placed side by side —
  `shell/` (aequalyn-shell), `installer/`, `packages/` (aequalyn-pkgs
  lists), `themes/`, plus this repo's contents. `install.sh` resolves the
  shell via `$AEQUALYN_SHELL_DIR` or `$ROOT/shell` inside such a tree.

## Sessions (summary — shell skill is authoritative)

One long-running QuickShell process per session, started by
`aequalyn-session-start` under `aequalyn-watchdog`; **never** start
standalone `qs` instances for components. Restart with
`aequalyn-watchdog restart shell` / `aequalyn-shell-restart` after copying
changed files live. Runners: `hyprland`, `niri`, `labwc`, and `gaming`
(Hyprland variant + `~/.config/aequalyn/gaming/hyprland.lua` + console
plugin; no idle lock/suspend, no hyprbars). Details: `docs/sessions.md`.

## Install and update

- `./install.sh [--target DIR] [--skel] [--skip-hypr]` installs `bin/*` and
  `variants/*/bin/*` to `$HOME/.local/bin`, shell variant to the matching
  `~/.config/quickshell*` (preserving shared theme/wallpaper state), config
  templates to `~/.config`, fonts and session entries. Settings and other
  user state are preserved (backed up under
  `~/.local/state/aequalyn/backups` on update).
- `aequalyn-update` (run as the user; sudo for system copies) syncs the
  `/usr/share/aequalyn` and `…/shell` git clones from GitHub — `main` on
  the edge channel, newest released `vA.B.C.D` tag on stable — then
  re-runs `install.sh --target $HOME`, refreshes `/usr/local/bin`, runs
  pending `migrations/*.sh` (once, as root, name order; exit 3 = retry
  next update), and restarts shell/watchdog. Channel is
  `updateChannel` in settings (`stable` default).
- ISO building/testing lives in **aequalyn-iso** (`bin/aequalyn-iso-make`,
  `aequalyn-iso-test`, `aequalyn-iso-build`, `aequalyn-sign-iso` there —
  not in this repo). It assembles the sibling checkouts into the tree above.

## Scripts (`bin/`, `variants/*/bin/`)

Inventory — run, don't guess: `ls bin/aequalyn-* variants/*/bin/*`.
Every script accepts `-h`/`--help` and exits 0 printing its header/usage
before doing any work; the header docstring is the authoritative usage —
read it before calling or changing arguments, and keep it updated. Several
are interactive or root-gated (`askpass`, `gate-rules`, `snapshot*`,
`firewall`, `sddm`, `store` installs): expect a password/confirmation, go
through the watchdog gate patterns, never ad-hoc `sudo` strings. Full
family map: the aequalyn-shell skill's Scripts section.

Load-bearing core scripts: `aequalyn-session` (`--runner …`),
`aequalyn-session-start`, `aequalyn-compositor` (resolve runner),
`aequalyn-update`, `aequalyn-settings` (`get/set <path> <json>`),
`aequalyn-theme-resolve` (colours/look per theme+variant),
`aequalyn-layout` (Hyprland layout catalogue), `aequalyn-webapp`,
`aequalyn-game` (gaming slots), `aequalyn-store`, `aequalyn-snapshot*`,
`aequalyn-firewall`, `aequalyn-provision-user` (agent-skill links),
`aequalyn-boot` (`status|tune`). Per-runner generators sit in
`variants/<runner>/bin/` (niri: apply/look/layout/rules/layer-rules/keys/
binds/cursor/monitors/idle; labwc: apply/binds/cursor/monitors/theme/
workspace(s)/idle/gestures/pointer; Hyprland: shell wrapper only — apply
is top-level `aequalyn-hypr-apply`).

## Settings and generated config

- State: `~/.config/aequalyn/settings.json` (atomic tmp+mv writes;
  `appearance`, `power`, `dock`, … plus `hyprland`/`niri`/`labwc`
  sections). Ownership rules and the watcher live in the shell skill's
  Settings section — core generators must respect them: a generator reads
  a foreign compositor's section only before its own exists.
- Generators render: Hyprland Lua (`aequalyn-hypr-apply` →
  `~/.config/hypr/hyprland.lua` fragments), niri KDL (`niri-apply` →
  `look.kdl`/`input.kdl`; rules tools → `window-rules.kdl`,
  `layer-rules.kdl`), labwc `rc.xml` (`labwc-apply`, preserving user
  keybinds via `keybinds-sync`). Validate after changes: `hyprctl reload`,
  `niri validate -c ~/.config/niri/config.kdl`, rc.xml parse via labwc.

## Testing

```sh
python3 tests/test_niri_config.py        # example; tests/ holds ~40 suites
python3 tests/test_<area>.py             # run the suites you touched
```
Shell-side suites (`tests/*.test.js`, per-variant `qs` load checks) live in
aequalyn-shell — see its Testing section. ISO tests live in aequalyn-iso.
Fault injection for the supervisor: `aequalyn-watchdog test <id>
leak|hang|crash`.

## Docs in this repo

`docs/sessions.md` (runners incl. gaming), `docs/architecture.md`,
`docs/boot.md`, `docs/lock.md`, `docs/login-screens.md`, `docs/floating.md`,
`docs/layouts/`, `VERSIONING.md`, `PLUGINS.md`/`THEMES.md` (system-level
parts; shell-side standards are in aequalyn-shell).
