# Aequalyn — themes (core side)

The core repo ships theme application commands and config; the theme *format* and the
shell's theme provider live elsewhere. See `aequalyn-themes` and
`aequalyn-shell/THEMES.md`.

## Commands

- `aequalyn-theme <image>` — apply a wallpaper and regenerate the palette systemwide
  (shell, Hyprland, GTK, Qt, terminals, btop, hyprlock).
- `aequalyn-themes list|set|install|remove` — manage folder themes.
- `aequalyn-apply-palette` — apply a palette to terminals/lock screen/etc.
- `aequalyn-app-themes` — apply the same 13-key palette to Vesktop (Vencord
  `themes/aequalyn.theme.css`), the official Discord (the same CSS in
  `~/.config/Vencord/themes/`, enabled in `~/.config/Vencord/settings/`; the
  Flatpak client's Vencord dir too when present), Zed (`themes/aequalyn.json`
  plus one static file per installed folder theme, selected via
  `settings.json`) and VS Code & friends (`workbench.colorCustomizations` +
  token/semantic colours in `User/settings.json`). Called by
  `aequalyn-apply-palette` and by `aequalyn-theme`; gated by
  `appearance.themeApps` (off cleans up and restores the backed-up settings
  in `~/.local/state/aequalyn/app-themes-backup.json`, and unpatches Discord
  via `aequalyn-discord-patch --unpatch`). `--cleanup` forces cleanup,
  `--all-installed` regenerates the static Zed picker files. `--list` prints the
  installed apps it can colour as JSON; `appearance.themeAppsOff` names the ones
  left out, which get their own settings back.
- `aequalyn-app-themes-more` — the rest of the apps, loaded by the one above:
  Alacritty, Ghostty, Konsole, Xfce Terminal, tmux, Zellij, bat, Helix, Neovim,
  cava, Zathura, qutebrowser, Thunderbird, Obsidian,
  OBS Studio and KDE's apps outside Plasma. Each app's colours are a file of
  their own named aequalyn; the user's config gets one marked block or one
  changed line. To add an app, write its `apply` and `cleanup` there, add it to
  `APPS` and to `tests/test_app_themes_more.py`, which checks that turning it
  off gives every file back byte for byte.
- `aequalyn-app-themes-studio` — the apps with a theme format of their own, loaded the
  same way: GIMP 3, darktable, Blender (a startup script recolours its dark theme, also
  while it is open), mpv, VLC, Telegram (a theme file the user picks once), Element, and
  JetBrains IDEs and Android Studio from 2024.1 on (a small plugin). Tests:
  `tests/test_app_themes_studio.py`.
- `aequalyn-browser-theme` — Firefox and its relatives (`chrome/aequalyn.css`) and the
  Chromium browsers (a managed policy), under `appearance.themeBrowser`.
- `aequalyn-terminal-cursor` — the light, trail and halo around the text cursor in kitty and
  Ghostty, and the cursor's shape and colour in Rio, Alacritty, foot and WezTerm, from
  `terminalCursor` (off until turned on). `cleanup` takes it out of every file again.
- `aequalyn-foot-live` — gives open foot windows the colours of `foot.ini` and what it includes
  (and with `--cursor` the cursor's shape and blinking) by escape codes, for foot reads its
  settings only as it starts. Run after every palette. Tests: `tests/test_foot_live.py`.
- `aequalyn-reopen` — after a theme change, opens the apps that read their colours only at
  start again, on their own workspace and only when nothing open would be lost;
  `appearance.themeReopen` turns it off, `aequalyn-reopen plan` shows what it would do.
- `aequalyn-discord-patch` — get Vencord into the official Discord so the
  fan-out above can theme it, the way the official Vencord Installer does:
  the dist files in `~/.config/Vencord/dist/` plus a tiny `app.asar`
  requiring them (`app.asar` → `_app.asar`). Discord's updater replaces
  `app-<version>` wholesale, so `aequalyn-launch` re-checks (and re-patches)
  at every Discord launch; fail-soft to stock when offline or Discord is
  already running. `AEQUALYN_DISCORD_NO_PATCH=1` opts out.
- `aequalyn-wallpaper ...` — wallpaper modes (static, theme, slideshow, daytime,
  workspace, live).

## Config

- `~/.config/aequalyn/settings.json` — appearance/palette settings.
- `~/.config/quickshell/theme.conf` — `theme:<id>` or `wallpaper`.
- `~/.config/aequalyn/current/theme` — symlink to active theme folder.
- `~/.config/hypr/aequalyn/colors.lua` — window-border colours.
- `~/.config/aequalyn/hooks/palette.d/` — your own executables, run after every palette
  change with the palette as JSON on stdin; `hooks/fonts.d/` runs after a font change.
  For things only your machine has; a failing hook never stops the theme.

## Security

- Arbitrary Git theme install supply chain (`aequalyn-themes install <url>`).
- Path traversal in `aequalyn-themes remove <id>` (validate ids).
- QML palette strings interpolated into shell commands (sanitize to hex).
- See `Security.md` and `aequalyn-shell/SECURITY.md`.
