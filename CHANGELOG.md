# Changelog

Aequalyn is numbered by its days until 0.1.0, its first release: each day something was
committed to one of its repositories is the next 0.0.x. Written by `scripts/changelog.py --write`.

## 0.0.26 - 2026-12-07

### Added

- **keys** (core): bind Super + Alt + H to the welcome guide on niri and labwc
- **store** (core): run the gate's pacman in a pseudo-terminal so its full terminal output reaches the Store
- **store** (core): add an outdated command and make update-all update only what has a newer commit
- **welcome** (shell): port the welcome guide to niri and labwc, with each compositor's own keys
- **store** (shell): run several installs at once in tabs of a live panel that can be made small or large again
- **notifications** (shell): show notification history as a central panel over the blurred desktop with its views as tabs
- **kit** (shell): draw the central panels' chips and the Applications menu's categories as one shared tab row
- **watchdog** (shell): stream a Store package run's output as it prints with exec-root --stream

### Fixed

- **migrations** (core): add Super + Alt + H for the welcome guide to existing installs' keybinds.lua
- **store** (shell): center the text and placeholder of the Store's text fields and give them a focused look
- **store** (shell): offer Update all on the Updates page only for what has a newer commit, with a check again button

### Documentation

- **changelog** (core): add 0.0.24, 0.0.25 and 0.0.26 and set the version to 0.0.26

## 0.0.25 - 2026-12-06

### Added

- **migrations** (core): bring the Horizon boot splash to existing installs, keeping each machine's boot timing
- **plymouth** (core): make the boot splash Horizon, the aequalyn name over waves the boot lights up, with the disk password in the login screens' field
- **webapp** (core): open Firefox-based web apps in the browser's own profile so every browser shares its sessions and cookies with its web apps
- **webapp** (core): open Chromium web apps in the browser's own profile so they share its sign-ins, and let each web app pick its own browser
- **sddm** (core): give Aequalyn Dawn a night palette like the other login screens and let it follow every theme
- **sddm** (core): give the Aequalyn login screens the desktop theme's colours, kept across updates, and mend the preview's broken lines
- **sddm** (core): rebuild the login screen as Aequalyn Main and add nine animated Aequalyn login screens, each with its own layout
- **brand** (core): add the ae, ae horizon and aequalyn logos in white on transparent, with square versions for avatars
- **store** (shell): pick the browser each web app opens in from Store web apps, beside the default browser
- **look** (shell): follow the theme's colours on the Aequalyn login screens, with a switch on the Login screen page
- **team** (site): list testing among Trefty's areas
- **team** (site): list the website among qempexe's areas
- **team** (site): add Trefty as a member for virtual machines and the core desktop
- **news** (site): tag every post and search and filter the news by word or tag, from the news page and the footer

### Changed

- **site** (site): take the news tags and search out of the footer

### Fixed

- **lock** (core): read the design list whole before checking the chosen design so every hyprlock design locks as itself instead of as Classic
- **launch** (core): keep Chromium-based browsers on Wayland below scale 1 with WaylandUiScale so their web apps keep their own window ids
- **webapp** (core): run each Chromium web app in its own profile seeded with the browser's sign-ins so it keeps its own dock icon under X11 too
- **webapp** (core): stop passing --class to Chromium so the browser's own windows no longer group under the web app in the dock
- **migrations** (core): install the new Aequalyn login screens in the same update that brings them
- **brand** (core): keep only the ae and aequalyn logos, without the lines under the mark
- **look** (shell): drop the note that Aequalyn Dawn follows light themes only, now that it follows every theme
- **news** (site): open every tag as its own news/tag page and show the posts a search brings back
- **site** (site): give the text pages the same side margins as the Market and docs on every screen
- **site** (site): keep the footer's bottom line inside the page width like the rest of the footer

### Documentation

- (core): match the keybinds, package lists, shell paths and helper names to the code
- **store** (shell): say every browser's web apps share its sessions and cookies, and that Firefox-based ones open as browser windows
- **shell** (shell): describe the per-session variant trees in the layout and skill
- **news** (site): write out every post in full and add nine posts on the latest releases
- **ci** (site): say the Market's rebuild signal needs its SITE_DISPATCH_TOKEN secret
- **site** (site): name the themes and wallpapers picker and list every repository to report problems to

## 0.0.24 - 2026-12-05

### Added

- **session** (core): render in software inside VirtualBox and VMware
- **migrations** (core): set up VirtualBox and VMware guests on existing installs
- **install** (installer): give VMware guests software GL as well
- **install** (installer): set up VM guest tools inside VirtualBox and VMware

### Fixed

- **update** (core): clone /usr/share/aequalyn back when it is missing and re-apply the desktop
- **watchdog** (shell): let an in-process Store plugin's needsRoot ride the gate
- **install** (installer): name the BIOS Boot Partition in one parted argument so its name is kept whole
- **install** (installer): create the BIOS Boot Partition Limine needs on legacy BIOS
- **install** (installer): draw the wizard in software inside VirtualBox and VMware

### Documentation

- **vm** (core): describe the guest tools on the live ISO and the BIOS boot partition
- **vm** (core): recommend the disk install for daily use and state how well each VM runs Aequalyn
- **install** (core): recommend a minimal Arch and note the automatic VM guest tools
- **vm** (core): describe running Aequalyn in GNOME Boxes, VirtualBox and VMware Workstation
- **install** (installer): note the full-disk install and BIOS boot partition on legacy BIOS
- **site** (site): present virtual machines as a way to test and the disk install for daily use
- **site** (site): give the ISO's size as about 8 GiB in five parts and recommend a minimal Arch
- **site** (site): add a Virtual machines page and link it from the home page

## 0.0.23 - 2026-12-04

### Added

- **themes** (core): accept a theme's borderColors beside its palette as well as inside it, the palette's winning
- **aequalynfm** (shell): mirror whole app on Move sidebar to left
- **notifications** (shell): add a bar bell that counts new notifications and opens its own quick panel in every session
- **site** (site): add a Sessions section to the home page, fade its hero's compositor through niri, labwc and Gaming every five seconds and update its numbers
- **deploy** (site): send the site over HTTPS in signed batches to its own receiver when DEPLOY_KEY is set
- **site** (site): serve the site at aequalyn.com
- **site** (site): send a Content-Security-Policy, HSTS and cross-origin headers, refuse hidden and source files and redirect www to the bare domain

### Changed

- **install** (installer): pre-read the login screens' themes too, each part only while it fits in half the free memory
- **install** (installer): install NVIDIA's prebuilt open driver, build the initramfs once through Limine and take no snapshots while installing
- **install** (installer): read the bundled packages into memory at idle priority while the wizard is filled in
- **install** (installer): build the initramfs once, check package names in one listing, cache fonts in the new system and log each step's elapsed time
- **site** (site): move the inline scripts into files so every page runs under a script policy without inline code

### Fixed

- **webapp** (core): open web apps from the dock again by keeping Chromium's options off aequalyn-webapp and giving them to its browser
- **update** (core): keep going when no gaming controller reader is running instead of stopping at the shell restart
- **floating** (core): size only the windows the floating sweep floats so menus, popups and dialogs keep their own size
- **media** (shell): skip the bar's tooltip calls in the media controls when the bar has none
- **site** (site): give small links a finger-sized tap area on touch screens
- **site** (site): hide the closed theme picker from taps, the keyboard and screen readers
- **site** (site): close the phone menu on a tap outside it or on one of its links
- **market** (site): turn the carousel with a finger swipe without taking the tap that ends it
- **site** (site): open the link or button a picture belongs to instead of enlarging the picture
- **site** (site): stop the closed phone menu's invisible Market links from catching taps meant for the page
- **build** (site): take a built-in theme's borderColors from beside its palette too
- **deploy** (site): ignore spaces and newlines around the deploy key on both ends
- **api** (site): hide PHP errors, count IPv6 clients by their /64 and cap the contact form per day under a lock
- **docs** (site): rebuild raw HTML in Markdown from an allow-list, keep only safe link schemes and escape quotes in alt text
- **api** (site): count views and hearts and limit writes per address as well as per cookie, and read the counters under a lock
- **build** (site): link community items only to https addresses and keep only hex commits and numeric issues
- **site** (site): keep the Market's view switcher in the toolbar's last track so its last button is never clipped
- **market** (site): apply the night and day filter only to themes, check the filters in the address and show No preview for items without one

### Documentation

- **changelog** (core): add the faster NVIDIA, boot image and snapshot-free install to 0.0.23
- **changelog** (core): add the website's phone fixes to 0.0.23
- **changelog** (core): add the faster install to 0.0.23
- **changelog** (core): add web apps opening from the dock again to 0.0.23
- **changelog** (core): add the border gradient beside a theme's palette to 0.0.23
- **changelog** (core): add the update's controller check fix to 0.0.23
- **changelog** (core): add the sessions documentation and the site's Sessions pages to 0.0.23
- **sessions** (core): describe the Hyprland, niri, labwc and gaming sessions and what they share and do differently
- **changelog** (core): add the signed HTTPS deploy and the site going live on aequalyn.com to 0.0.23
- **changelog** (core): add the site's security hardening and its move to aequalyn.com to 0.0.23
- **changelog** (core): add the media tooltip fix and the Market's site fixes to 0.0.23
- **changelog** (core): add the bar's notification bell to 0.0.23
- **changelog** (core): start 0.0.23 with menus and popups keeping their own size on floating workspaces
- **dev** (shell): name labwc in the build, run and check scripts' usage
- **shell** (shell): describe the three compositor variants and labwc as it ships, and drop the duplicate labwc.md
- **readme** (installer): say which sessions an install gets and what the compositor option chooses
- **site** (site): add pages for the sessions, Hyprland, niri, labwc and Aequalyn Gaming and name all three compositors
- **readme** (site): describe the EasyHost setup and the signed HTTPS deploy
- **readme** (site): explain how to put the site on EasyHost or any cPanel host and what keeps it secure
- **readme** (site): describe how the Market's counters count views, copies and hearts

### Maintenance

- **deploy** (site): upload over FTP with TLS through lftp, trying explicit then implicit TLS and refusing plain FTP unless allowed
- **deploy** (site): pin the FTP upload action to the commit of v4.3.5

## 0.0.22 - 2026-12-03

### Added

- **pad** (core): drive an app with the controller as a pointer so a click on a text field brings the on-screen keyboard
- **gaming** (core): run five games or launchers and five apps at once, and open the apps on the other screen when there are two
- **pad** (core): bring the on-screen keyboard up by itself when an app's text field takes the keyboard and let the controller type and send on it over apps
- **pad** (core): run the terminal's command with A, name the on-screen keyboard's Enter key Send and switch apps with LB and RB
- **gaming** (core): add aequalyn-game cycle to focus the next or previous app on the console's workspace
- **gaming** (core): float the console's terminal so the console can put it inside its Settings tab
- **labwc** (core): bind Alt or Super + Tab to the window switcher from its Shortcut setting, and labwc's own switcher when it is off
- **niri** (core): leave Alt + Tab to the window switcher's own altscape.kdl, and to niri's switcher when it is off
- **monitors** (core): list, apply live and keep the screens on niri and labwc for the full Super + O manager, restoring labwc's at login
- **cursor** (core): write the cursor theme, size and hiding to niri's and labwc's own config and reload it live
- **pointer** (core): add aequalyn-pointer, which reports the pointer's position on labwc through cursor capture and on niri through libinput anchored by screencopy
- **keybinds** (core): open the welcome guide with Super + Alt + H
- **version** (core): number each day of work 0.0.x until the 0.1.0 release, with a changelog of every day
- **gaming** (core): list Steam and emulators with the launchers and ROMs with the games, hide a launcher's window behind its game, pick the session's screen or mirror it, and open apps with their own icons
- **pad** (core): write which controller was pressed last, a PlayStation, an Xbox or another, for the console's button hints
- **console** (shell): list five game slots and the apps open in the Playing tab and add a setting to put the apps on the other screen
- **console** (shell): tell the controller when an app has the screen so LB and RB can switch between the apps
- **altscape** (shell): give niri and labwc Hyprland's full Alt + Tab window switcher, with its twelve layouts, Shift to go back, switch on release and Window switcher page
- **monitors** (shell): give niri and labwc the same Super + O monitor manager and Screens page as Hyprland
- **plume** (shell): bring the full cursor, its trails, halos, shake to find and looks to niri and labwc, the same as on Hyprland
- **welcome** (shell): add a getting-started guide laid out like the installer, shown at the first login and on Super + Alt + H
- **about** (shell): show the version installed instead of a fixed 0.1
- **console** (shell): add an Applications tab of up to 30 apps, the battery, the screen settings and each controller's own button hints, with every card the size of a game's

