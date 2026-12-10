# Aequalyn — plugins (core side)

The core repo does not ship plugins. The plugin system lives in
[`aequalyn-shell`](https://github.com/Aequalyn/aequalyn-shell) (registry `Plugins.js`,
metadata `PluginInfo.js`, manager `PluginManager.qml`, sandbox via
`tools/watchdog/`). This document describes how the core interacts with plugins.

## Plugin roots (scanned by the shell)

- `~/.config/quickshell/plugins/` — shipped with the shell (`Plugins.js` stays as the
  built-ins' entry).
- `~/.local/share/aequalyn/plugins/` — installed by the Store.

## Install / uninstall (core helpers)

- `bin/aequalyn-store` (and the Store plugin) drives install/update/remove.
- Pipeline: clone at the reviewed commit → check files → `qmllint` → what it can do → install → `qs ipc call plugins rescan`.
- `aequalyn-store powers plugin <src>` / `powers-market <id>`: what a plugin can do, read from its code, as JSON;
  the Store shows it before installing, with the warning that a plugin runs as you (see `Security.md`).
- A `background` plugin's `needs` (network, notify, files under the home) are checked here and
  enforced by the watchdog's wall (`aequalyn-shell/tools/watchdog/README.md`, "The wall").
- A split plugin (`"worker"` on a screen/key plugin): `check` runs the display-half check
  (`check_display`) and reports `runs: split`, the worker's powers and its `needs`.
- `bubblewrap` and `xdg-dbus-proxy` come from aequalyn-pkgs' `desktop-common` list: a Store
  plugin never starts without its wall.
- A Market item is updated only to the commit its catalog carries, never to the repo's head.
- `aequalyn-settings` persists `enabledPlugins` in `~/.config/aequalyn/settings.json`.

## Root gate (core side)

- `aequalyn-watchdog` (aequalyn-shell's `tools/watchdog/`) / `aequalyn-askpass` integrate with the shell's gate.
- Plugins declare `needsRoot` actions; the gate pins the caller via `SO_PEERCRED`.

## Plugin lifecycle notes for core maintainers

- Turning a plugin off runs `Component.onDestruction`: stop processes, give back what
  it changed, clear its host.
- Bar widgets owned by a plugin are not loaded while that plugin is off.
- See `aequalyn-shell/PLUGINS.md` for the authoring standard and `aequalyn-market`'s
  `docs/guidelines/plugin.md` for submission rules.

## Security

See `Security.md` (plugin root access, sandbox limits, tripwire) and
`aequalyn-shell/SECURITY.md`.
