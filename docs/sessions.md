# Sessions

Aequalyn is one desktop on three Wayland compositors, plus a console for games. Each system
installs the compositor(s) chosen in the installer standalone — the first of them
(Hyprland, then niri, then labwc) is also the session it boots into — and, only if chosen,
the gaming session beside it. The login screen lists what was installed; anything else can
be added later, without reinstalling, with `aequalyn install compositor <hyprland|niri|labwc|gaming>`.

| Login entry | Compositor | What it is |
| --- | --- | --- |
| **Aequalyn** | [Hyprland](https://hyprland.org/) | The full desktop: 38 window layouts, Floating workspaces with title bars, compositor blur and rounding, thirty lock screen designs |
| **Aequalyn (niri)** | [niri](https://github.com/YaLTeR/niri) | The desktop on a scrollable tiling compositor: windows in columns on an endless strip |
| **Aequalyn (labwc)** | [labwc](https://labwc.github.io/) | The desktop on a light, stacking compositor: windows float and snap to the screen's edges |
| **Aequalyn Gaming** | Hyprland | A console for the controller, every game on a slot of its own (see [Aequalyn Gaming](https://github.com/Aequalyn/aequalyn#aequalyn-gaming)) |

## What every session shares

![A terminal and Aequalyn FM](https://raw.githubusercontent.com/Aequalyn/aequalyn-shell/main/common/docs/screenshots/desktop-apps.jpg)

The shell is the same in each: the bar and docks, the control center (`Super + ,`), the
Store, the launchers, notifications, Aequalyn FM, Clipscape, Showcase, the window switcher,
Plume's cursor effects, Screens (`Super + O`) and the forty-odd plugins. So are your settings:
`~/.config/aequalyn/settings.json` holds the theme, wallpaper, colours, fonts, bar, docks and
plugins for all of them, and a change made in one session is there in the next.

The keys are the same too. Each session writes Aequalyn's key list into its compositor's own
format (Lua for Hyprland, KDL for niri, `rc.xml` for labwc), and every key calls the shell the
same way (`qs ipc call ...`). The Keyboard shortcuts page lists and edits them in each.

Each compositor gets its own copy of the shell, written for it (`~/.config/quickshell`,
`~/.config/quickshell-niri`, `~/.config/quickshell-labwc`), so nothing in one depends on how
another works. Before a session starts, `aequalyn-theme-resolve` reads your settings through
that session's list of what it can show, leaves out what it cannot (with a note in the log)
and checks the compositor's config, going back to the last good one when it fails.

What differs:

| | Hyprland | niri | labwc |
| --- | --- | --- | --- |
| Windows | 38 layouts, one per workspace, and Floating | scrollable columns; the layouts as columns | stacking, snapped to edges |
| Workspaces | numbered per screen | per screen, as niri keeps them | numbered, shared by all screens |
| Blur, rounding, window opacity | from the compositor | painted by the shell; no per-window rounding or opacity | painted by the shell; no per-window opacity |
| Lock screen | thirty designs (hyprlock) | the shell's lock | the shell's lock |
| Idle and sleep | hypridle | swayidle | swayidle |
| Cursor | hyprcursor | XCursor | XCursor |
| Window switcher previews | live pictures of the windows | the apps' icons | the apps' icons, one group of all windows |
| Screens (`Super + O`) | applied live | applied live, kept in niri's config | applied live with `wlr-randr`, set again at login |
| X11 apps | XWayland | xwayland-satellite | XWayland |

## Hyprland

The preselected default in the installer, and the session everything is made on first.
Hyprland's Lua config is
`~/.config/hypr/hyprland.lua`; Aequalyn's parts of it sit in `~/.config/hypr/aequalyn/` and
are replaced by updates, while your own lines go in `~/.config/hypr/aequalyn/user.lua`.

- **38 window layouts**, one per workspace and kept across reboots: 33 of Aequalyn's own,
  Hyprland's Dwindle, Master, Scrolling and Monocle, and Floating. `Super + L` steps through the ones you
  keep, `Super + Alt + L` shows them all.
- **Floating workspaces**: windows float freely with title bars (minimise, maximise, close),
  open at half the screen, and snap to zones with `Super + G`.
- **The compositor's own effects**: blur behind the bar, docks and panels, rounded corners,
  window opacity, and the thirty lock screen designs.
- **Screens below scale 1**: apps started from the desktop are scaled back up so they look as
  they would at 1, and X11 apps are drawn at the screen's own pixels so their text stays sharp.

## niri

[niri](https://github.com/YaLTeR/niri) lays windows out as columns on a strip that scrolls
sideways, and never shrinks a window to fit a new one in. Its config is
`~/.config/niri/config.kdl`; Aequalyn writes its parts beside it and leaves your own lines alone.

- **Columns**: a new window opens as a column beside the others, and the strip scrolls to it.
- **Aequalyn's layouts, in columns**: the Arranging page picks a layout per workspace as on
  Hyprland, and niri gets it as column widths, stacked windows and tabbed columns
  (`aequalyn-niri-layout`). Scrolling, niri's own way, is the default.
- **Workspaces** are niri's own, per screen, created as you need them; the bar shows them.
- **Look**: gaps, rounded corners and opacity come from the same settings as on Hyprland
  (`aequalyn-niri-apply` writes them into `look.kdl`); where niri has no per-window rounding or
  opacity, the shell paints its own surfaces instead.
- **Keys**: Aequalyn's keys are written into `keys.kdl` (`aequalyn-niri-keys`); yours go in
  `user-keys.kdl` and win (`aequalyn-niri-binds`).
- **Screens**: Screens (`Super + O`) applies a change at once and keeps it in niri's config
  (`aequalyn-niri-monitors`).
- **Idle and lock**: swayidle follows Lock and sleep's timeouts (`aequalyn-idle-niri`) and the
  shell's lock screen locks.
- **X11 apps** run through `xwayland-satellite`.
- **Cursor effects**: Plume follows the pointer through `aequalyn-pointer` (libinput, anchored
  by a screen capture); the theme and size come from `aequalyn-niri-cursor`.

## labwc

[labwc](https://labwc.github.io/) is a light, stacking compositor in the spirit of Openbox:
windows float, overlap and snap to the edges of the screen. It suits older or smaller machines
and people who like windows where they put them. Its config is `~/.config/labwc/rc.xml`, which
Aequalyn writes from your settings (`aequalyn-labwc-apply`).

- **Snapping**: drag a window to an edge or a corner, or use the snap keys, and it fills that
  half or quarter. Aequalyn's tiling layouts do not apply here.
- **Workspaces** are numbered and shared by all screens; the bar shows them and switches them
  (`aequalyn-labwc-workspaces`, through the ext-workspace protocol). A three-finger swipe on a
  touchpad moves between them (`aequalyn-gestures`; the user is put in the `input` group so
  it can read the touchpad).
- **Window decorations**: title bars and borders follow the theme's colours, and the control
  center has an editor for them (`aequalyn-labwc-theme`).
- **Live window border**: labwc's own borders are plain, so a small library
  (`variants/labwc/src/aequalyn-labwc-border.c`) is loaded into it at login and paints on them,
  only while a live border is chosen. It belongs to one wlroots series (0.20) and is left out
  with any other, and after a crash of labwc with it (`aequalyn-window-border`).
  Arch's labwc has a right of its own (`cap_sys_nice`) and nothing can be loaded into such a program, so
  while a live border is chosen the login starts a copy of it without that right
  (`~/.local/lib/aequalyn/labwc/labwc`, made again after an update).
- **Keys**: written into `rc.xml`; the Keyboard shortcuts page edits any of them and keeps your
  changes in `~/.config/labwc/aequalyn/keybinds.json`.
- **Window switcher**: `Alt + Tab` (or `Super + Tab`, as chosen) opens the same switcher as on
  Hyprland, with the apps' icons, since labwc does not let the shell take pictures of windows.
- **Screens**: Screens (`Super + O`) applies a change with `wlr-randr` and sets it again at
  every login (`aequalyn-labwc-monitors`).
- **Idle and lock**: swayidle follows Lock and sleep's timeouts (`aequalyn-idle-labwc`) and the
  shell's lock screen locks.
- **Cursor effects**: Plume follows the pointer through `aequalyn-pointer`; the theme and size
  come from `aequalyn-labwc-cursor`. The pointer does not hide by itself on labwc.

## Changing the session

At the login screen, pick the entry before you sign in; it is remembered for the next time.
Only the sessions that were installed are listed: the installer installs the chosen
compositor(s) — the `compositors` option (any of `hyprland`, `niri`, `labwc` in
`install.toml`) — and boots into the first of them (Hyprland, then niri, then labwc) when
you are signed in automatically; the gaming session only when it was chosen too.

To run a different one, install it afterwards instead of reinstalling the system:

```sh
sudo aequalyn install compositor <hyprland|niri|labwc|gaming>
```

This adds that compositor's packages and login entry; for a daily compositor it also makes
it the autologin session. The gaming session runs on Hyprland, so installing it brings the
Hyprland packages along too. Its configs and shell are staged into your home by the same
command, and `aequalyn-update` keeps whatever is installed up to date. Removing one again
works the same way with `sudo aequalyn remove compositor <hyprland|niri|labwc|gaming>`,
except the boot session and the last daily one can never be removed, and the ISO-installed
one only once another compositor is the boot session (protection then transfers to it).
A gaming-only system is never reachable: at least one daily compositor always remains,
with or without gaming.
Its files in your home are backed up to `~/.local/state/aequalyn/` and removed too.