### Changed

- **store** (shell): keep the installed list and the catalog when an open brings the same answer, so nothing showing them is rebuilt
- **site** (site): lead with the aequalyn word mark and the install paths, list the Market as rows and lanes, and flip themes with T and D

### Fixed

- **pad** (core): give the on-screen keyboard's text to an app's text field through the input method so spaces are typed
- **update** (core): restart the gaming session's controller reader so an update made from inside the session reaches it at once
- **pad** (core): bring the on-screen keyboard up only when A clicks an app's text field, close it with B and erase with Select
- **gaming** (core): open a launcher as a window on its slot, end any copy of it left outside the slots, and on closing end all it started and free the slot
- **pad** (core): switch apps with the session's own aequalyn-game rather than a system copy that can be an update behind
- **pad** (core): type each button as a whole key so a controller dropping out mid-press can never leave Enter held
- **gaming** (core): make Minecraft full screen whichever launcher starts it
- **pad** (core): let go of every key it pressed, type only while the console has the keyboard and bring the on-screen keyboard over its terminal
- **labwc** (core): keep Keyboard shortcuts edits and run the theme helper from ~/.local/bin whenever rc.xml is rewritten
- **scale** (core): run Chromium apps through XWayland below scale 1 so they fill their window, and size the title bars to match
- **scale** (core): start apps the size they were made for and keep X11 apps sharp on a screen scaled below 1
- **wallpaper** (core): make still previews as sharp as a live one's frame, one at a time in the background instead of an ImageMagick per picture
- **osk** (shell): name B Close and Select Erase in the on-screen keyboard's hints
- **console** (shell): show the slot a game or launcher already runs in instead of starting it again
- **osk** (shell): show the on-screen keyboard at the foot of the screen that has the keyboard, the app's
- **console** (shell): leave the controller to Steam's Big Picture while it is open and ask again before logging out, restarting or shutting down
- **osk** (shell): name Start's key Send in the on-screen keyboard's hints
- **console** (shell): take the keyboard back when a window that comes up under the console takes it
- **console** (shell): open the terminal inside the Settings tab and share the keyboard with windows on other screens
- **console** (shell): scroll the game slots inside their page and always give Enter to the list of the tab shown
- **labwc** (shell): run aequalyn-labwc-theme from ~/.local/bin where it is installed, so window and menu colours follow the theme
- **labwc** (shell): give every window an id of its own that survives others closing, and list new windows at once
- **niri** (shell): keep the window list, focus and urgency current from niri's window events instead of only the first snapshot
- **launch** (shell): start apps from the launcher, the programs menu and the docks through aequalyn-launch, so a screen below scale 1 no longer shrinks them
- **atelier** (shell): load only the slices in sight on niri and labwc too
- **atelier** (shell): load only the slices in sight, so a folder of hundreds of wallpapers no longer freezes the picker
- **packages** (installer): always install wlr-randr so labwc's Super + O can set the screens
- **apply** (installer): write 0.0 as the release when the source has no VERSION, as 0.1.0 is not released yet

### Documentation

- **changelog** (core): add the on-screen keyboard's spaces in apps to 0.0.22
- **changelog** (core): add the launchers' windows and closing, the keyboard's A, B and Select and the controller's restart to 0.0.22
- **readme** (core): describe the launchers' windows and the on-screen keyboard's A, B and Select
- **changelog** (core): add the pad's app switching fix to 0.0.22
- **changelog** (core): add the five slots, the apps on the other screen and the controller's pointer over apps to 0.0.22
- **readme** (core): describe the five slots, the apps on the other screen and the controller's pointer over apps
- **changelog** (core): add the pad's on-screen keyboard for apps' text fields to 0.0.22
- **changelog** (core): add the Big Picture and shut down safety fix to 0.0.22
- **changelog** (core): add the terminal's Enter and app switching to 0.0.22
- **changelog** (core): add the pad's whole-key typing to 0.0.22
- **changelog** (core): add the gaming console fixes to 0.0.22
- **changelog** (core): add the niri and labwc window switcher work to 0.0.22
- **changelog** (core): add the niri and labwc cursor and Super + O work to 0.0.22
- **changelog** (core): add the Chromium and title bar fixes to 0.0.22
- **changelog** (core): add the scale fixes to 0.0.22
- **changelog** (core): bring 0.0.22 up to date with the day's work
- **labwc** (shell): record that labwc has the full window switcher and what it cannot show there
- **variants** (shell): record that niri and labwc now have the cursor effects and live screen changes

### Maintenance

- **console** (shell): check the hints by the controller's own button names, as the view now writes them
- **variants** (shell): load the new cursor and monitor plugins on niri and labwc and index their pages

## 0.0.21 - 2026-12-02

### Added

- **gaming** (core): keep a Minecraft launcher's slot from its loader through the game it starts, until the launcher is closed
- **gaming** (core): list more Minecraft launchers in the console, known by their name whatever their desktop file is called, and the instances of the ones that keep them
- **gaming** (core): free a game's slot when it is closed before it shows and end what its launcher brings up after, and list Sober, the Minecraft launchers and their instances, and the other game launchers in the console
- **gaming** (core): list Lutris and Heroic games in the console, start them through their launchers and follow them by their directory
- **console** (shell): list the launchers on a tab of their own, apart from the games
- **console** (shell): open a terminal from the settings, and stay away while a launcher hands itself over to its game

### Fixed

- **session** (core): skip processes whose environment cannot be read without writing permission errors to the log
- **logout** (core): stop the live wallpaper before the compositor so mpvpaper no longer crashes at logout
- **lock** (core): lock with Classic when the saved lock style names no design, such as an undefined one
- **idle** (core): restart swayidle on niri and labwc only when its config changes, keep disabled power toggles off and log each idle step
- **install** (core): remove a shell's staging copy when it fails to build
- **universal** (core): ask niri or labwc, whichever runs, for the focused app, so Super+C copies in a terminal on niri instead of interrupting it
- **wallpaper** (core): keep live wallpapers off the NVIDIA card on hybrid graphics, so a CUDA client no longer breaks suspend
- **gaming** (core): run games in gamescope at the screen's own pixels, whatever its scale, instead of 1280x720 stretched
- **gaming** (core): keep hypridle off in the gaming session when the shell reloads its settings, so the console no longer suspends overnight
- **monitors** (shell): run the labwc monitor helper from ~/.local/bin, where it is installed
- **settings** (shell): take only a known lock design as the lock style, so an undefined one is no longer saved
- **lock** (shell): show the still frame of a live wallpaper behind the lock screen instead of no wallpaper
- **docks** (shell): make every dock again when the screens change, so the docks come back after a suspend
- **watchdog** (shell): keep the shell's videos off the NVIDIA card on hybrid graphics, so the console's live wallpaper no longer breaks suspend
- **console** (shell): name the launchers and Minecraft instances it lists and say that X gives up a game that has not shown

### Maintenance

- **gaming** (core): keep the run without a session off the host's display and its real gamescope
- **lock** (core): remove the sleep lock service that was never installed, as the idle daemons already lock before suspend

## 0.0.20 - 2026-12-01

### Added

- **gaming** (core): add a controller on-screen keyboard and tell the shell whether the controller or a keyboard and mouse is in use
- **gaming** (core): add the Aequalyn Gaming session, a controller console where every game runs in gamescope, two at once on their own workspaces
- **screensaver** (core): turn the screensaver on for new and existing installs
- **fastfetch** (core): sort the logos into ae, aequalyn and Arch Linux, drop the pictures and add the logo below the details
- **migration** (core): install yay-bin on existing installs
- **gparted** (core): add root GUI launcher for GParted
- **console** (shell): show an on-screen keyboard for the controller and switch the hints between controller and keyboard as either is used
- **console** (shell): show the gaming session's games, running slots and settings in a full-screen console driven by the controller
- **screensaver** (shell): show one of 30 looping ae and aequalyn scenes after the computer is left alone
- **store** (shell): show every install and removal live in a panel that can answer its questions
- **snap** (shell): free the windows from their layout with a first choice in Super + G's list
- **look** (shell): offer the ae, aequalyn and Arch Linux logos and the logo below in the Fastfetch gallery
- **labwc** (shell): choose monitor for screen recording
- **installer** (installer): offer the Aequalyn Gaming session and let its controller type keys in the console
- **install** (installer): ship and install yay-bin during setup for Store AUR route
- **labwc** (installer): wire labwc variant into installer

### Fixed

- **wallpaper** (core): leave live wallpapers to the console in the gaming session
- **migrations** (core): turn the Store and the screensaver back on where their failed loads turned them off
- **session** (core): log how the compositor ended so a drop back to the login screen can be explained
- **gaming** (core): follow Steam games by what Steam runs, close all their processes and keep tearing off and Steam's windows out of full screen
- **gaming** (core): keep the gaming session from locking and suspending mid-game and its games free of titlebars
- **gaming** (core): add the gaming session's packages through aequalyn-add-packages so every update gets them, retried at the next start when offline
- **install** (core): don't clobber shared-state symlinks; handle dangling symlinks
- **install** (core): make theme state shared and gparted launcher portable
- **update** (core): only restart the invoking user session
- **session** (core): stop the real compositor on logout
- **install** (core): preserve user files across staged shell swap without cp same-file
- **record** (core): capture monitors directly on labwc
- **console** (shell): play a live wallpaper behind the console
- **console** (shell): come back when a game's window is gone
- **console** (shell): come back when a game started from Steam closes and open over a running game with Guide
- **console** (shell): bring the console back when a game ends
- **console** (shell): take the screen when a game starts while it is up
- **console** (shell): name the buttons after the controller in use
- **console** (shell): show the still frame of a live wallpaper
- **console** (shell): show the current wallpaper behind the console
- **console** (shell): keep the console under the settings it opens
- **plugins** (shell): register the sibling types of plugins loaded by path
- **console** (shell): say in the shell's log when the gaming session and its console come up
- **console** (shell): show the desktop with a notice when the gaming console cannot load instead of an empty screen
- **build** (shell): start the shared theme from the theme the user had picked instead of resetting it to basalt on the first update
- **build** (shell): correct relative path for shared wallpaper-theme.json symlink
- **build** (shell): recreate shared state files not owned by the user
- **build** (shell): use relative links for shared theme/wallpaper state
- **watchdog** (shell): keep the shell with its actual desktop session
- **build** (shell): key shared-state links on final dest, not staging dir
- **installer** (installer): repair shared theme links and gparted launcher

### Documentation

- **security** (core): note yay-bin is shipped and installed by default

### Other

- (core): Add migration 20261201-3: install aequalyn-restore-defaults on existing installs
- (core): Add aequalyn-restore-defaults: restore ISO default theme/bar/fonts/style

## 0.0.19 - 2026-11-30

### Added

