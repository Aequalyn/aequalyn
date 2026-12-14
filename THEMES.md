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
  `themes/aequalyn.theme.css`), Zed (`themes/aequalyn.json` plus one static
  file per installed folder theme, selected via `settings.json`) and VS Code
  & friends (`workbench.colorCustomizations` + token/semantic colours in
  `User/settings.json`). Called by `aequalyn-apply-palette` and by
  `aequalyn-theme`; gated by `appearance.themeApps` (off cleans up and
  restores the backed-up settings in
  `~/.local/state/aequalyn/app-themes-backup.json`). `--cleanup` forces
  cleanup, `--all-installed` regenerates the static Zed picker files.
- `aequalyn-wallpaper ...` — wallpaper modes (static, theme, slideshow, daytime,
  workspace, live).

## Config

- `~/.config/aequalyn/settings.json` — appearance/palette settings.
- `~/.config/quickshell/theme.conf` — `theme:<id>` or `wallpaper`.
- `~/.config/aequalyn/current/theme` — symlink to active theme folder.
- `~/.config/hypr/aequalyn/colors.lua` — window-border colours.

## Security

- Arbitrary Git theme install supply chain (`aequalyn-themes install <url>`).
- Path traversal in `aequalyn-themes remove <id>` (validate ids).
- QML palette strings interpolated into shell commands (sanitize to hex).
- See `Security.md` and `aequalyn-shell/SECURITY.md`.
