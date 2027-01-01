# Aequalyn

Aequalyn is an Arch Linux ISO and desktop built around a [QuickShell](https://quickshell.org/)
shell, with wallpaper-driven [matugen](https://github.com/InioX/matugen) colours applied
systemwide. It runs on [Hyprland](https://hyprland.org/), [niri](https://github.com/YaLTeR/niri)
or [labwc](https://labwc.github.io/) — the chosen ones are installed standalone in the
installer, and the others can be added later — and **Aequalyn Gaming**, when installed,
turns the same machine into a console for the controller.

![The desktop](https://raw.githubusercontent.com/Aequalyn/aequalyn-shell/main/common/docs/screenshots/desktop.jpg)

| Control Center | Theme picker |
| --- | --- |
| ![](https://raw.githubusercontent.com/Aequalyn/aequalyn-shell/main/common/docs/screenshots/control-center.jpg) | ![](https://raw.githubusercontent.com/Aequalyn/aequalyn-shell/main/common/docs/screenshots/picker-themes-grid.jpg) |
| **Store** | **Gaming console** |
| ![](https://raw.githubusercontent.com/Aequalyn/aequalyn-shell/main/common/docs/screenshots/store-plugins.jpg) | ![](https://raw.githubusercontent.com/Aequalyn/aequalyn-shell/main/common/docs/screenshots/gaming-console.jpg) |

- **Bar and docks** — a bar on any edge, its widgets in three regions (**left / center /
  right**) you reorder by dragging, with a quick panel under most of them. It is painted as
  a band, a pill, isles or a pebble per widget in 58 looks; up to 16 docks on each screen (4
  per edge), each on one screen or the same on several, wear the bar's look or one of 32 of
  their own, and 8 ensembles dress both at once. `settings.json` → `barStyle`, `~/.config/aequalyn/docks.json`.
- **Control center** (`Super + ,`) — every setting with a search over all of them, in five
  groups: **Look** (wallpaper, theme, panels, theme picker, text, fastfetch, screensaver,
  cursor, login screen), **Desktop** (bar, dock, notifications, media, clipboard, showcase,
  context menu), **Windows** (arranging, look, switcher),
  **Devices** (screens, sound, keyboard and mouse, shortcuts, Bluetooth, Wi-Fi, VPN,
  printers) and
  **System** (lock and sleep, clock, language, updates, backup, firewall, about). Backed by
  `~/.config/aequalyn/settings.json`.
- **Store** (`Super + Alt + S`) — plugins, themes, cursors, wallpapers and looks, apps from
  Arch, the AUR, Flathub and Snap, web apps, AI tools and AppImages. What others made comes
  from the [Market](https://github.com/Aequalyn/aequalyn-market): reviewed, and installed and
  updated only to the exact commit that was. `Super + I` and `Super + R` are quick choosers to
  install and remove.
- **Plugins** — more than forty, each on or off at once: launchers, notifications, Aequalyn
  FM (the file manager and every app's open and save dialogs), Clipscape clipboard, Showcase
  desktop widgets, media, window switcher, cursor effects, calculator, emoji, notes, timer,
  weather, system monitor and more. Others' plugins may bring a bar widget of their own. A
  watchdog restarts what crashes or hangs and turns off what keeps failing.
- **Lock screen and login screen** — thirty lock screen designs, and ten
  login screens for SDDM, Aequalyn's own (`assets/sddm`), in your theme's colours. Lock,
  display-off and suspend each have their own timeout (Lock and sleep);
  `Super + Shift + C` toggles Caffeine.
- **Themes and wallpapers** (`Super + T`, `Super + W`) — eight layouts per collection (slices,
  showcase, carousel, grid, filmstrip, radial, list, spotlight) with the whole shell previewing the theme
  under the cursor. Wallpapers can be static, cycle through the theme's backgrounds, run as a
  slideshow, follow the time of day, differ per workspace or play as video (`mpvpaper`), with
  awww transitions on every monitor. Colours follow the wallpaper or stay pinned to a theme,
  with a choice of matugen scheme, contrast and dark / light / auto.
- **Fonts** (`Super + Ctrl + .`) — one for the interface, one for code, or one for both,
  applied at once to the shell, GTK, Qt, kitty, fuzzel and every open foot window.
- **Quick looks** — the bar, the docks, the lock screen and the login screen change from a
  list: `Super + Ctrl + B / D / K / G`.
- **38 window layouts** — 33 of Aequalyn's own (Portrait, Landscape,
  Centerpiece, Stage, Theatre, four Galleries, four Diptychs, Triptych, Bento,
  Hero, Corner, Panels, Ultrawide, Mosaic, Spread, Ledger, Shelves, Masonry,
  Quadrant, Twin Columns, Strip, Column, Spiral, Fibonacci, Golden, Pinwheel,
  Cascade) plus Hyprland's Dwindle, Master, Scrolling and Monocle, and Floating. One per
  workspace, kept across reboots; `Super + L` steps through the ones you keep in the cycle,
  `Super + Alt + L` shows them all, `Super + G` snaps floating windows.
- **Universal clipboard** — `Super + C / V / X / A` copy, paste, cut and select all in every
  app (terminals get `Ctrl+Shift+C/V` automatically). `Super + Ctrl + V` opens the searchable
  history (text **and** images).
- **Screen capture** — screenshots (`Print`, `Super + Ctrl + S`) are saved to
  `~/Pictures/Screenshots` and open in an editor in your theme's look: arrows, text, blur,
  crop and more, then copy or save. The screen stands still while you choose. Recording (`Super + Ctrl + R`) saves to
  `~/Videos`; `Super + Alt + X` copies text off the screen.
- **Bluetooth** — adapter power, scanning, connect / disconnect / forget, and the **audio
  profile** (A2DP or HSP/HFP) of a connected headset.
- **Networks** — Wi-Fi with captive portals, hidden and enterprise networks (eduroam, also
  from the setup file a school gives out), a speed test, and **VPNs**: WireGuard and OpenVPN
  from a provider's file, with a switch in the quick panel and a lock on the bar while one is
  on.
- **Live window border** — `aequalyn-window-border`: the focused window's border flows through
  the theme's colours, on Hyprland, niri and labwc, and around apps in the gaming session.
- **Sound** — `aequalyn-sound`, through PipeWire: an equaliser with ready-made curves and ten
  bands, and noise removal for the microphone (RNNoise), for every app, set on the Sound page.
- **Printing** — `aequalyn-printing`, through CUPS: turned on from the Printers page, it finds
  printers on the network and on USB, adds them (no driver for most), and prints documents,
  pictures and text from Aequalyn FM's right-click menu; every app prints on the same printers.
- **System packages** — `aequalyn-pkg-updates`: the Updates page shows what waits in Arch and the
  AUR, Flatpak, Snap and your AppImages, updates one of them or all, and can tell you when there is
  something new. It never installs anything by itself.
- **Firmware updates** — `aequalyn-firmware`, through fwupd: the Updates page looks for new firmware
  for the computer and its devices when you ask, and installs only what their makers signed, one
  device at a time, with the charger in and the computer kept awake.
- **Report a problem** — `aequalyn-report`: Control Center → System gathers versions, crashes and
  warnings without your personal details, shows you all of it, and opens the form on GitHub or
  Discord to send it from. Without the desktop, `aequalyn-report save` does it in a text console.
- **Files your way** — Control Center → Files gives Aequalyn FM the look of the panels, the bar, a
  dock or the cursor, or its own, with its layout, effects and your own right-click actions.
- **A fast start** — `aequalyn-boot` measures every start against its targets and keeps the
  boot image to the graphics driver the screens need ([docs/boot.md](docs/boot.md)).
- **Snapshots** — `snapper` on Btrfs plus
  [`limine-mkinitcpio-hook`](https://aur.archlinux.org/packages/limine-mkinitcpio-hook) and
  [`limine-snapper-sync`](https://aur.archlinux.org/packages/limine-snapper-sync), so
  snapshots appear in the Limine boot menu. Both are pre-built into the ISO's offline
  repository. Control Center → Backup lists them, takes one, deletes several at once,
  and restores the one the session booted from (`aequalyn-snapshot-manager`, through the
  watchdog's approval window).
- **Colours** — one wallpaper change repaints the shell, Hyprland borders, kitty, foot,
  fuzzel, GTK 3/4, qt6ct, btop and the lock screen.
- **Sessions** — one shell and one set of settings on Hyprland, on niri (scrollable
  columns) or on labwc (light, stacking), installed as chosen (one or several) and switched
  at the login screen, with Aequalyn Gaming as an optional console session. See [Sessions](#sessions).
- **Installer** — offline or online, dual boot, LUKS2, Btrfs subvolumes, Limine, eight
  package profiles, config-first `install.toml`, a hardware proposal.

The full change log is the git history of this and the sibling repos
(`aequalyn-shell`, `aequalyn-installer`, `aequalyn-iso`, `aequalyn-pkgs`,
`aequalyn-themes`, `aequalyn-market`).

## Repositories

Aequalyn is split across the [Aequalyn](https://github.com/Aequalyn) organisation:

| Repository | What it holds | Installed to |
| --- | --- | --- |
| [aequalyn](https://github.com/Aequalyn/aequalyn) | `aequalyn-*` commands, default config, `install.sh` | `~/.local/bin`, `~/.config` |
| [aequalyn-shell](https://github.com/Aequalyn/aequalyn-shell) | Quickshell desktop: bar, up to 16 docks on each screen, control center, Store, lock screen, plugins | `~/.config/quickshell` |
| [aequalyn-themes](https://github.com/Aequalyn/aequalyn-themes) | Folder themes (palette + backgrounds) | `~/.local/share/aequalyn/themes` |
| [aequalyn-market](https://github.com/Aequalyn/aequalyn-market) | The Store's catalog of what others made | read by `aequalyn-store` |
| [aequalyn-installer](https://github.com/Aequalyn/aequalyn-installer) | `aequalyn-install` wizard, `aequalyn-detect`, `install.toml` | live ISO `/opt/aequalyn/installer` |
| [aequalyn-iso](https://github.com/Aequalyn/aequalyn-iso) | archiso profile, `aequalyn-iso-make`, `aequalyn-iso-test` | — |
| [aequalyn-pkgs](https://github.com/Aequalyn/aequalyn-pkgs) | Package lists, install profiles, PKGBUILDs, cached AUR builds | — |

This repository:

```
aequalyn/
├── bin/              -> ~/.local/bin           (aequalyn, aequalyn-wallpaper, aequalyn-themes, ...)
├── config/           -> ~/.config              (hypr, matugen, kitty, ...)
├── assets/           default wallpaper
├── docs/             architecture notes
├── migrations/       changes an update makes to an existing system
├── scripts/          generators (layout pictures, ...)
├── systemd/ plymouth/  units and the boot splash
├── tests/            python3 tests/test_<name>.py
├── install.sh        install Aequalyn into a home directory / /etc/skel
└── VERSION
```

`install.sh` finds the shell and themes next to this checkout
(`../aequalyn-shell`, `../aequalyn-themes`) or clones them.

## Sessions

The installer installs the chosen compositor(s) standalone — **Aequalyn** (Hyprland),
**Aequalyn (niri)** and/or **Aequalyn (labwc)** — plus **Aequalyn Gaming** when chosen, and the
login screen offers what was installed. To try another afterwards, install it with
`aequalyn install compositor <hyprland|niri|labwc|gaming>` (the gaming session brings
Hyprland with it) instead of reinstalling. They share the shell, the keys and
`~/.config/aequalyn/settings.json`; what differs is how windows are laid out and what the
compositor itself can draw:

| | Hyprland | niri | labwc |
| --- | --- | --- | --- |
| Windows | 38 layouts and Floating | scrollable columns | stacking, snapped to edges |
| Effects | blur, rounding, opacity | painted by the shell | painted by the shell |
| Lock screen | thirty designs | the shell's lock | the shell's lock |
| Config | `~/.config/hypr/hyprland.lua` | `~/.config/niri/config.kdl` | `~/.config/labwc/rc.xml` |

[docs/sessions.md](docs/sessions.md) describes each one; Aequalyn Gaming has its own section
below.

## Install onto an existing Arch system

**Recommended on a minimal Arch Linux**: a fresh install of the base system, with no other desktop on it.
Other Arch-based distributions (CachyOS, EndeavourOS, Manjaro and the like) ship their own
kernels, repositories and defaults, so Aequalyn on them is not guaranteed to work as intended
for now.

```sh
git clone https://github.com/Aequalyn/aequalyn.git
cd aequalyn
./install.sh                 # installs into $HOME
qs -n -d                     # start the shell
aequalyn-theme ~/Pictures/Wallpapers/beach.jpg
```

Dependencies: `quickshell`, `matugen`, `awww`, `hyprland`, `jq`, `brightnessctl`,
`playerctl`, `ttf-jetbrains-mono-nerd`, plus the Qt6/GTK runtime; for the other sessions
`niri`, `xwayland-satellite`, `labwc`, `wlr-randr`, `swaylock` and `swayidle`, and for Aequalyn
Gaming `gamescope` (and Steam for its games). `install.sh` installs the shell for all three compositors. See
`aequalyn-pkgs` (`lists/desktop-common.packages` and the three `lists/compositor-*.packages`);
in the assembled ISO tree they are under `packages/`.

## Updating and migrations

```sh
aequalyn-update                 # get the newest Aequalyn and shell, re-apply, run pending migrations
aequalyn-update --channel edge  # switch channel (kept in your settings), then update
aequalyn-update --back          # go back to the version before the last update, settings untouched
```

**An update can't leave your computer broken.** The version that works is kept before anything changes.
An update that fails, is stopped, loses power or doesn't come up puts every file back by itself: at once,
at the next login, or before the login screen of the next start. There is nothing to turn on, and no way
to turn it off (`aequalyn-safe`; `tests/test_safe_update.py` breaks updates in all of those ways).

There are two channels, `updateChannel` in `~/.config/aequalyn/settings.json` (also on the
Control Center's Updates page):

- **stable** (the default), for everyone: the newest release (every `A.B.0.0`, and any
  version marked released, as for an ISO), its tag on every repository (see Versions
  below). The first one is 0.1.0.0.
- **edge**, for development: `main` of every repository, as soon as it is pushed.

Switching to edge saves your settings first; switching back to stable returns to the
newest release and puts those settings back, so nothing from edge stays (VERSIONING.md).

Changes that have to touch an existing system (removing old files, stopping a
service, fixing config) live in `migrations/`, named by date and number, for
example `migrations/20261116-2.sh`. `aequalyn-update` downloads the newest
Aequalyn, then runs every migration not yet recorded in
`/var/lib/aequalyn/migrations.done`, in name order, as root. Each one runs once.

The Hyprland files people may edit (`environment.lua`, `input.lua`, `keybinds.lua`) are brought
up to date only while they are still exactly a version Aequalyn shipped
(`config/hypr-shipped.txt`); one you changed is left as it is.

A migration exits `0` when done, or `3` to be tried again on the next update
(for example while a package it needs is still missing). Any other exit code
stops the update, and the migration runs again next time.

To run one by hand:

```sh
curl -fsSL https://raw.githubusercontent.com/Aequalyn/aequalyn/main/migrations/20261116-2.sh | sudo bash
```

Migrations must be safe to run twice: check first, then change.

## Versions

Aequalyn has one version for all of its repositories, `A.B.C.D-N`
([VERSIONING.md](VERSIONING.md)): C moves when a publish brings features, D when it brings
only bug fixes, `-N` when it brings only small changes (wording, translations, docs, a
rebuild); A and B are decided milestones. A version is a publish, not a commit; the commit
types (`feat`, `fix`, `style`, `build`, ...) decide which part moves. Every version and the
commits it brought are in [CHANGELOG.md](CHANGELOG.md); the 0.0.x versions are the history
read as the versions it would have shipped as. `VERSION` is the one installed, shown on the
Control Center's About page.

```sh
scripts/version.py              # this build: the last version, +commits since it
scripts/version.py write        # refresh CHANGELOG.md and VERSION
scripts/version.py publish      # the next version from the commits since the last one
```

## Build the ISO

Only want to install it? [Download the newest ISO](https://aequalyn.com/iso/latest), one file;
every release is also on [GitHub](https://github.com/Aequalyn/aequalyn-iso/releases), in parts.

To build your own, see [aequalyn-iso](https://github.com/Aequalyn/aequalyn-iso):

```sh
sudo ./bin/aequalyn-iso-make        # uses sibling checkouts of the other repos
```

The ISO boots into the live Aequalyn desktop (user `live`). Run `sudo aequalyn-install`
(or `Super + I`) to install, `sudo aequalyn-repair` to chroot into an existing
system, or `aequalyn-install --detect` to see the hardware proposal.

Boot it in a VM (requires `qemu-full` + `edk2-ovmf`):

```sh
./bin/aequalyn-iso-test                 # newest aequalyn-*.iso, UEFI + KVM + virtio-gpu
RAM=8192 CPUS=6 ./bin/aequalyn-iso-test
```

## Installer contract

`installer/install.toml.example` documents every option. The agent (L1) proposes
a config, the user sees it as a list of differences and approves or edits it,
and `aequalyn-install --config install.toml` applies it identically every time.
Everything works without AI.

## AI and development tools

The Store's **AI tools** page can install, update and remove Claude Code, Codex CLI,
GitHub Copilot CLI, Antigravity CLI, OpenCode, Qwen Code, Kilo Code CLI, Cline CLI, Crush
and Amp CLI for the current user. They come from their publishers (npm, or the vendor's own
installer) and live under `~/.local/share/aequalyn/ai-tools`; their commands are linked into
`~/.local/bin`. The npm ones need Node.js and npm. Sign-in and configuration stay with each
provider. **Super + Alt + A** chooses the default browser, terminal, file manager, text and
video apps, and the AI coding tool.

The same manager is available in a terminal as `aequalyn-ai-tool list`,
`aequalyn-ai-tool install codex`, `aequalyn-ai-tool update codex`,
`aequalyn-ai-tool remove codex`, and `aequalyn-ai-tool set-default opencode`.
Removing a tool leaves its settings and
sign-in data in place. The optional Developer profile includes programming
languages, mise, npm and uv; the Store can add packages to an existing system.

## Aequalyn Gaming

The greeter also offers **Aequalyn Gaming**: a console for the controller instead of a
desktop. It is Hyprland with its own configuration (`~/.config/aequalyn/gaming/hyprland.lua`,
yours in `~/.config/aequalyn/gaming-user.lua`), the same screens, theme and wallpaper, and the
shell showing only the console and what it opens (control center, Store, themes).

- **Games**: Steam's and every app filed as a game. A game that is not Steam's runs in
  gamescope at the screen's size.
- **Five at once**: each game or launcher gets a slot, 1 to 5, a workspace of its own. When
  a game ends, the console comes back; when the console is closed, the game shown last comes
  back. Five apps can be open as well; the Playing tab lists both, A shows one, X closes it.
- **Apps on the other screen**: with two screens, Settings → Apps on the other screen keeps
  the games on the console's screen and opens the apps on the other one. With one screen,
  the apps show where the games do.
- **The controller drives everything**: `aequalyn-pad` types its buttons as keys while the
  console is open (A Enter, B back, X close a game, LB/RB tabs), and the Guide button opens
  the console over a game. Bluetooth, Wi-Fi, sound, screens, theme and wallpaper are in
  its Settings.
- **An on-screen keyboard**: Y opens it (or Settings → On-screen keyboard), over the console,
  the Store or the control center, and it types into what has the keyboard (a Wi-Fi password,
  a search). A chooses a key, B closes it, Select erases, X is a space, LB Shift, RB symbols,
  Start Enter.
- **Apps with the controller**: over an app the left stick is the pointer, the right stick
  scrolls, A clicks, X right-clicks, B is Escape and LB/RB switch apps. A on a text field (a
  browser's address bar, YouTube's search) brings the on-screen keyboard up at the foot of that
  app's screen (a page that puts the cursor in a field as it loads does not); Send types Enter.
- **Launchers**: Heroic, Lutris, Bottles, an emulator and the rest open from the Launchers tab
  as a window on their slot. Closing one (X in Playing, or its window when it would stay in
  the tray) ends it with all it started and frees the slot.
- **Your look**: the console wears what you choose in Control Center → Look → Gaming console,
  from any desktop: the look of the panels, the bar, the first dock or its own, and the colors
  of the theme, the bar, the dock or your own, with the covers, text size and wallpaper. Its
  Settings tab goes through the looks and colors with a controller.
- **Controller, or keyboard and mouse**: the console shows the buttons of what you use and
  switches as soon as you pick up the other; the pointer hides until the mouse moves.

```
aequalyn-game list                 # the games it finds
aequalyn-game run steam:620        # start one on a free slot
aequalyn-game run -- supertuxkart  # any command, as a game
aequalyn-game state                # what runs in each slot, and the apps open
aequalyn-game screen --split on    # the apps on the other screen (two screens)
```

Keys for a keyboard: Super + Tab (or Escape) the console, Super + 1 to 5 a slot, Super + Q
closes a game, Super + , settings, Super + Shift + E logs out.

## Keybinds

| Key | Action |
| --- | --- |
| `Super + Return` | Terminal |
| `Super + D` | App launcher |
| `Super + Space` | Programs menu: browse applications and CLI tools by category |
| `Super + ,` / gear in bar | Control center |
| `Super + Alt + S` | Store |
| `Super + I` / `Super + R` | Install / remove chooser (the installer on the live ISO) |
| `Super + E` / `Super + Alt + F` | File manager / Aequalyn FM |
| `Super + B` | Browser |
| `Super + Ctrl + B` / `D` / `K` / `G` / `C` / `W` | Quick looks: bar / docks / lock screen / login screen / cursor / Showcase |
| `Super + Ctrl + M` | Quick looks: one look everywhere |
| `Super + Ctrl + .` | Fonts |
| `Super + /` | Key hints |
| `Super + Alt + K` | Keyboard shortcuts page |
| `Super + F1` / `Super + Alt + H` | Manual / Welcome |
| `Super + Alt + A` | Default apps |
| `Super + Shift + Space` | Command palette |
| `Super + G` | Snap layouts |
| `Super + Ctrl + Shift + L` | Lock |
| `apps-menu` Arch logo in bar | App launcher |
| `Super + T` / `Super + Ctrl + Shift + Space` | Themes and wallpapers: themes |
| `Super + W` | Themes and wallpapers: wallpapers |
| `Super + Shift + W` | Wallpaper: change it over time |
| `Super + Ctrl + Space` | Next wallpaper |
| `Super + L` / `Super + Shift + L` | Next / previous window layout |
| `Super + Alt + L` | Arranging windows: every layout |
| `Super + Ctrl + L`, then `1`–`9` | Dwindle, Scrolling, Master, Portrait, Landscape, Centerpiece, Diptych Left, Diptych Right, Mosaic |
| `Super + Ctrl + L`, `0`, then `1`–`0`, `-`, `=` | Strip, Column, Spiral, Gallery Right, Gallery Bottom, Gallery Left, Gallery Top, Spread, Diptych Top, Diptych Bottom, Triptych, Bento |
| `Super + Z` | Make the focused window the main one |
| `Super + ←/→/↑/↓` | Focus the nearest window that way |
| `Super + Shift + ←/→/↑/↓` | Swap with the nearest window that way |
| `Alt + Tab` / `Alt + Shift + Tab` | Step through the windows; let go of Alt to make that one the main window |
| `Super + Ctrl + ←/→` | Swap the focused window with the previous / next in the layout |
| `Super + -` / `=` | Main pane larger / smaller, held to keep going (`Alt`: finer, `Ctrl`: coarser) |
| `Super + O` / `Super + Shift + O` | Display manager / read the screens again |
| `Super + C` / `V` / `X` / `A` | Universal copy / paste / cut / select-all |
| `Super + Ctrl + V` | Clipscape clipboard history (search, pins, previews) |
| `Super + Shift + C` | Caffeine (idle inhibit) |
| `Super + Shift + V` | Toggle floating |
| `Super + Ctrl + R` / `Super + Shift + R` | Start or stop recording |
| `Print` / `Super + Ctrl + S`, `Shift + Print` / `Super + Ctrl + Shift + S` | Screenshot: a part, the whole screen |
| `Super + Alt + X` | Copy text off the screen |
| `Super + Shift + P` | Pick a colour on the screen |
| `Super + Alt + C` / `Super + .` / `Super + Alt + N` / `Super + Alt + T` | Calculator / emoji / notes / timer |
| `Super + Shift + Escape` | System monitor |
| `Super + N` / `Super + Shift + N` | Dismiss notifications / do not disturb |
| `Super + Ctrl + N` | Notification history |
| `Super + M` | Minimize the window, or bring the minimized ones back |
| `Super + Shift + M` | Power menu |
| `Super + Q` | Close window |

> They are in `config/hypr/keybinds.lua` and `config/hypr/aequalyn/keys.lua`; Keyboard shortcuts in the control center changes them. Many actions are also available via `qs ipc call ...`.

## Wallpapers and themes from the command line

```sh
aequalyn-wallpaper next                     # Super + Ctrl + Space
aequalyn-wallpaper mode slideshow           # static | theme | slideshow | daytime | workspace | live
aequalyn-settings set .wallpaper.interval 15
aequalyn-wallpaper generate aurora          # paint one from the current palette
aequalyn-themes list
aequalyn-themes set tidal
aequalyn-settings set-str .palette.scheme scheme-expressive
```

```sh
aequalyn-fastfetch list                     # Fastfetch's logos: ae, aequalyn and Arch Linux
aequalyn-fastfetch set wordmark-braille --color cyan   # also Control Center → Look → Fastfetch
aequalyn-fastfetch color default            # the text logos in the terminal's own text colour
aequalyn-fastfetch position right           # auto | left | right | top | bottom: where the logo goes
aequalyn-fastfetch run                      # Fastfetch with a right-hand logo kept beside the details
                                            # (typing fastfetch in bash or zsh does this while the logo is right)
aequalyn-fastfetch color theme              # the theme's own accent, painted again on every theme change
aequalyn-fastfetch gradient theme --direction diagonal   # or aurora, sunset, ocean, ember, forest, candy, off
aequalyn-fastfetch gradient custom '#4fc1b0' '#9b8cff'   # a gradient of your own colours
```

```sh
aequalyn-layout list                        # all 38, including Floating
aequalyn-layout set portrait                # focused workspace
aequalyn-layout set floating --workspace 2  # windows you place yourself
aequalyn-layout set mosaic --workspace 3
aequalyn-layout cycle portrait mosaic spiral dwindle   # what Super + L goes through
aequalyn-layout option pane 0.66
```

![Every layout with five windows](docs/layouts/all-layouts.jpg)

![The same layouts with nine windows](docs/layouts/nine-windows.jpg)

Everything the picker does goes through these commands, so a keybind, a script
or an agent gets the same result as the picker.

## Credits

[nightdevil00](https://github.com/nightdevil00) contributed to the code here.

The shell began from [quickshell-config](https://github.com/doannc2212/quickshell-config) by
doannc2212, whose theme collection drew on [Tokyo Night](https://github.com/enkia/tokyo-night-vscode-theme),
[Catppuccin](https://github.com/catppuccin/catppuccin), Bearded Theme and
[MonkeyType](https://monkeytype.com/)'s community themes.

## License

This project is licensed under the GNU General Public License v3.0 (GPL-3.0).
See [LICENSE](LICENSE) for the full text.

## Documentation

- `Security.md` — security model and concerns.
- `SKILL.md` — development/install skill reference.
- `PLUGINS.md` — plugins (core side).
- `THEMES.md` — themes (core side).
- `docs/sessions.md` — the Hyprland, niri and labwc sessions, what they share and what differs.
- `docs/login-screens.md` — the ten login screens, and adding your own.
- `docs/boot.md` — how long starting takes, and how it is kept short.
- `docs/virtual-machines.md` — running Aequalyn in GNOME Boxes, VirtualBox and VMware Workstation.
- `docs/architecture.md`, `docs/lock.md`, `docs/floating.md` — how it works inside.