- **fastfetch** (core): place the logo left, right or above and colour it in the theme's colours or a gradient
- **fastfetch** (core): choose from 37 Aequalyn and Arch Linux logos and keep the choice through updates
- **labwc** (shell): edit keybinds from the control center
- **labwc** (shell): bring the Fastfetch page and the eduroam sign-in to the labwc variant
- **look** (shell): choose Fastfetch's layout, theme colour and gradient in the control center
- **look** (shell): choose Fastfetch's logo and its colour from a gallery in the control center
- **gpu** (installer): generation-aware NVIDIA driver selection and nouveau blacklist

### Fixed

- **fastfetch** (core): draw the logos cleanly from the mark's own shape, as dots, pixels or solid blocks
- **fastfetch** (core): keep the logo one column from the details on the left and on the right
- **fastfetch** (core): keep the logo centred beside the details and draw pictures at their own proportions
- (shell): keep theme and wallpaper state in sync across sessions
- **labwc** (shell): show rc.xml keybinds in the control center
- **labwc** (shell): read and switch workspaces through ext-workspace-v1
- **look** (shell): show Fastfetch's logos crisper in the gallery
- **look** (shell): open Fastfetch through its launcher so a right-hand logo stays beside the details
- **wifi** (shell): join eduroam and other enterprise networks with TTLS, TLS, an anonymous identity and the server's domain
- **tools** (shell): index the control center pages of every variant

### Other

- (core): install the gesture helper and drive workspaces through ext-workspace-v1
- (core): wire labwc into installer and updates
- (core): kill foreign quickshell shells so extra bars don't accumulate
- (core): aequalyn-labwc-apply generates menu.xml from labwc.contextMenu (configurable context menu)
- (core): delegate themerc/themerc-override to aequalyn-labwc-theme; add menu+window fonts to rc.xml
- (core): migration 20261130-2: install labwc + libinput, add users to input group
- (core): labwc variant helpers + compositor/session updates
- (core): Migration: hide niri hotkey overlay on existing installs
- (core): Hide niri hotkey overlay manual trigger
- (shell): context menu editor inserts new items at top; reactive ctxItems
- (shell): ContextMenu editor + labwcCfg persistence fix (setIn now persists)
- (shell): Context menu editor page (reorder/add/remove/edit + regenerate menu.xml)
- (shell): bar LayoutsButton shows Floating instead of Scrolling
- (shell): labwc.md: document touchpad gesture runtime requirements
- (shell): Port labwc variant (standalone); add runtime reqs + window-decor editor + gestures + universal clipboard
- (shell): Hide niri hotkey overlay at startup

## 0.0.18 - 2026-11-29

### Added

- **gate** (core): let Always allow this run a listed root command without the password
- **niri** (core): bind the same shell and window keys as Hyprland
- (shell): add display scaling controls to Screens page (niri and hyprland)
- **niri** (shell): make cursor theme selector a collapsible dropdown
- **niri** (shell): scan installed cursor themes and show a searchable selector in Cursor settings
- **watchdog** (shell): make Always allow this skip the password for a built-in's plain command
- **niri** (shell): label and document the Hyprland-matching niri keys

### Changed

- **session** (core): start the shell before theme resolution and wallpaper restore

### Fixed

- **session** (core): kill GUI apps left from previous compositor session
- **awww** (core): start wallpaper daemon per compositor display
- **compositor** (core): prefer the running compositor over an inherited NIRI_SOCKET
- **session** (core): launch Hyprland directly instead of start-hyprland
- **hypr** (core): revert timer deferral in config.reloaded handlers
- **hypr** (core): avoid re-entrant deadlock in config.reloaded handlers
- **wallpaper** (core): fall back to theme backgrounds when current/theme has none
- **shell** (core): pin QS_CONFIG_PATH for variant shells and use a relative niri include
- **watchdog** (shell): replace stale supervisor across compositor/session switches
- **niri** (shell): add missing QtQuick.Layouts import in Cursor settings page
- **watchdog** (shell): address the active shell over IPC on niri live sessions
- **installer** (installer): run Hyprland without start-hyprland
- **install** (installer): stage the Aequalyn tree and niri config, link all shell helpers
- **install** (installer): stage the full Aequalyn tree and PATH tools, verify the result

### Maintenance

- **hypr** (core): log Hyprland startup to stdout
- (core): follow the variant split and aequalyn-qs-ipc in the floating and lock tests
- (shell): follow the watchdog IPC call shape and the installer helper link loop

### Other

- (core): enable KillUserProcesses for clean session switches
- (installer): enable KillUserProcesses for clean session switches

## 0.0.17 - 2026-11-28

### Added

- **migrations** (core): install swayidle and wlsunset on systems with niri
- (core): add runner-separated variants and shared theme resolver
- **store** (shell): show only community plugins on the live ISO
- **wifi** (shell): add per-network settings in the style of KDE and joining hidden networks
- **quick-panel** (shell): add night light, power mode, microphone and airplane tiles, a microphone level and quick actions
- (installer): install both compositor sets and both session entries
- **site** (site): give every card the Market cards' lean, pointer light and running ring
- **site** (site): give the feature cards their own accents, icon echoes and a pointer light, and lay the home page's out unevenly
- **community** (site): add a community page with the rules and how to publish and name a repository

### Changed

- (shell): split Hyprland and niri into standalone variant trees
- **site** (site): order the nav, line up every page and the footer, and fold the themes page into the Market

### Fixed

- **themes** (core): read the running shell variant's theme.conf and reach that shell through aequalyn-qs-ipc
- **qs-ipc** (core): stop passing a dash as the shell pid while the shell is down
- **dpms** (core): power the monitors off and on through niri in a niri session
- **idle** (core): start swayidle on niri with its real config flag and whole quoted commands
- (core): make the SDDM niri entry actually launch niri and restore niri helpers
- **keys** (core): bring Super + Ctrl + N to existing installs
- **update** (core): install the Wi-Fi password reveal helper on existing installs
- **settings** (shell): apply the niri power settings through aequalyn-idle-niri
- **watchdog** (shell): stop Quickshell relaunching crashed shells itself and never load a patched Qt made for an older Qt
- (shell): remove remaining compositor conditionals from the niri variant and fold in watchdog fixes
- **watchdog** (shell): stop only the sandbox hosts under this watchdog's own hosts folder
- **site** (site): keep every button of the Market's view switcher inside its frame
- **site** (site): spin card rings only while pointed at and move the pointer lights without layout, so hovers keep up with the pointer

### Documentation

- (core): restore screenshot links after moving docs to common/
- (shell): restore screenshot links after moving docs to common/
- **screenshots** (shell): show the shell over the Aequalyn wallpaper and theme
- **site** (site): remove external references

### Other

- (core): install niri runtime packages on existing systems
- (core): bind Super + Ctrl + N to notification history
- (core): link the new Wi-Fi helpers on PATH
- (shell): silence startup icon, colour and binding warnings
- (shell): document the suite and vendor the live-session harness with watchdog restore
- (shell): keep a persistent, grouped history you can re-read and manage
- (shell): reach sandboxed plugin stores over IPC (night light, battery guard, breaks, disk watch)
- (shell): key hints: enable by default so Super + / has an IPC target
- (shell): support captive portals, eduroam, network details and fast.com speed test
- (installer): ship the Wi-Fi helpers and the pinned password-reveal helper

## 0.0.16 - 2026-11-27

### Documentation

- (core): add git clone command to 'On an existing Arch system'
- (site): add 'Download and re-assemble the ISO' page
- (site): don't leak copy-button placeholder into meta description

### Other

- (site): add Discord and Reddit community cards
- (site): add Discord icon next to GitHub, linking to discord.gg/VwfceB5JbZ
- (site): Add click-to-enlarge lightbox for pictures; reword homepage lead

## 0.0.15 - 2026-11-26

### Added

- **session** (core): start a fresh desktop on log out with autologin on instead of SDDM relogin
- **manual** (shell): add a Quickshell section and the shortcuts page key
- **api** (site): count one copy of an item a day and one rating per IP address
- **news** (site): give every post a page of its own, with its full text from Markdown
- **theme** (site): dress the backdrop in each theme's blurred wallpaper and its own colours
- **docs** (site): build the documentation from the repositories' own Markdown, with search
- **themes** (site): show each theme's preview with its colours as a small corner square
- **coming-soon** (site): add a standalone coming soon page
- **pages** (site): add the home, themes, news, team, contact, privacy and terms pages
- **api** (site): count views, hearts, copies and star ratings, and send contact messages from the host
- **market** (site): show the Market nine to a page in five views with filters, sorting and star ratings
- **design** (site): bring the shell's Control Center look and every built-in theme to the site
- **build** (site): render every page, one page per Market item and the data the scripts read

### Changed

- **nav** (site): drop the night and day filter from the theme picker
- **build** (site): drop every GitHub API lookup, so stars come only from visitors' ratings and the team from site.json

### Fixed

- **session** (core): lock at once after an automatic login on a disk that is not encrypted
- **store** (core): install only the package list that was approved, checked by its sha256
- **store** (core): refuse package names that pacman would read as options
- **migrations** (core): edit each home as its owner so a planted symlink cannot steer a root write
- **kitty** (core): turn remote control off and recolour open windows by reloading their config
- **keybinds** (core): bind Super + F1 to the manual and Super + Alt + K to the shortcuts page
- **webapps** (core): keep web apps off Aequalyn's own Super + Shift keys and move YouTube to U
- **migrations** (core): keep the tty1 desktop fallback from starting inside SDDM
- **session** (core): bring the SDDM greeter back after log out instead of a black screen
- **watchdog** (shell): show the staged packages in the root prompt and pin them by sha256
- **batteryGuard** (shell): count a charge-limited battery as plugged in
- **nightLight** (shell): put the warm filter back whenever Hyprland reloads its config
- **watchdog** (shell): size the root prompt to its content and the screen so nothing overlaps
- **theme** (shell): recolour kitty without remote control or building a command from the colours
- **watchdog** (shell): stop with the Hyprland session that started it and replace one left from a log out
- **power** (shell): log out through aequalyn-logout
- **power** (shell): end the login session on log out so SDDM always shows
- **install** (installer): start the tty1 desktop fallback only on a console login
- **install** (installer): autologin into the Aequalyn session with SDDM relogin off
- **install** (installer): log straight back in after log out when autologin is on
- **install** (installer): quit when the installer window is closed from outside
- **design** (site): size an icon inside a sentence like the text around it
- **home** (site): send Get the ISO to the build guide while there is no release yet
- **theme** (site): keep a theme with only one variant on instead of switching to another
- **themes** (site): name each card on the themes page after its theme, not its collection

### Documentation

- **security** (installer): note that autologin locks at once without disk encryption
- **readme** (site): describe the site and its build

### Maintenance

- **legacy** (core): remove the 20261509 scripts and their installed copies
- **watchdog** (shell): expect a supervisor never to outlive its Hyprland session
- **license** (site): license the site under GPL-3.0 like the rest of Aequalyn
- **deploy** (site): build the site and upload it to easyhost over FTPS

## 0.0.14 - 2026-11-25

### Added

- **hyprbars** (core): ship the titlebar plugin's source
- **themes** (core): leave built-in themes to be installed from the Store
- **packages** (core): add the installer's chosen apps at the first start with internet
- **keyring** (core): open the keyring by itself on an automatic login
- **browser-theme** (core): colour Firefox and its like from the theme
- **gate** (core): change themes without asking for the password
- **hypr** (core): add quick panel keys for the cursor, Showcase and one look everywhere
- **themes** (core): link the built-in themes on installed systems
- **fastfetch** (core): show the ae letters beside boxed system information
- **theme** (shell): hand the browsers the whole palette
- **watchdog** (shell): read Hyprland's workspaces again without a restart
- **performance** (shell): add a lighter desktop that old hardware gets by itself
- **quick-looks** (shell): add panels for the cursor, Showcase and one look everywhere
- **match** (shell): keep one look on the bar, docks, Showcase, cursor and text or one per theme
- **follow** (shell): let Showcase and the cursor follow the theme, the bar or a dock
- **install** (installer): fetch the built-in themes after installation

