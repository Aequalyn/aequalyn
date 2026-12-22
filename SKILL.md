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

**Which tree to edit:** if a `~/Projects/<repo>` checkout exists (dev
machines), edit there, then deploy (copy live) or push + `aequalyn-update`.
On an installed-only machine there is no checkout: edit the live copies
(`~/.config/…`, `~/.local/bin/…`) only for temporary fixes, and treat
`/usr/share/aequalyn/` as read-only source — permanent fixes go through
git + `aequalyn-update`. Detect, don't assume: `test -d ~/Projects/aequalyn`.

## Sessions (standalone summary; UI depth in the shell skill)

One long-running QuickShell process per session, started by
`aequalyn-session-start` under `aequalyn-watchdog` (the supervisor in the
shell tree at `tools/watchdog/aequalyn-watchdog`, installed as
`/usr/share/aequalyn/shell/tools/watchdog/aequalyn-watchdog` and on PATH
as `aequalyn-watchdog`); **never** start standalone `qs` instances for
components. Restart with `aequalyn-watchdog restart shell` /
`aequalyn-shell-restart` after copying changed files live. Config dirs:
Hyprland `~/.config/quickshell`, niri `~/.config/quickshell-niri`, labwc
`~/.config/quickshell-labwc`. Logs: `~/.local/state/aequalyn/watchdog.log`
and `~/.local/state/aequalyn/logs/`; supervisor state via
`aequalyn-watchdog status`. Runners: `hyprland`, `niri`, `labwc`, and
`gaming` (Hyprland variant + `~/.config/aequalyn/gaming/hyprland.lua` +
console plugin; hypridle killed so nothing locks/suspends mid-game, no
hyprbars). Details: `docs/sessions.md`.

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

**Adding a migration:** put `migrations/YYYYMMDD-N.sh` in this repo. It
runs once, as root, in name order when `aequalyn-update` applies a newer
tree; completion is recorded in `/var/lib/aequalyn/migrations.done`.
Exit 0 = done forever; exit 3 = not ready, retried next update; any other
failure stops the update. Migrations must be **idempotent** (re-running
must be safe: check state before changing it, preserve user files) and
must never edit a migration that has already run — add a newer one
instead. Test with the pattern of `tests/test_migration_*.py` (temp tree,
assert applied + idempotent second run).

**Debugging a failed update / rollback:** the updater prints the step it
stopped at and changes nothing after it. Re-running `aequalyn-update` is
the first move (fetch + migrations resume; recorded migrations are
skipped). Settings are backed up on update under
`~/.local/state/aequalyn/backups/` (edge→stable switches also park the
pre-edge settings + `migrations.done` under `~/.local/state/aequalyn/pre-edge/`);
restore by copying the backup's `config-aequalyn` back to
`~/.config/aequalyn` and re-running install/update. Channel state lives
in `~/.local/state/aequalyn/channel`; a failed sync never leaves a
half-swapped tree (clones swap via `.new` rename). For look-and-feel
recovery only: `aequalyn-restore-defaults`.

## Scripts (`bin/`, `variants/*/bin/`)

Inventory — run, don't guess: `ls bin/aequalyn-* variants/*/bin/*`.
Every script accepts `-h`/`--help` and exits 0 printing its header/usage
before doing any work; the header docstring is the authoritative usage —
read it before calling or changing arguments, and keep it updated. Several
are interactive or root-gated (`aequalyn-askpass`, `aequalyn-gate-rules`,
`aequalyn-snapshot*`, `aequalyn-firewall`, `aequalyn-sddm`, `aequalyn-store`
installs): expect a password/confirmation, go through the watchdog gate
patterns, never ad-hoc `sudo` strings. Full family map: the aequalyn-shell
skill's Scripts section.