### Changed

- **themes** (core): list every theme in one pass
- **bar** (shell): read the system without starting programs and redraw shapes only on change
- **plume** (shell): paint the pointer effects only when they change
- **store** (shell): drop the special case for Spectral
- **store** (shell): read the themes the system already keeps

### Fixed

- **hyprbars** (core): build the titlebar plugin for the Hyprland that is running
- **bar** (core): turn the ISO's hidden widgets back on
- **pacman** (core): keep the package database readable for every user
- **store** (core): wear a look's bar and timings through the shell
- **settings** (core): honour settings that are turned off and leave out effects on old hardware
- **session** (core): load the titlebar without restarting the shell
- **session** (core): restart the shell at login only after open approval windows are answered
- **migrations** (core): move the calculator's key and drop the shipped screens on existing installs
- **hypr** (core): ship no screens of another machine
- **keybinds** (core): move the calculator off the main pane's key
- **launchers** (shell): avoid DelegateModel crashes from search row moves
- **bar** (shell): scroll a full region from anywhere on the bar
- **showcase** (shell): place the default clock and date above the mark
- **watchdog** (shell): keep the session's file mode and run checked theme changes without asking
- **looks** (shell): wear a published look the same on any desktop
- **store** (shell): keep installed built-in themes under Built-in
- **snap** (shell): ask Hyprland only when needed and keep sorted windows in place over a restart
- **control-center** (shell): let the installer's request outlive the shell and open only once
- **watchdog** (shell): keep root requests alive through shell restarts and busy moments
- **calculator** (shell): move its key to Super + Alt + C
- **watchdog** (shell): never start a second supervisor beside a busy one
- **lock** (shell): keep the name clear of the clock on the classic lock screen
- **install** (installer): leave the titlebar plugin to be made for the installed Hyprland
- **repair** (installer): write files every user can read
- **install** (installer): install every chosen profile's apps and every bar widget
- **gate** (installer): find the display without the staged socket and refuse a second installer

### Documentation

- **readme** (core): describe the core as it is now
- **readme** (shell): describe the shell as it is now
- **screenshots** (shell): show the desktop as it is now
- **readme** (installer): describe the start page and the profiles
- **screenshots** (installer): retake every page of the installer

### Maintenance

- **floating** (core): expect no polling while the snap picker is closed

## 0.0.13 - 2026-11-24

### Added

- **store** (core): check the bar widget a plugin declares
- **keybinds** (core): add the quick looks keys
- **fonts** (core): ship the Aequalyn fonts and use the UI font in titlebars
- **update** (core): keep themes, package lists and the installer current
- **lock** (core): lock with the chosen screen only and add face unlock on space
- **migrations** (core): bring live fonts to existing installs
- **fonts** (core): apply any chosen font across apps and terminals
- **bar** (shell): give Store plugins their own bar widget
- **plume** (shell): add heart and spade cursor shapes
- **store** (shell): show approved market items in each community list
- **quick-looks** (shell): switch the bar, docks, lock and login screens from a key
- **install-menu** (shell): show app icons in the install and remove choosers
- **plugins** (shell): register showcase, manual and fonts
- **fonts** (shell): use the chosen fonts across the shell and list every installed font
- **install-menu** (shell): open the remove menu over ipc
- **updates** (shell): check themes, package lists, installer and lock screens
- **manual** (shell): add the Aequalyn manual
- **showcase** (shell): add desktop widgets
- **profiles** (installer): choose from eight profiles and scroll in low windows
- **fonts** (installer): install the Aequalyn fonts system-wide

### Fixed

- **store** (core): read the newest catalog and list built apps
- **store** (core): update market items only to reviewed commits
- **store** (core): refuse plugins with broken QML and drop the lint noise
- **store** (core): check a plugin's scripts and tell same-named items apart
- **migrations** (core): bring the nudu icon to existing installs
- **sync** (core): restore the core tree the local merge gutted and keep the upstream fixes
- **store** (shell): show one card for an installed id wherever it came from
- **store** (shell): keep tiles and the catalog current
- **store** (shell): drop what the removed apps left behind
- **store** (shell): fit the community buttons inside their cards
- **plugins** (shell): turn community plugins on and off over ipc
- **store** (shell): install catalog items by kind and name
- **install-menu** (shell): point every choice at a package that exists
- **keybinds** (shell): wait for the saved state before syncing binds
- **lock** (shell): keep custom lock layouts unlockable
- **install** (installer): never leave an install without its browser
- **sync** (installer): restore the installer the local merge gutted and keep the upstream fixes

### Documentation

- **style** (shell): reword the accent comment

### Maintenance

- **store** (core): cover records, catalog states and apps
- **shell** (shell): follow the new chooser, lock list and core folder

## 0.0.12 - 2026-11-23

### Added

- **plume** (shell): add new cursor arrow shapes with poker suit icons
- **settings** (shell): enable browser theme sync by default
- **navigation** (shell): enhance control center and store with arrow list switching
- **installMenu** (shell): filter chooser actions by installed state
- **settings** (shell): redesign lock screen editor with palette and larger preview
- **lock** (shell): add custom lock layout editor with draggable elements
- **settings** (shell): add live lock screen editor preview with drag handles

### Fixed

- **install** (core): repair syntax errors in install script
- **browser-theme** (core): publish a policy the browser can actually read
- **hypr** (core): put ~/.local/bin on Hyprland's PATH
- **install** (core): link the watchdog with a portable relative path
- (core): install lock PAM stacks in migration
- (core): repair FM launcher, dock pin and pacman permissions
- **update** (core): mark quickshell config swaps during updates
- **bar** (shell): show ae logo in apps menu widget
- **install-menu** (shell): remove app icons from install and remove choosers
- **plugins** (shell): avoid disabling plugins during config swaps
- **settings** (shell): restore theme and wallpaper keys
- **lock** (shell): ensure lock plugin loads and clean up debug status
- **lock-editor** (shell): match preview resolution and element sizes to real lock
- **lock** (shell): show custom layout elements on real lock screen
- **settings** (shell): make lock preview follow current wallpaper
- **settings** (shell): show wallpaper in lock screen preview
- **installer** (installer): keep browser theme policy readable on target
- **installer** (installer): always provision the watchdog on PATH
- (installer): install lock PAM stacks on fresh installs
- (installer): pin Aequalyn FM and restore pacman dir modes

### Maintenance

- **navigation** (shell): cover arrow switching in control center and store
- **installMenu** (shell): cover installed-state chooser behavior

## 0.0.11 - 2026-11-22

### Added

- **migrations** (core): add chooser key migrations
- **keybinds** (core): open install and remove choosers
- **store** (core): prefer checked sources in app info
- **store** (core): resolve package ids for app pages
- **lock** (core): wire Quickshell lock setup, PAM helpers, and idle/sleep integration
- (core): add .desktop entries for btop and nudu (terminal via xdg-terminal-exec)
- **migration** (core): keep LocalSend port 53317 open; document in architecture
- (core): ship hyprbars.so and migration to install it for existing users
- **store** (shell): show AI apps with app pages
- **store** (shell): use generated icons and badges everywhere
- **store** (shell): route package installs and removals through IPC
- **store** (shell): browse apps by curated categories
- **store** (shell): fetch app details with validated names
- **store** (shell): add shared app browser helpers
- **store** (shell): generate package descriptions and icons
- **store** (shell): add checked Flatpak and Snap ids
- **installMenu** (shell): add two-list chooser panel
- **installOptions** (shell): add curated package choices
- **store** (shell): add deterministic app icon set
- **plugins** (shell): register install chooser plugin
- **settings** (shell): redesign clipboard settings with control center rows
- **lock** (shell): add lock screen editor settings
- **lock** (shell): implement legacy lock style layouts in LockView
- **lock** (shell): wire use24h and lock style settings into lock view
- **lock** (shell): add Aequalyn session lock service with glance unlock
- **atelier** (shell): enhance bar and dock settings with clipboard-style controls
- **settings** (shell): enhance control center with shared segmented choices
- **store** (shell): rebuild Get pages with stable media previews
- **settings** (shell): carry plugin preview metadata from manifests
- **store** (shell): add Installed filter for themes
- **store** (shell): show theme status as labels instead of top list
- **store** (shell): theme detail page with preview, colors, readme
- **store** (shell): view theme README inside the Store
- **store** (shell): wider previews and open README on click
- **store** (shell): add video previews for wallpaper cards
- **store** (shell): larger theme/wallpaper preview thumbnails
- **store** (shell): compact plugin-style cards for themes/wallpapers
- **store** (shell): paginate theme/wallpaper catalog 15 per page
- **store** (shell): filter themes by Built-in/Community label
- **store** (shell): label themes as Built-in or Community
- **store** (shell): sync themes/wallpapers from aequalyn-themes as cards
- (shell): launch console apps in terminal (add ghostty fallback)
- **bar** (shell): add screen decor, button, and full settings controls
- **bar** (shell): enhance plugin with imported looks and style options
- **docks** (shell): enhance plugin with imported looks and hex colors
- **media** (shell): enhance plugin with wheel action setting
- **installer** (installer): offer package profiles for store categories
- (installer): plant btop/nudu .desktop entries on install

### Changed

- **store** (shell): share compact control center controls
- **store** (shell): share app card grids

### Fixed

- **floating** (core): enhance floating with key-only snap trigger
- **layouts** (core): enhance layout tool with one-entry cycle support
- **floating** (core): only emit hyprbars rules when plugin is loaded
- **floating** (core): per-workspace hyprbar rules without catch-all
- **floating** (core): show hyprbar only on floating workspaces
- **floating** (core): restart shell after loading titlebar to resync workspace state
- **store** (shell): finish side navigation wiring
- **store** (shell): finish search result labels
- **store** (shell): finish AI app page opener
- **store** (shell): finish web app icon fallback
- **store** (shell): finish category chips wiring
- **store** (shell): use icon policy for installed rows
- **settings** (shell): repair lock screen editor section in Sleep page
- **lock** (shell): add breathing room to lock style layouts
- **store** (shell): remove invalid MediaPlayer loop constant
- **store** (shell): move readme click to preview, restore install button
- **store** (shell): keep 3-row catalog page with ghost cards
- **watchdog** (shell): raise shell RAM ceiling to 2048 MiB
- **layouts** (shell): enhance cycle picker with one-entry cycle support
- **snap** (shell): enhance snap with key-only flyout trigger
- **bar** (shell): highlight active workspace via focusedWorkspace fallback
- **bar** (shell): highlight active workspace by active state too
- **installer** (installer): raise sudo wrong-password attempts to 10 for installed user
- **installer** (installer): copy default SDDM theme and hyprbars plugin

### Documentation

- (core): regenerate and update documentation
- **floating** (core): enhance docs with key-only snap trigger
- **store** (shell): document app chooser and metadata
- (shell): regenerate and update documentation
- (installer): regenerate and update documentation

### Maintenance

- **migrations** (core): install Aequalyn lock PAM stacks
- **store** (shell): add app page regression coverage
- **settings** (shell): refresh indexed lock editor settings
- **lock** (shell): add lock style and settings wiring checks

### Other

- (core): Use Aequalyn lock plugin when enabled
- (core): Enable hyprlock empty input for Glance face unlock
- (core): use custom nudu icon instead of drive-harddisk
- (shell): Refine lock plugin; keep experimental and off by default
- (shell): Load wallpaper from hyprlock config when settings path is empty
- (shell): Add wallpaper blur to lock screen
- (shell): Add minimal Aequalyn lock screen plugin (hyprlock-style)
- (shell): Show sudo status message and hide button when wired
- (shell): Keep sudo setup terminal open after completion
- (shell): Add sudo face auth button to Glance panel
- (shell): Port omarchy-glance face unlock widget to Aequalyn bar
- (shell): don't kill sudo in detached (setsid) terminals
- (installer): use custom nudu icon instead of drive-harddisk

## 0.0.10 - 2026-11-21

### Added

- **migration** (core): add 20261121-2 to deploy floating titlebar keybind and deferred load
- **floating** (core): load hyprbars titlebar 10s after session start
- **floating** (core): add Super+Shift+T keybind to load titlebar on demand
- **floating** (core): load hyprbars titlebar after session start to avoid startup crash
- **store** (core): add app-info with source-specific package identifiers
- **floating** (core): start new windows at half-screen size
- **snap** (core): bind Super + G to the shell flyout
- **floating** (core): add Floating to the layout picker — Super + Ctrl + L, then f
- **floating** (core): add guarded compositor module — decorations, resize hooks, drag tracking and per-workspace state
- **floating** (core): add Floating to the catalogue and layout CLI — 38th arrangement, guarded workspace rules
- **store** (core): Arch package installs ride the root gate -- gate-pkg
- **gate** (core): browser-theme and sddm ride the root gate -- one password prompt for the whole desktop
- **store** (core): a plugin's root actions are declared up front -- needsRoot in plugin.json is validated (fixed argv, no shells, no nested sudo) and printed while the Store checks it, before anything installs; aequalyn-watchdog is an allowed program so a plugin can ask the gate
- **watchdog** (core): start the shell under aequalyn-watchdog, restart it through the supervisor, and put the command on PATH at install
- **store** (core): import AppImages, checked with nothing inside them run -- every packaging read (squashfs, dwarfs, erofs, type-1 ISO), an icon always in the apps menu, the Store their default opener, and the Market carrying them pinned by sha256
- **store** (shell): show settings in search and give each app a full organized page
- **store** (shell): show live search results in the control center style
- **shell** (shell): retitle the control center, add a Store search and the About wordmark
- **snap** (shell): register the flyout plugin and enable it for new and existing installs
- **snap** (shell): add resolution-aware layout picker flyout — one-row layouts, area chooser, drag-to-top and titlebar-safe zones
- **gate** (shell): Install Aequalyn rides the gate on the live ISO -- qs ipc call aequalyn install
- **gate** (shell): the control center's own privileged actions ride the same gate
- **rootTest** (shell): the root gate's own self-test, beside watchdogTest -- and the built-in root manifest that makes it possible
- **watchdog** (shell): the root gate -- a plugin runs as root only through one declared, approved door
- **watchdogTest** (shell): the sandbox's built-in demo, on the Plugins page -- turned on, it crashes, leaks and crashes again on purpose, each step narrated, and the watchdog turns it off while the shell stays up; turning it on again replays it
- **watchdog** (shell): restart-all -- a planned restart of the shell and every sandboxed plugin, counted as none of their failures
- **watchdog** (shell): supervise the shell and sandbox background plugins out of process -- a crash, hang, leak or broken plugin takes down only itself
- **store** (shell): add two left navigation columns
- **center** (shell): show the total on the all chip
- **center** (shell): page layouts in a 5x3 grid
- **store** (shell): All apps as the same card view -- five to a row, fifteen to a page, ghost slots keeping every page's shape
- **store** (shell): web apps as cards like the AppImages (fifteen to a page, five to a row), and the popular apps grid paged the same
- **store** (shell): bring AppImages in -- an in-window picker, cards five to a row with pages, an icon always in the menu -- and dress the Store as the control center
- **install** (installer): --gate -- the root gate's half, for the live ISO's launcher

### Changed

- (core): disable automatic hyprbars loading to restore stability
- (core): restore original floating.lua to avoid startup crashes
- **store** (shell): web apps and AI tools live in the Store now, with the control center's Apps pages gone -- default apps' service moved to its one consumer, the picker plugin

### Fixed