**Adding a script:** choose the owning tree — shared tools in `bin/`,
per-compositor generators in `variants/<runner>/bin/` (exact prefix
`aequalyn-<runner>-…` for niri/labwc), shell-side helpers in aequalyn-shell's
`tools/` or a plugin's `bin/`. Header docstring first (purpose + usage),
then `-h`/`--help` handling **before any work** (argparse, or the uniform
early intercept the sweep added: print header, exit 0), no side effects on
help, and root work only via the watchdog gate / `askpass` patterns. Verify
`<script> --help`, `<script> -h`, one normal run, and add/extend the
matching `tests/test_*.py` suite when the behavior is testable.

Load-bearing core scripts: `aequalyn-session` (`--runner …`),
`aequalyn-session-start`, `aequalyn-compositor` (resolve runner),
`aequalyn-update`, `aequalyn-settings` (`get/set <path> <json>`),
`aequalyn-theme-resolve` (colours/look per theme+variant),
`aequalyn-layout` (Hyprland layout catalogue), `aequalyn-webapp`,
`aequalyn-game` (gaming slots), `aequalyn-store`, `aequalyn-snapshot*`,
`aequalyn-firewall`, `aequalyn-provision-user` (agent-skill links),
`aequalyn-boot` (`status|tune`). Per-runner generators sit in
`variants/<runner>/bin/` with exact names: niri — `aequalyn-niri-apply`,
`aequalyn-niri-look`, `aequalyn-niri-layout`, `aequalyn-niri-rules`,
`aequalyn-niri-layer-rules`, `aequalyn-niri-keys`, `aequalyn-niri-binds`,
`aequalyn-niri-cursor`, `aequalyn-niri-monitors`, `aequalyn-idle-niri`;
labwc — `aequalyn-labwc-apply`, `aequalyn-labwc-binds`,
`aequalyn-labwc-cursor`, `aequalyn-labwc-monitors`, `aequalyn-labwc-theme`,
`aequalyn-labwc-workspace`, `aequalyn-labwc-workspaces`, `aequalyn-idle-labwc`,
`aequalyn-gestures`, `aequalyn-pointer`; Hyprland: shell wrapper
`aequalyn-shell-hyprland` only — apply is top-level `aequalyn-hypr-apply`.

## Settings and generated config

- State: `~/.config/aequalyn/settings.json` (atomic tmp+mv writes;
  `appearance`, `power`, `dock`, … plus `hyprland`/`niri`/`labwc`
  sections). Ownership in one paragraph: the shell writes its own keys
  over the on-disk section (`Object.assign({}, disk, {owned})` — never
  flip), helper-tool keys (`niri.columnWidth`, `windowRules`,
  `layerRules`, look keys…) are preserved verbatim, and the shell's file
  watcher reloads external edits and re-applies (look/idle/appearance).
  Prefer `aequalyn-settings get|set <dotted.path> <json>` for scripted
  edits. A generator reads a foreign compositor's section only before its
  own section exists; afterwards missing keys take its own defaults.
  (Full model + pitfalls: shell skill, Settings section.)
- Generators render: Hyprland Lua (`aequalyn/bin/aequalyn-hypr-apply` →
  `~/.config/hypr/hyprland.lua` fragments), niri KDL
  (`aequalyn-niri-apply` → `look.kdl`/`input.kdl` in
  `~/.config/niri/aequalyn/`; `aequalyn-niri-rules` → `window-rules.kdl`;
  `aequalyn-niri-layer-rules` → `layer-rules.kdl`), labwc rc.xml
  (`aequalyn-labwc-apply`, preserving user keybinds via the plugin helper
  `keybinds-sync`). Validate after changes: `hyprctl reload`,
  `niri validate -c ~/.config/niri/config.kdl`, rc.xml parse via labwc.

## Testing

```sh
python3 tests/test_niri_config.py        # example; tests/ holds ~40 suites (42 today)
python3 tests/test_<area>.py             # run the suites you touched
for t in tests/test_*.py; do python3 "$t"; done   # full core pass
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