- **floating** (core): prevent duplicate titlebar buttons on repeated load
- **floating** (core): never auto-load hyprbars during startup; load only on demand
- **floating** (core): delay hyprbars load to 60s
- **floating** (core): delay hyprbars load to 15s to avoid startup crash
- **floating** (core): load hyprbars safely via deferred IPC, avoiding startup crash
- **floating** (core): load hyprbars plugin asynchronously without deadlocking reload
- **floating** (core): load titlebar decorations on first config pass
- **store** (core): make app-info resilient and accept spaced app names
- **floating** (core): restore minimize state and align snap trigger
- **migration** (core): repair stale Floating rules, add it to the cycle and keep Super + G on updates
- **session-start** (core): never race the watchdog with an unsupervised shell
- **update** (core): restart the supervisor onto its new binary -- stop (the desktop keeps running), start (the fresh one adopts the shell), then restart-all; a failed start clears the stop marker so the shell's keep-alive never respects a stale one
- **askpass** (core): say which process is asking for the password -- the title names the caller's chain from /proc, so a plugin's helper can never look like 'the system' asking
- **update** (core): restart through the supervisor when it runs -- a planned restart instead of pkill, so an update is never counted as crashes and sandboxed plugins come back on the new code
- **update** (core): make the root-owned clones readable after every sync -- sudo's umask left new files 600 and the install's tar could not read them
- **ai** (core): allow scripts and manage system tools
- **ai** (core): remove managed tools when npm is gone
- **snap** (shell): reduce fallback top margin to 20px
- **snap** (shell): reserve top margin when bar is non-exclusive to avoid hiding titlebars
- **fm** (shell): route shell startup through the watchdog instead of a bare qs -n -d
- **snap** (shell): restore layout area clicks and keep floaters clear of moved bars and docks
- **store** (shell): make app pages complete and show source failures in red
- **snap** (shell): open from the top edge without a drag
- **watchdog** (shell): sudo's first-time lecture breaks the gate's password pipe -- say it plainly
- **settings** (shell): preserve unmanaged sections such as per-workspace layouts when saving
- **watchdog** (shell): a boot race that left the desktop unsupervised -- socket first, longer start wait, self-healing adoption
- **rootTest** (shell): an update's restart starts the demo quietly -- AEQUALYN_PLUGIN_PLANNED
- **store** (shell): Arch packages through the gate, detached consoles for the rest
- **watchdog** (shell): a plugin turned on again in Settings starts again -- the disable note and failure window clear when settings wants it back, not only through the CLI
- **watchdog** (shell): hosts link the root JS modules too -- settings/UserPlugins.qml imports ../Plugins.js, which resolved nowhere inside a host config and made every sandboxed plugin fail to load
- **bar** (shell): hide empty slots above the configured workspace count
- **plugins** (shell): a load failure gets a ten-second grace before anything is turned off -- an update swaps the config tree under the running shell, its watcher reloads onto a half-copied tree, and those failures are transient; only a plugin still failing after the grace is disabled (a good load anywhere stops the clock)
- **watchdog** (shell): run the daemon and every child from $HOME -- an update replaces the config folder, and a shell spawned with a cwd inside it is born broken in ways a heartbeat cannot see
- **center** (shell): apply layouts directly from the cards
- **center** (shell): open all on its first full page
- **center** (shell): fit all three grid rows in the pane
- **center** (shell): follow the bar and keep preview docks inside
- **store** (shell): manage system ai tools too
- **store** (shell): make ai tools launchable and gridded
- **store** (shell): show icons for installed apps
- **store** (shell): grid categories instead of web filters
- **store** (shell): grid web app category filters
- **store** (shell): make popular app buttons a 2x2 grid
- **store** (shell): keep filtered web apps in grid
- **store** (shell): filter web apps by category
- **store** (shell): remove counts from store menu
- **store** (shell): show backend buttons only on popular app cards
- **store** (shell): initialize plugin tiles and picker overlay
- **store** (shell): order plugin grids around git install form
- **store** (shell): show plugin grids below git install form
- **store** (shell): list built-in plugins in store
- **store** (shell): share filter widths and restyle section rail
- **center** (shell): share tab width equally
- **center** (shell): normalize settings style
- **store** (shell): fit installed card actions and add aur button to popular apps
- **store** (shell): show installed packages under all apps instead of your apps
- **store** (shell): add your apps, backend filters and web app categories
- **store** (shell): the popular apps grid as rows of five (three to a page), ghost slots included -- 236px cards only packed four to a row
- **store** (shell): the card page holds its full 5x3 stage, ghost rows included -- a short page shows its cards in place, never a shrunken view
- **store** (shell): every card slot carries the same preferred width, so a short page sits its one card top-left -- fillWidth alone let it take the whole row
- **store** (shell): keep every card row's five slots, so a short page sits its cards top-left instead of stretching the last one
- **appLauncher** (shell): list apps installed while the shell ran (the startup entry model never sees them), with search and refresh over IPC
- **installer** (installer): wire the seed_webapps flag: first boot plants the default web apps (the Store's domain), with the installer's chosen browser

### Documentation

- **floating** (core): document arrangements, the snap flyout and live bar-aware placement
- **architecture** (core): the Store's Arch packages ride the gate too (missed in the store commit)
- (core): architecture.md tells the supervisor and root-gate story (declared, pinned, approved, sudo -S -- and what happens to a plugin that tries otherwise); Security.md records the plugin-root gap the gate closes, and drops the stale maintainer-sudoless note
- **watchdog** (shell): the gate's boundary, said plainly -- the desktop's code is supervised, the person's terminal is not

### Maintenance

- **snap** (core): cover preset identity and bar reflow invariants
- **floating** (core): swap titlebar colors and simplify button glyphs
- **floating** (core): add offline checks for rules, module safety and snap integration
- **store** (shell): fit text in grid cards
- **center** (shell): fit text in layout cards

## 0.0.9 - 2026-11-20

### Added

- **migrations** (core): give existing installs the Store's key, Super + Alt + S
- **store** (core): search apps in Arch, the AUR, Flathub and Snap at once, and browse Flathub's most installed page by page
- **store** (core): read the Market's catalog, checked against its sha256, and install its items at the commit they were approved at
- **store** (core): update everything the Store installed at once, and open the Store with Super + Alt + S
- **store** (core): add aequalyn-store, which checks and installs plugins, themes, cursors, wallpaper packs and looks from git or a folder
- **fm** (core): pin Aequalyn FM in the default dock and register its menu entry at session start, so the app menu and the dock find it on fresh installs and the live ISO
- **store** (shell): find any app in Arch, the AUR, Flathub and Snap from the Apps page, and install it from its own backend
- **store** (shell): show popular apps with their icons, installable from Arch, the AUR, Flathub or Snap, and install the missing backends
- **store** (shell): list the Market's catalog in the Store, with each item's state and its Install or Update
- **store** (shell): open the Store in its own window, with plugins, themes, cursors, wallpaper packs and looks installed from git and checked first
- **docks** (shell): take a dock look over IPC, so a Store look can dress every dock
- **plugins** (shell): load plugins the Store installs from their plugin.json, with plugins rescan, reload and list over IPC
- **bar** (shell): run the window title along a side bar, and show a small live preview of the window on hover
- **install** (installer): stamp every migration the ISO ships as done on a fresh install, and give the new user Aequalyn FM's full registration -- menu entry, folders, the open/save portal -- written by its own launcher

### Fixed

- **store** (core): read the Market's catalog from Aequalyn/aequalyn-market
- **hypr** (core): stop shipping webapps.lua, which aequalyn-webapp generates per home; a committed one carried keybinds for apps the default set no longer has
- **migrations** (core): keep each user's generated webapps.lua when 20261118-1 replaces the hypr folder with the shipped defaults
- **migrations** (core): leave a shell that already has Clipscape and the new Settings app alone, so 20261117-2 cannot roll a newer tree back to its pinned revision
- **webapps** (core): quote the dashboardicons candidates and catch HTTPException around the fetch, so a seed on python 3.14 never dies on a display name with a space, leaving web apps without launchers or icons
- **store** (shell): point to the Market at Aequalyn/aequalyn-market
- **fm** (shell): install the shipped icon along with the desktop entry, so --install on its own is everything the app menu and the dock need
- **bar** (shell): bring a region back to rest when it fits again, so its widgets never sit half outside it

## 0.0.8 - 2026-11-19

### Added

- **migrations** (core): bring installed systems the newer splash script, keeping their calibrated timing, and rebuild the initramfs
- **plymouth** (core): show only the mark when shutting down or restarting, with no loader ring or progress bar
- **bar** (shell): let the bar sit on the left or the right too, with its regions running top to bottom and every widget stacked to fit
- **bar** (shell): let the bar sit at the top or the bottom of the screen, with its shapes, panels, tray menus and docks following it
- **menus** (shell): list command-line programs after the apps, in every view and every search
- **repair** (installer): offer four repairs, refresh the Arch Linux keyring, reinstall the kernel, reinstall the bootloader or open a shell, from the script and the installer's Repair page
- **installer** (installer): open on a choice of install, repair or manual, turn light under a light theme, tick finished steps in the log and start on the ISO's bar
- **installer** (installer): install mpvpaper, DDWriter and nudu from the ISO's offline repository on every install
- **installer** (installer): start installs on the Aequalyn theme and its night wallpaper when the tree ships it
- **installer** (installer): redesign it in the control center's style, every step in one panel that fits and scales with the screen

### Fixed

- **install** (core): leave the installer's desktop entry to the ISO alone, whose copy sits next to its icon, so the dock's Install Aequalyn launcher keeps its picture
- **plymouth** (core): lay the splash out again when the screen changes resolution during boot, so the mark stays centred
- **fm** (shell): list the NoDisplay helpers like Disk Image Mounter in Open With, and keep Hidden entries out of it
- **fm** (shell): take no window down from inside its own handler, drop daemon replies that outlive their window, guard the drag-picture grabs, and give tonal buttons a bgSelected
- **media,plume** (shell): drop their bar widgets' scroll actions and the settings for them
- **bar** (shell): slide a full region with the mouse wheel anywhere over it, and let no widget take the wheel, so volume, brightness, workspaces and plume never change on scroll
- **bar** (shell): keep widgets still under the mouse wheel, sliding a region only over the space between them
- **menus** (shell): draw the selected app in its own row so the selection never goes stale after a search
- **settings** (shell): draw the Lock and sleep timeline sharp, its names never overlapping
- **installer** (installer): show the manual as a list of short blocks, so scrolling it no longer crashes the renderer
- **installer** (installer): keep the wallpaper the install set when first boot recolours the desktop
- **installer** (installer): name the installer's window aequalyn-install so the dock shows its icon
- **installer** (installer): remember the window size, scroll the finish page

### Documentation

- **readme** (installer): show the redesigned installer, screen by screen
- **readme** (installer): the flow, screen by screen

### Other

- (installer): Close button gated after Install is hit

## 0.0.7 - 2026-11-18

### Added

- **qt5** (core): keep vlc's dialogs on the fm portal whenever it is installed; migration 20261118-3
- **fm** (core): enable the Aequalyn FM plugin by default
- **update** (core): replace the hypr folder outright when installing it; migration 20261118-1 switches existing installs
- **hypr** (core): split the config into sections and ship the split as the default
- **keys** (core): bind screenshots to Print and Super + Ctrl + S, and recording to Super + Ctrl + R
- **wallpaper** (core): install and list the wallpapers that come on their own, apart from any theme
- **keybinds** (shell): add and delete keybinds, with a way back when Hyprland refuses
- **keybinds** (shell): change every shortcut by pressing your own keys
- **settings** (shell): choose the bar widgets' colours and their pattern on the Bar page
- **bar** (shell): let the widgets take the theme's colours in a pattern along the bar
- **calculator** (shell): make it a graphing calculator with its keys, graphs, tables and lists
- **calculator** (shell): add an engine that reads every sum into a tree and works it out, with its tests
- **fm** (shell): add Aequalyn FM file manager plugin
- **theme** (shell): let a theme bring its own gradient, for window borders and the bar's and docks' theme colours
- **settings** (shell): group a section's rows in one box with hairlines between them
- **emoji** (shell): pick emoji by category, with Recent first; typing searches them all
- **pack** (shell): let the pack's panel show a row of chips to pick a part of its items by
- **emoji** (shell): list every emoji, 1906 from Unicode's list in its categories, made by tools/emoji-list.py
- **emoji** (shell): show the emoji as a grid, the one you are on named under it
- **pack** (shell): let the pack's panel show its items as a grid of tiles, moved through with the arrows
- **control center** (shell): two-level navigation and a command-first search that changes settings in place
- **control center** (shell): let a page scroll to a setting and outline it, opening the fold it is in
- **control center** (shell): group the pages into six categories, and search the indexed settings first
- **control center** (shell): index every titled setting on the pages, with tools/cc-index.py, for the search
- **media** (shell): add six colour modes: sunset, ocean, aurora, chromatic, fire and synthwave
- **media** (shell): add ten visualizers: ridges, lissajous, VU needles, strings, bounce, barcode, sonar, tunnel, spiral and polar
- **media** (shell): show each visualizer and colour in Media's quick panel as a moving preview of itself
- **media** (shell): choose the visualizer, its colours and the cover's place, shape and turning in Media's quick panel, its cover drawn live
- **bar** (shell): add chips to the quick panel parts, drawn like the Applications menu's categories
- **installer** (installer): staged finish flow, AI debug session and bigger buttons
- **install** (installer): plant the qt5 dialog hook on fresh installs

### Changed

- **settings** (shell): switch pages at full frame rate, with no page laid out again or drawn while hidden
- **settings** (shell): group loose rows on pages into sections
- **control center** (shell): keep the clock under System
- **control center** (shell): group the pages by what they change: a Devices category, the clock with the bar, plugins under System
- **control center** (shell): call the SDDM page the Login screen, apart from the lock you see while signed in

### Fixed

- **fm** (core): make Aequalyn FM work on systems updated in place; migration 20261118-2
- **webapps** (core): save every web app icon as PNG (or SVG), so the docks and the launcher find it
- **lock** (core): show the wallpaper on the screen now and the theme's colours, redrawn on every wallpaper change, Classic included
- **wallpaper** (core): show a live wallpaper's still frame when mpvpaper isn't installed, instead of failing
- **keybinds** (shell): put a swapped name/command right, and say what runs, first
- **fm** (shell): load the pdf preview on its own, so the file manager works without qt6-webengine
- **fm** (shell): type an empty file by its name in a dialog's filters too
- **fm** (shell): let a dialog's file-type filters match by any name a type answers to
- **atelier** (shell): keep the picked theme's colours on the bar and docks, with no stray preview left behind
- **keyHints** (shell): read the keybinds from the split keybinds.lua too
- **atelier** (shell): move the picker's selection with the mouse wheel in the Carousel, Radial and Showcase layouts
- **bar** (shell): take the mouse wheel in the media panel and quick panel chip rows with a MouseArea, which hears it
- **bar** (shell): slide a full bar region with the mouse wheel, except over widgets that use the wheel themselves
- **emoji** (shell): show most of the emoji at once, fourteen across, with a scroll bar when more wait below
- **docks** (shell): give the docks the shell's theme, so they wear its colours and follow every theme change
- **media** (shell): make Spiral an endless spiral that turns without ever jumping

### Documentation

- **keys** (shell): list the screenshot and recording shortcuts on Keyboard and mouse
- **plugins** (shell): put a plugin's page in a category and rebuild the search index after changing it
- **readme** (installer): the qt5 dialog hook the installer plants, and why

### Maintenance

- (core): ignore the lock-screen configs generated from the running wallpaper
- **settings** (shell): show sub page tabs as chips
- **settings** (shell): give chips, buttons, fields, notes and cards one look
- **clipscape** (shell): draw the Super + Ctrl + V picker like the Applications menu: its backdrop, frame, rows, count and key chips

## 0.0.6 - 2026-11-17

### Added

- **lock** (core): add eight more lock screen designs: binary, words, day, calendar, weather, quote, avatar and battery
- **lock** (core): add ten more lock screen designs: terminal, neon, poster, orbit, dashboard, zen, vertical, duo, card and now playing
- **lock** (core): add ten minimal lock screen designs and aequalyn-lockscreen to draw them in the theme's colours
- **keys** (core): bind the built-in pack's plugins, each key doing something only while its plugin is on
- **migrations** (core): deliver Clipscape, Settings app and clipboard.lua
- (core): browser theme policy helper and Clipscape integration
- **migrations** (core): backfill persistent workspace slots on existing installs
- **lock** (shell): offer eight more lock screen designs on Lock and sleep
- **clipscape** (shell): add a quick panel to its bar button, with the last clips, pausing and clearing
- **bar** (shell): draw the calendar as a quick panel, for the clock and the calendar widgets
- **bar** (shell): give the screenshot and recording widgets a Capture quick panel
- **bar** (shell): give the CPU and temperature widgets a System quick panel with what uses the most
- **bar** (shell): give the battery, volume and brightness widgets quick panels
- **bar** (shell): replace the Wi-Fi and Bluetooth popups with quick panels, a Wi-Fi password asked for right there
- **media** (shell): show the player's logo when a song has no cover, and cut round covers with a mask so it turns too
- **lock** (shell): offer ten more lock screen designs on Lock and sleep
- **bar** (shell): put a plugin's widget on the bar when the plugin is turned on
- **lock** (shell): choose how the screen looks while locked, from ten designs in your theme's colours
- **atelier** (shell): add a quick panel to the Themes and Layouts buttons, on the right click unless you choose another
- **power** (shell): add a quick panel to the power button, with sleep, restart and shut down asking twice, and the power profile
- **apps** (shell): add a quick panel to the apps button, with every way to find and open an app
- **keep awake** (shell): add a quick panel to its button, with keeping awake for a while and locking
- **altscape** (shell): add a quick panel to the window switcher button, with its twelve layouts
- **plume** (shell): add a quick panel to the cursor button, with effects, finding the pointer and looks
- **bar** (shell): let you choose which click opens each widget's quick panel, on the Bar page
- **bar** (shell): leave a plugin's widget off the bar while the plugin is off
- **network speed** (shell): add a quick panel on the widget's click, with in and out, the last minute and totals
- **weather** (shell): add a quick panel on the weather widget's right click, with now, the next days and a refresh
- **focus** (shell): add a quick panel on the focus widget's right click, with the time left, more time and new lengths
- **timer** (shell): add a quick panel on the timer widget's right click, with pause, more minutes and new timers
- **media** (shell): open a quick panel on the media widget's right click, with the song, seek, buttons, volume, players and looks
- **control center** (shell): add the Everyday tools page for the built-in pack's settings
- **pack** (shell): add the AI helpers: ask, command, clipboard and tidy, each asking the AI agent you have installed
- **pack** (shell): add Night light, Battery guard, Break reminder and Disk watch
- **pack** (shell): add Weather and Network speed, with their bar widgets
- **pack** (shell): add Screen text, Timer and Focus, with the timer and focus bar widgets
- **pack** (shell): add Key hints, Command palette and System monitor
- **pack** (shell): add Calculator, Color picker, Emoji and Quick notes
- **plugins** (shell): add the kit the built-in pack shares: a keyboard-first panel, settings, commands and an AI agent asker
- **control center** (shell): open every plugin's page with the same strip and show plugin settings at one size
- **control center** (shell): show plugins as cards grouped by where they live, with their keys, page and switch
- **plugins** (shell): load and drop each plugin at once when it is switched, and switch them with qs ipc call aequalyn plugin
- **docks** (shell): make the first dock primary, where open apps that aren't pinned show, or nowhere if you choose
- **media** (shell): add Media, what is playing on the bar with a live visualizer, plate and looks, set on its own control center page
- (shell): move Clipscape settings into the Settings app and simplify the bar button
- (shell): port Clipscape clipboard, browser theme sync and Clipboard settings page

### Changed

- **plugins** (shell): remove the AI helpers from the built-in pack
- **bar** (shell): share the quick panel's parts so bar widgets can open quick panels of their own
- **plugins** (shell): keep the built-in pack in Plugins, marked built in, its settings shown when one is opened

### Fixed

- **lock** (core): show the song's cover, title and artist on Now playing and Dashboard, escaped so any title shows
- (core): remove passwordless sudo from browser theme helper
- **workspaces** (core): reserve persistent per-monitor workspace slots
- **media** (shell): hide the seek bar for live streams, whose length is endless
- **media** (shell): make covers with ImageMagick where libvips isn't installed
- **bar** (shell): open quick panels from a key or a command too, without taking the keyboard
- **scroll** (shell): follow the way the wheel or touchpad moved, sideways included, one step per swipe
- **docks** (shell): keep the add-app and context popups open
- **workspaces** (shell): show occupied workspaces beyond the configured slot count
- **workspaces** (shell): number bar pills by per-monitor workspace position

### Documentation

- **plugins** (shell): set out the quick panel a bar widget opens on its right click
- **plugins** (shell): set out the standard plugins follow, from the folder to the control center page

### Maintenance

- **keys** (core): remove the AI helpers' key bindings
- **clipscape** (shell): give the picker the Applications menu's heading, search line, chips and chosen row
- **panels** (shell): give Default apps and the power menu the Applications menu's frame and heading
- **bar** (shell): draw the quick panels like the Applications menu
- **pack** (shell): draw the pack's panels like the Applications menu

### Other

- (core): Fix clipboard after plugin modularity
- (shell): Fix clipboard after plugin modularity

## 0.0.5 - 2026-11-16

### Added

- **update** (core): run migrations/ on update
- **config** (core): ship custom top-bar layout in default settings.json
- **install** (installer): carry top-bar layout in install.toml [aequalyn]

### Fixed

- **workspaces** (core): focus empty numbered workspaces
- **branding** (core): render the Aequalyn mark in Fastfetch
- **install** (core): deploy the Aequalyn Fastfetch profile
- **ai** (core): run npm agents through mise Node LTS
- **ai** (core): replace Gemini CLI with Antigravity CLI
- **branding** (core): add Aequalyn fastfetch profile
- **settings** (core): ship clock and date preferences
- **settings** (core): enable calendar bar widget by default
- **settings** (core): ship workspace bar defaults
- **install** (core): live launcher uses the aequalyn-install icon
- **display** (core): use a fixed scale of 1 instead of auto-detection
- **session** (core): serialize shell launch to prevent two QuickShell instances
- **session** (core): prefer polkit-gnome over crashing hyprpolkitagent
- **bar** (shell): remove duplicate calendar button and dismiss popups outside
- **launcher** (shell): handle escape and deduplicate apps
- **picker** (shell): bind card previews to their collection
- **workspaces** (shell): open empty numbered slots
- **picker** (shell): share preview shapes across modes
- **picker** (shell): keep shaped preview cards visible
- **picker** (shell): apply card shapes across layouts
- **settings** (shell): use mise for Node dependent agents
- **settings** (shell): add Antigravity CLI setup
- **launcher** (shell): navigate categories with arrow keys
- **clock** (shell): customize date and calendar actions
- **bar** (shell): add configurable calendar widget
- **settings** (shell): use bar mark in control center
- **panel** (shell): close quick panel on outside click
- **bar** (shell): configure workspace count and labels
- **settings** (shell): use sudo askpass for privileged SDDM actions
- **install** (installer): retire first-boot config after it runs
- **install** (installer): honour fullwipe and never chainload another disk's Windows EFI
- **install** (installer): enable sddm in the target chroot

### Other

- (shell): Fix SDDM lockscreen theme apply flow

## 0.0.4 - 2026-11-15

### Added

- **plymouth** (core): add a live-media switch for the boot bar
- **ai** (core): add coding agents and default tool selection
- **plymouth** (core): install the calibration helper on migration
- **plymouth** (core): keep the boot bar moving on slower machines
- **plymouth** (core): sync progress bar to measured boot time after unlock
- **plymouth** (core): slower spinner/progress, password field under logo, red highlight on failure
- **launcher** (core): bind Super+Space to programs menu
- **plymouth** (core): add Aequalyn Plymouth theme + migration 20261509-1
- **hypr** (core): start gnome-keyring on session start (autologin support)
- **ai** (core): add per-user coding agent manager
- **migration** (core): add 20261509.sh (updater fix, SDDM, default theme, optional lockscreens)
- **sddm** (core): add 'install' command to download lock-screen pack
- **update** (core): sync optional SDDM lock screens when opted in
- **sddm** (core): add aequalyn-sddm helper for theme/autologin/preview
- **webapp** (core): put web apps in categories of your own, which can be added, renamed and removed
- **keys** (core): open Applications with Super + Space, as Super + D
- **themes** (core): add set --no-background to apply a theme's colours and keep the wallpaper
- **theme** (core): start fresh installs on the Basalt theme, not on wallpaper colours
- **shell** (shell): add default apps chooser launcher
- **launcher** (shell): add categorized programs menu
- **settings** (shell): add Apply button under each lock screen thumbnail
- **settings** (shell): show Lock Screens if marker OR extra themes present
- **settings** (shell): add AI tools management page
- **settings** (shell): conditional Lock Screens page + install button in About
- **settings** (shell): hide Lock Screens page unless lock screens installed
- **settings** (shell): add Lock Screens page for SDDM themes, autologin, preview
- **webapps** (shell): pick a category when adding a web app, filter by category and manage categories in the control center
- **altscape** (shell): add the Alt + Tab window switcher with twelve layouts, as a plugin with a native Window switcher page and a bar button
- **plume** (shell): add Plume, your own cursor with trails and halos, as a plugin with a Cursor page and a bar button
- **shell** (shell): blur the desktop behind full-screen panels in eight styles, with strength, darkness and a theme or neutral colour
- **atelier** (shell): bring back the picker types and the Theme picker page, with Slices first and its own shape, place and size for each picker
- **theme** (shell): bring back wallpaper colours, and let you choose whether colours follow the wallpaper and whether a theme brings its wallpapers
- **theme** (shell): colours come only from themes; remove wallpaper colours and the themes without wallpapers
- **atelier** (shell): themes bring their own wallpapers, and a wallpaper keeps the theme's colours
- **atelier** (shell): pick themes and wallpapers from slanted slices, the chosen one large in the middle
- **installer** (installer): enable gnome-keyring for all users
- **installer** (installer): ship aequalyn-ai-tool in /usr/local/bin
- **installer** (installer): set Aequalyn as default SDDM theme
- **installer** (installer): optional SDDM lock screens with marker
- **installer** (installer): copy SDDM themes/fonts and aequalyn-sddm to target

### Changed

- **plume** (shell): drop the About tab and logo from the Cursor page
- **atelier** (shell): remove the other picker types and the Theme picker page
- **settings** (shell): make each tab when first opened and keep pages with pictures, so they open at once

### Fixed

- **plymouth** (core): make the migration safe to run non-interactively
- **update** (core): write non-empty lockscreens marker
- **sddm** (core): write non-empty marker in install command
- **shell** (core): add a command to restart QuickShell
- **hypr** (core): let the full-screen panels open and close without Hyprland's fade, which showed the desktop sharp under them
- **settings** (shell): detach pkexec auth dialog so it isn't hidden behind Settings
- **bar** (shell): use the active theme accent for the launcher mark
- **atelier** (shell): show the slices only once their pictures have loaded, so they no longer flash empty or slide in
- **bar** (shell): draw a picture of the bar when it is shown, also one made while hidden
- **install** (installer): start the splash bar with the splash on unencrypted installs
- **install** (installer): actually install the Plymouth theme and calibrated splash

### Documentation

- **launcher** (shell): mention Super + Space next to Super + D

## 0.0.3 - 2026-11-14

### Added

- **keys** (core): open Arranging windows and wallpaper rotation in the control center
- **settings** (shell): show when the screen turns off, locks and sleeps on a timeline
- **atelier** (shell): show the real theme picker on its page, and pick its type, shape and place from pictures
- **settings** (shell): pin the live pictures on the Wallpaper, Theme and Window look pages
- **settings** (shell): split the Bar and Dock pages into tabs under a live picture of the desktop
- **settings** (shell): pin a live picture under a page's title while its choices scroll
- **atelier** (shell): choose the picker's type on the Theme picker page, and switch it with Ctrl+1..7
- **settings** (shell): open a control center page on a given sub page, and by Atelier's tab names
- **bar** (shell): open the quick panel from the gear, the control center on right click
- **bar** (shell): add a quick panel with tiles, brightness, volume and what is playing
- **settings** (shell): open the control center instead of the old settings panel
- **settings** (shell): add the control center window with a page for every setting
- **settings** (shell): add the control center's shared controls and services
- **atelier** (shell): switch for the theme and wallpaper switcher on the Panel tab
- **atelier** (shell): open themes and wallpapers in a switcher over the blurred desktop
- **atelier** (shell): make Showcase the default picker for themes and wallpapers
- **atelier** (shell): Showcase settings on the Panel tab: position, size, shape and parts
- **atelier** (shell): Showcase, a carousel picker with cards cut in the bar's end shapes
- **atelier** (shell): let a queued wallpaper command run a step once it finishes
- **atelier** (shell): favourites and recently used filters for themes and wallpapers

### Changed

- **settings** (shell): remove the old settings panel, the control center replaced it
- **atelier** (shell): open control center pages instead of Atelier's own window

### Fixed

- **session** (core): add ~/.local/bin to PATH once, not again on every shell restart
- **update** (core): read the whole updater before running it, and swap commands in as new files
- **install** (core): keep the browser picked for web apps across updates
- **update** (core): ship the updater with Aequalyn so it updates itself, and stop with a clear message when a step fails
- **install** (core): bring the sample wallpaper only on a first install
- **install** (core): keep every setting you changed across updates, and save a copy of them first
- **update** (installer): read the whole updater before running it, and swap commands in as new files
- **update** (installer): use the updater that keeps settings, updates itself and says where it stopped

### Maintenance

- **atelier** (shell): set the look panes in the control center's style
- **atelier** (shell): call it Themes and wallpapers where people see it

### Other

- (core): Fix agent skill provisioning into user home
- (core): Add package install commands and sudo askpass helper
- (core): Add aequalyn-provision-user to push agent skills
- (core): Per-monitor workspaces via m~ selectors and bar indexing
- (core): Per-monitor workspace blocks (omarchy-style)
- (core): Revert per-monitor workspace move experiments
- (core): Use closure-captured per-monitor workspace for move
- (core): Move and follow workspace on same monitor
- (core): Move windows to same-monitor workspace without following
- (core): Revert swipe/workspace experiments to original behavior
- (core): Fix swipe dispatch via hyprctl eval
- (core): Use directional per-monitor swipe gestures
- (core): Fix per-monitor swipe via live gesture
- (core): Per-monitor workspaces and swipe navigation
- (core): Move windows to workspace without following; dynamic workspaces
- (core): Tune 3-finger workspace swipe responsiveness
- (core): Add GitHub to default web apps; support brave-origin/edge/vivaldi/zen; dashboardicons; per-browser WM classes
- (core): Add YouTube, WhatsApp and Gmail to default web apps
- (core): Add Webapps support: aequalyn-webapp CLI, hyprland include, installer seeding
- (core): Screenshots: save every capture to ~/Pictures/Screenshots
- (core): Fix kitty-open hijacking the default file manager
- (core): Launch GUI installer directly instead of inside kitty
- (core): Resolve default terminal/browser/file manager from XDG defaults in Hyprland keybinds
- (core): Add file manager support to default apps helper
- (core): Add aequalyn-default-apps helper for Default apps settings
- (core): Remove Omarchy references from code and docs
- (core): Switch default file manager to Nautilus; make install.sh preserve user Hyprland/wallpaper/theme by default
- (core): Switch default file manager to nautilus; remove doannc2212 credit; add license section
- (core): Add GPL-3.0 license
- (shell): Add GUI package store page
- (shell): Add references to skill
- (shell): Add agents/skills for Aequalyn shell
- (shell): Clean up debug; per-monitor workspaces
- (shell): Fix workspace number display (use delegate index)
- (shell): Show per-monitor workspace index in bar
- (shell): Show per-monitor workspace numbers in bar
- (shell): Use toplevels for workspace activity
- (shell): Per-monitor active workspace indicators
- (shell): Per-monitor workspace indicators
- (shell): Show only active/non-empty workspaces
- (shell): Show all 10 workspace indicators per bar
- (shell): Add toggle to show web apps in dock
- (shell): Webapps: install missing browsers, dashboardicons note, launcher/dock icons for webapps
- (shell): Update web apps docs for new default apps
- (shell): Dock: resolve webapp icons from the user's local icon dirs
- (shell): Add Web apps page to Settings and document it in README
- (shell): Settings: screenshot shortcuts also save a file
- (shell): Make Bluetooth connect robust: auto-pair/connect and recover stuck pairings
- (shell): Send notification when a default app is changed
- (shell): Reload Hyprland when default terminal/browser/file manager changes
- (shell): Add file manager to Default apps settings
- (shell): Clean up debug logging in Default apps
- (shell): Add Default apps section to Settings
- (shell): Remove Omarchy references from code and comments
- (shell): Add license section to README
- (shell): Add GPL-3.0 license
- (installer): Make shell updates robust against local changes
- (installer): Fix agent skill provisioning during install and update
- (installer): Mention GitHub in seeded web apps list
- (installer): Update seeded web apps list in installer
- (installer): Wire Web apps into installer: seed toggle and browser default
- (installer): Online installs: build the pacman keyring before pacstrap
- (installer): Installer: 2 GiB ESP, scrollable log, working reboot, less UI jank
- (installer): Move Finish page inside StackLayout so it displays as step 6
- (installer): Fix QML installer: close stdin to tee so apply runs; stream progress to Finish page
- (installer): Add --simulate mode for safe install testing
- (installer): Recover display env when run under plain sudo
- (installer): Convert installer to QML with interactive timezone globe
- (installer): Add GPL-3.0 license

## 0.0.2 - 2026-11-13

### Added

- **layouts** (core): a click on a small window of a Focus layout makes it the main one
- **layouts** (core): light up both windows of a swap, as in Tableau
- **layouts** (core): outline settings for windows on Aequalyn's layouts, as in Tableau
- **layouts** (core): set the resize keys' step, and let the layout notification be turned off
- **layouts** (core): add Tableau's layout keys: picker, swap and focus by position, Alt+Tab, resize steps
- **install** (core): add --skip-hypr to preserve user's hyprland config on updates
- **bar** (shell): open the Bluetooth popup with qs ipc call bar bluetooth
- **bar** (shell): Bluetooth popup with remembered and nearby devices, like the Wi-Fi one
- **atelier** (shell): swap flash switch on the Layouts tab
- **atelier** (shell): outline and other-windows choices on the Layouts tab
- **atelier** (shell): resize step and layout notification switch on the Layouts tab
- **monitors** (shell): open the display manager on the screen you're on
- **monitors** (shell): add a brightness slider for built-in screens to the display manager
- **bar** (shell): set region limits as a share of the bar so they match on every screen
- **bar** (shell): give each region a fixed 600px before it scrolls by default
- **bar** (shell): size each region by its widgets and scroll only past a width you can set
- **install** (installer): add offline pacman keyring/db sync unit for offline installs
- **aequalyn-update** (installer): skip .config/hypr when re-applying dotfiles
- **installer** (installer): make aequalyn-update work out of the box
- **installer** (installer): add aequalyn-update to pull + re-apply dotfiles
- (installer): support legacy bios on full disk installs
- (installer): start the desktop on tty1 after login

### Changed

- **bar** (shell): split the bar's widgets into one file each with shared regions and slots

### Fixed

- **install** (core): keep the colours generated from the wallpaper across updates
- **install** (core): copy the shell without its .git and swap it in only once the copy is complete
- **update** (core): keep Aequalyn's own layout modules current on update
- **install** (core): do not leave aequalyn-install.desktop on installed targets (issue 1)
- **session** (core): make the QuickShell config start reliably
- **settings** (shell): check both clones for updates and run the update in a terminal
- **bluetooth** (shell): connect a newly paired device once pairing finishes, and list remembered and nearby devices
- **bar** (shell): start a full right region at its end after the bar loads
- **bar** (shell): scroll full regions with the mouse wheel and keep where you scrolled to
- **bar** (shell): draw no shapes for widgets scrolled out of their region
- **bar** (shell): read the wifi network from the device state so it never shows disconnected while connected
- **bar** (shell): never leave a widget drag stuck when its slot goes away or a popup takes the pointer
- **bar** (shell): keep right and center widgets against their side instead of leaving a gap
- **docks** (shell): stop the icon binding loop logged for every dock app at startup
- **bar** (shell): hide an empty system tray and unknown widgets instead of leaving blank shapes
- **bar** (shell): open the wifi and power profile popups only on the screen they were clicked on
- **bar** (shell): show the bluetooth tooltip instead of clipping it at the bar's edge
- **bar** (shell): show the window title right after the shell starts
- **bar** (shell): keep island widgets clear of notched and slanted ends
- **bar** (shell): give missing look settings their defaults instead of turning them off
- **settings** (shell): write settings.json atomically so the watcher never reads it half-written
- **bar** (shell): finish widget drags cleanly and drop them where the pointer is
- **bar** (shell): hide the slot and shape of widgets with nothing to show
- **bar** (shell): draw isles and pebbles again by letting the decor measure each widget slot
- **docks** (shell): stop blurring the area around the dock
- **docks** (shell): show app icons in the dock and app picker after installing new apps
- **aequalyn-update** (installer): force-reset untracked tree + sudo git on root-owned AQ_ROOT
- **install** (installer): 2 GB EFI/boot partition, editor choice, NextCloud hidden, SDDM autologin
- **apply** (installer): source aequalyn-detect --shell instead of parsing %q output
- **limine** (installer): publish snapshots during install
- **limine** (installer): let limine-entry-tool own the boot menu
- (installer): report the failing line when an install breaks
- (installer): always give limine a boot entry for the installed kernel
- (installer): write os-release without the symlink loop that stopped setup
- (installer): draw installer prompts on the terminal so gum cannot crash
- (installer): improve installer robustness and unattended flow

### Documentation

- (core): add Security.md with security concerns
- (core): describe the SDDM live boot flow
- **settings** (shell): list the layout keys in the shortcuts

### Other

- (core): Preserve wallpaper and theme selection across updates
- (core): Ignore shell/ (own repository)
- (shell): Add CPU power profile selector to battery icon
- (shell): Fix Atelier inheriting the shared theme as a plugin
- (shell): Use shared plugin registry and clean up settings
- (shell): Modularize shell into plugins and add settings updates section
- (shell): Remove bar widget when dragged off the bar
- (shell): Add padding/spacing between bar widgets to avoid overlap
- (shell): Drag bar widgets between sections on the bar
- (shell): Ensure Bluetooth devices are remembered (trust/pair on connect)
- (shell): Fix Top Bar plugin section overflow in settings arranger
- (shell): Run screenshot via execDetached
- (shell): Make screenshot button retriggerable
- (shell): Fix Wi-Fi popup window reference and positioning
- (shell): Add Escape to dismiss Wi-Fi popup
- (shell): Sync Wi-Fi popup visibility across screens
- (shell): Fix Wi-Fi popup anchoring and dismiss
- (shell): Add Wi-Fi selector popup and settings tab
- (installer): Treat shell/ as a live git clone during update
- (installer): Fetch latest aequalyn-shell during update
- (installer): Restart the shell after update

## 0.0.1 - 2026-11-12

### Added

- **install** (core): resolve shell and themes from sibling repos or GitHub
- **layouts** (core): add aequalyn-layout for per-workspace layouts
- **layouts** (core): add layout catalogue for the picker
- **layouts** (core): register layouts in Hyprland with promote, swap and resize
- **layouts** (core): add geometry for 33 window layouts
- **config** (core): add wallpaper, palette, atelier, layout and bar look settings and keybinds
- **session** (core): restore wallpaper mode at login
- **theme** (core): add scheme, contrast and auto light/dark to aequalyn-theme
- **wallpaper** (core): add rotation modes, transitions, live and painted wallpapers
- **themes** (core): add folder themes with Omarchy colors.toml support
- (core): add aequalyn dispatcher command
- (core): add aequalyn-settings for jq access to settings.json
- (core): add default wallpaper
- **settings** (core): export and import settings
- (core): add hardware detection, temperature and bluetooth audio
- (core): add screenshot, screen recording and snapshot commands
- **hypr** (core): apply settings, idle and screen power to Hyprland
- **hypr** (core): add look, colours, clipboard, idle and lock configs
- **palette** (core): apply and repaint the palette across apps
- **config** (core): add terminal, launcher, toolkit and btop configs
- **palette** (core): generate colours for every app with matugen
- **atelier** (shell): add Atelier for themes, wallpapers, layouts, bar and docks
- **atelier** (shell): add docks tab
- **atelier** (shell): add bar tab with shapes, looks and ensembles
- **atelier** (shell): add style tiles, stage and shared part editor
- **docks** (shell): add up to 16 docks styled with the bar or on their own
- **bar** (shell): paint shaped bars behind the widgets
- **atelier** (shell): open as docked panel, pop-out window or full screen
- **atelier** (shell): add layouts pane with per-workspace picker and Super+L cycle
- **atelier** (shell): add rotation and palette panes
- **atelier** (shell): add wallpaper service with tick and workspace follow
- **atelier** (shell): add grid, carousel, filmstrip, radial, list and spotlight layouts
- **atelier** (shell): add controls, cards and palette mock
- **theme** (shell): add folder themes, live preview palette and theme IPC
- **settings** (shell): add wallpaper, palette, atelier and bar look sections
- **style** (shell): add Aequalyn looks in five families and ensembles
- **style** (shell): add the painter shared by the bar and docks
- **power** (shell): add power menu
- **monitors** (shell): add display manager
- **bluetooth** (shell): add bluetooth service
- **idle** (shell): add caffeine idle inhibitor
- **clipboard** (shell): add clipboard history
- **osd** (shell): add volume and brightness OSD
- **notifications** (shell): add notification popups
- **launcher** (shell): add app launcher
- **bar** (shell): add clock and system info
- **theme** (shell): add curated palettes and wallpaper colour generation
- (installer): add repair tool
- (installer): add guided installer
- (installer): add install.toml and the apply library
- (installer): detect hardware

### Fixed

- (installer): release the disk before wiping it for a full install

### Documentation

- (core): document repositories, Atelier, wallpapers and layouts
- (core): add notes on the Quickshell base
- (shell): add README with Atelier, bar and docks screenshots
- (installer): add README

### Maintenance

- **layouts** (core): check every layout for 1 to 12 windows
- (core): add gitignore and version
- **style** (shell): check every look, ensemble and bar shape
- (shell): add gitignore
- (installer): add gitignore
