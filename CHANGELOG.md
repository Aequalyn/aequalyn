# Changelog

Every version of Aequalyn, newest first, and the commits it brought, from all of its repositories: `A.B.C.D-N`, where C moves for features, D for only bug fixes and -N for only small changes (see VERSIONING.md). The 0.0.x versions are reconstructed from the history (a run of feature commits, then of bug fixes, then of small changes), not releases people received. Written by `scripts/version.py`.

## 0.2.7.0  ·  2027-01-01

10 commits, 2027-01-01.

### Features (7)

- 2027-01-01  core: feat(safe): add aequalyn-safe to keep the version that works and put it back
- 2027-01-01  core: feat(update): take an update back by itself when it fails, is stopped or doesn't come up
- 2027-01-01  core: feat(session): take back an update the desktop never came up on before it starts again
- 2027-01-01  core: feat(packages): say right after a system update when something the desktop needs no longer starts
- 2027-01-01  core: feat(migrations): put the service that takes back a broken update in place on existing computers
- 2027-01-01  shell: feat(updates): show the version that is kept and go back to it from the Updates page
- 2027-01-01  shell: feat(i18n): translate the safe updates into every language

### Small changes (3)

- 2027-01-01  shell: docs(customisation): describe going back to the version that is kept
- 2027-01-01  core: test(update): break real updates in every way and check that every file comes back
- 2027-01-01  core: docs(update): make it a rule that an update never leaves a computer broken

## 0.2.6.0  ·  2027-01-01

19 commits, 2027-01-01.

### Features (15)

- 2027-01-01  core: feat(keybinds): open the live view picker with Super + Alt + W and turn on the device card for new installations
- 2027-01-01  pkgs: feat(packages): add gvfs-mtp and gvfs-gphoto2 for phones and cameras
- 2027-01-01  shell: feat(plugged): show a card for what is plugged in to open it, import its new photos or eject it
- 2027-01-01  shell: feat(tidy): put files away by your own rules for any folder or file, with a preview and undo
- 2027-01-01  shell: feat(pinview): keep a small live view of a part of a window on top of everything
- 2027-01-01  shell: feat(whatsnew): show what is new after an update with a button for each thing
- 2027-01-01  shell: feat(tips): add tips and a guide for dock folders, calendars and live views
- 2027-01-01  shell: feat(plugins): list the new plugins with their settings and make them searchable
- 2027-01-01  shell: feat(i18n): translate folders, calendars, devices, tidy rules and news into every language
- 2027-01-01  core: feat(plugged): add aequalyn-plugged to watch, open, import from and eject devices
- 2027-01-01  core: feat(tidy): add aequalyn-tidy to put files away by rules and take it back
- 2027-01-01  core: feat(migrations): install phone and camera support on existing computers
- 2027-01-01  shell: feat(docks): put apps in folders and glue two apps together so one click opens both
- 2027-01-01  shell: feat(calendar): show events from your calendars, remind you and join the call from the clock's calendar
- 2027-01-01  core: feat(calendar): add aequalyn-calendar to read events from calendar links and files

### Bug fixes (1)

- 2027-01-01  shell: fix(docks): place glued apps side by side as soon as Hyprland knows their windows

### Small changes (3)

- 2027-01-01  core: docs(release): publish Aequalyn 0.2.6.0
- 2027-01-01  core: docs(skill): list aequalyn-calendar, aequalyn-plugged and aequalyn-tidy
- 2027-01-01  shell: docs(customisation): describe dock folders, calendars and the new plugins

## 0.2.5.0  ·  2027-01-01

18 commits, 2027-01-01.

### Features (15)

- 2027-01-01  shell: feat(i18n): translate the everyday plugins, the guides and the tips into every language
- 2027-01-01  core: feat(keybinds): add undo, today, the privacy moment and the guides with Super + Alt + Z, Y, P and G
- 2027-01-01  shell: feat(plugins): list the new plugins with their settings and make them searchable
- 2027-01-01  core: feat(startup): remember the open apps with aequalyn-windows and open them again at login
- 2027-01-01  core: feat(today): add aequalyn-today to list what was downloaded, captured, opened and copied
- 2027-01-01  core: feat(security): add aequalyn-lost-check to tell what protects a lost computer
- 2027-01-01  shell: feat(kit): tell which parts of the shell were opened by hand
- 2027-01-01  shell: feat(notifications): bring a message back in an hour, tonight or tomorrow
- 2027-01-01  shell: feat(startup): bring the open apps back after a restart, apart from the chosen start-up apps
- 2027-01-01  shell: feat(undo): take back the last setting, closed window, file change or wallpaper with one key
- 2027-01-01  shell: feat(today): show what was copied, downloaded, captured and opened today in one timeline
- 2027-01-01  shell: feat(lock): show whose computer it is on the lock screen and what protects it if it gets lost
- 2027-01-01  shell: feat(privacy): cover the screens, mute the microphone and hold messages back with one key
- 2027-01-01  shell: feat(howto): show how to do things step by step on the real settings
- 2027-01-01  shell: feat(tips): show a tip a day for the first week, a number of days or always

### Small changes (3)

- 2027-01-01  core: docs(release): publish Aequalyn 0.2.5.0
- 2027-01-01  shell: docs(customisation): describe window memory, undo, today, the privacy moment, guides and tips
- 2027-01-01  core: docs(skill): list aequalyn-windows, aequalyn-today and aequalyn-lost-check

## 0.2.4.2  ·  2026-12-31

3 commits, 2026-12-31.

### Bug fixes (2)

- 2026-12-31  shell: fix(settings): let the previews in the Control Center scroll away with the page so the settings get the whole of it
- 2026-12-31  shell: fix(settings): show the whole widget list on the Bar page inside its box

### Small changes (1)

- 2026-12-31  core: docs(release): publish Aequalyn 0.2.4.2

## 0.2.4.1  ·  2026-12-30

5 commits, 2026-12-30.

### Bug fixes (4)

- 2026-12-30  shell: fix(island): name its layer clear of the blur rule so a closed island leaves no blurred patch at the top
- 2026-12-30  shell: fix(bar): draw the arrange backdrop with the Behind panels style instead of the compositor's whole-screen blur
- 2026-12-30  shell: fix(overlay): show the processor's first reading after a moment instead of 0% for a second and a half
- 2026-12-30  shell: fix(overlay): draw the open overlay's backdrop with the Behind panels style and stop blurring the whole screen behind pinned cards

### Small changes (1)

- 2026-12-30  core: docs(release): publish Aequalyn 0.2.4.1

## 0.2.4.0  ·  2026-12-30

15 commits, 2026-12-30.

### Features (12)

- 2026-12-30  core: feat(keybinds): open the island, modes, overlay and screen time with Super + Alt + I, M, O and J in every session
- 2026-12-30  shell: feat(bar): let quick panels glide out of the bar as they open
- 2026-12-30  shell: feat(island): add an island at the top edge with music, the week, quick switches and a tray for files
- 2026-12-30  shell: feat(modes): add work, personal, gaming and sleep modes that put everything back when they end
- 2026-12-30  shell: feat(overlay): add small movable windows over anything for sound, resources, media, notes and a crosshair
- 2026-12-30  shell: feat(screen-time): count how long each app is used, on this computer only
- 2026-12-30  shell: feat(plugins): list the island, modes, overlay and screen time with their settings
- 2026-12-30  shell: feat(i18n): translate the island, modes, overlay and screen time into every language
- 2026-12-30  shell: feat(bar): let each part of a free bar be vertical
- 2026-12-30  shell: feat(bar): let the left, middle and right part of the bar go anywhere on the screen, each at its own size
- 2026-12-30  shell: feat(settings): choose a fixed or a free bar, arrange its parts, lock them and keep windows clear of them
- 2026-12-30  shell: feat(i18n): translate the free bar's settings into every language

### Small changes (3)

- 2026-12-30  core: docs(release): publish Aequalyn 0.2.4.0
- 2026-12-30  shell: docs(plugins): describe the island, modes, overlay and screen time
- 2026-12-30  shell: docs(bar): describe the fixed and the free bar

## 0.2.3.1  ·  2026-12-27

2 commits, 2026-12-27.

### Bug fixes (1)

- 2026-12-27  shell: fix(notifications): open a web app's message in that web app's window and any other website's in the browser window that shows it

### Small changes (1)

- 2026-12-27  core: docs(release): publish Aequalyn 0.2.3.1

## 0.2.3.0  ·  2026-12-27

6 commits, 2026-12-27.

### Features (4)

- 2026-12-27  shell: feat(notifications): show each website and app by its own name, one card for each sender, in three styles, with replies, quiet hours and rules
- 2026-12-27  shell: feat(settings): give Notifications a full page for style, place, time, do not disturb, apps, websites and closed browsers
- 2026-12-27  shell: feat(i18n): translate the notification settings into every language
- 2026-12-27  core: feat(notifications): add aequalyn-web-notifications to keep a browser receiving with no window open

### Small changes (2)

- 2026-12-27  core: docs(release): publish Aequalyn 0.2.3.0
- 2026-12-27  shell: docs(notifications): describe the new styles, rules and settings

## 0.2.2.0  ·  2026-12-27

9 commits, 2026-12-27.

### Features (3)

- 2026-12-27  shell: feat(i18n): translate the system package updates into every language
- 2026-12-27  shell: feat(updates): system packages, update notifications and check interval
- 2026-12-27  core: feat(updates): check and update Arch + AUR, Flatpak, Snap and AppImages

### Bug fixes (3)

- 2026-12-27  shell: fix(updates): never stop a system upgrade for the memory it uses
- 2026-12-27  shell: fix(updates): show package updates in the Control Center's style, with their list, their terminal and one notification for what is new
- 2026-12-27  core: fix(updates): check packages against fresh lists, name what could not be checked and keep Market AppImages to their reviewed files

### Small changes (3)

- 2026-12-27  core: docs(release): publish Aequalyn 0.2.2.0
- 2026-12-27  shell: docs(updates): describe the package sources and the notifications
- 2026-12-27  core: docs(updates): describe the system package updates

## 0.2.1.1  ·  2026-12-26

4 commits, 2026-12-26.

### Bug fixes (1)

- 2026-12-26  core: fix(wallpaper): make a preview again when its wallpaper has changed

### Small changes (3)

- 2026-12-26  core: docs(release): publish Aequalyn 0.2.1.1
- 2026-12-26  themes: style(themes): small adjustments
- 2026-12-26  site: style(themes): small adjustments

## 0.2.1.0  ·  2026-12-26

11 commits, 2026-12-26.

### Features (4)

- 2026-12-26  themes: feat(themes): add Christmas and Christmas Day, a snowy forest with still and live wallpapers of the mark and the name
- 2026-12-26  themes: feat(themes): add New Year 2027 and New Year 2027 Day, a city under fireworks with still and live wallpapers of the mark and the name
- 2026-12-26  themes: feat(themes): give every system the Christmas and New Year themes from the start
- 2026-12-26  site: feat(themes): dress the site for Christmas with falling snow and for New Year 2027 with fireworks, by night and by day

### Small changes (7)

- 2026-12-26  core: docs(release): publish Aequalyn 0.2.1.0
- 2026-12-26  github: docs(readme): count the four new themes
- 2026-12-26  site: docs(themes): show the Christmas and New Year themes in the docs in every language
- 2026-12-26  site: docs(readme): say where the season's themes live
- 2026-12-26  site: docs(news): thank everyone who told us what broke in the 0.2.0.0 post in every language
- 2026-12-26  site: docs(news): thank everyone who tested Aequalyn in the Christmas post in every language
- 2026-12-26  site: docs(news): wish everyone a Merry Christmas and a Happy New Year in every language

## 0.2.0.0  ·  2026-12-26

26 commits, 2026-12-26.

### Features (2)

- 2026-12-26  iso: feat(iso): name a built ISO after its Aequalyn version instead of the day
- 2026-12-26  site: feat(home): show the desktop in photos and count all 38 window layouts

### Bug fixes (6)

- 2026-12-26  core: fix(hyprland): keep the live window border's turn within the speed Hyprland takes, so no error shows on battery
- 2026-12-26  iso: fix(live): give the login screens the theme's colours without asking for the password
- 2026-12-26  shell: fix(gate): ask for the password again after a wrong one, up to three times, in every session
- 2026-12-26  shell: fix(gate): offer Always allow this only where it works and keep it only once the password was right
- 2026-12-26  core: fix(login): give the login screens the theme's colours without asking for the password, on installed systems too
- 2026-12-26  shell: fix(atelier): write the Slices picker's titles in the interface font

### Small changes (18)

- 2026-12-26  core: docs(release): bring the list of Aequalyn 0.2.0.0 up to date
- 2026-12-26  site: docs(download): say that an ISO you build yourself is named after its version too, in every language
- 2026-12-26  core: docs(release): list the last fixes in Aequalyn 0.2.0.0
- 2026-12-26  lockscreens: docs: say the repository is empty, where the themes live now and why it stays
- 2026-12-26  lockscreens: chore: remove the login themes made by others, which nothing installs any more
- 2026-12-26  github: docs(profile): describe Aequalyn as it is now, with downloads, languages and more of the fresh pictures
- 2026-12-26  core: docs(release): publish Aequalyn 0.2.0.0
- 2026-12-26  site: docs(download): name the parts of the 0.2.0.0 ISO in every language
- 2026-12-26  site: docs(news): announce Aequalyn 0.2.0.0 and what is new since 0.1.0.0 in every language
- 2026-12-26  iso: docs(readme): show the live desktop
- 2026-12-26  site: docs(i18n): translate the new lines of the readmes into the eleven languages
- 2026-12-26  github: docs(profile): show Aequalyn FM and the gaming console
- 2026-12-26  market: docs(readme): show the Market as it looks in the Store
- 2026-12-26  core: docs: show the Control Center, the sessions, the lock and every login screen in pictures
- 2026-12-26  shell: docs(readme): show the desktop, every picker and the newer pages in fresh pictures
- 2026-12-26  core: docs(sddm): retake the ten login screens in the Aequalyn colours
- 2026-12-26  core: docs(layouts): draw all 38 window layouts in the Aequalyn colours
- 2026-12-26  installer: docs(screenshots): retake every page of the installer with its languages and the choice of desktop

## 0.1.31.0  ·  2026-12-25

10 commits, 2026-12-25.

### Features (6)

- 2026-12-25  shell: feat(i18n): add the texts for reporting a problem in every language
- 2026-12-25  shell: feat(control-center): add a text box with several lines
- 2026-12-25  shell: feat(control-center): add a Report a problem page in every session
- 2026-12-25  shell: feat(watchdog): say where to report a shell that keeps failing
- 2026-12-25  core: feat(issues): add a form for reporting a problem
- 2026-12-25  core: feat(report): gather what helps to find a problem without personal details, to read and send yourself

### Small changes (4)

- 2026-12-25  core: docs(release): publish Aequalyn 0.1.31.0
- 2026-12-25  site: docs(report): explain problem reports in every language
- 2026-12-25  shell: docs(control-center): describe the Report a problem page
- 2026-12-25  core: docs(report): describe problem reports in the readme and the script list

## 0.1.30.0  ·  2026-12-25

42 commits, 2026-12-25.

### Features (17)

- 2026-12-25  site: feat(i18n): translate the news, the privacy policy and the terms into the seven new languages
- 2026-12-25  site: feat(i18n): speak German, Portuguese, Polish, Swedish, Norwegian, Danish and Finnish on the site's pages
- 2026-12-25  shell: feat(input): offer the Spanish, Portuguese, Polish, Swedish, Norwegian, Danish and Finnish keyboard layouts
- 2026-12-25  shell: feat(i18n): translate the manual into the seven new languages
- 2026-12-25  shell: feat(i18n): translate the window switcher, firmware, gaming, networks, printing, screenshots and terminal cursor, and offer German, Portuguese, Polish, Swedish, Norwegian, Danish and Finnish
- 2026-12-25  shell: feat(i18n): translate Showcase, Plume and the plugin descriptions into the seven new languages
- 2026-12-25  shell: feat(i18n): translate media, the shortcuts and the clipboard into the seven new languages
- 2026-12-25  shell: feat(i18n): translate the Store, the welcome and the tools into the seven new languages
- 2026-12-25  shell: feat(i18n): translate the file manager and Atelier into the seven new languages
- 2026-12-25  shell: feat(i18n): translate the bar and its panels into the seven new languages
- 2026-12-25  shell: feat(i18n): translate the rest of the Control Center into the seven new languages
- 2026-12-25  shell: feat(i18n): translate the Control Center's pages into German, Portuguese, Polish, Swedish, Norwegian, Danish and Finnish
- 2026-12-25  shell: feat(i18n): translate the desktop's most used words into seven more languages and offer each once it is nearly complete
- 2026-12-25  installer: feat(i18n): speak German, Portuguese, Polish, Swedish, Norwegian, Danish and Finnish in the installer, and install the system in the language picked
- 2026-12-25  site: feat(site): choose the language from one list with every language by name on every screen, as on a phone, and switch to the menu button before the bar runs out of room
- 2026-12-25  site: feat(fonts): use the Aequalyn fonts with the letters of every language the site speaks
- 2026-12-25  core: feat(fonts): draw the letters of German, Polish, Danish, Norwegian and Portuguese, and the French and Spanish ones that were missing, in both Aequalyn fonts

### Bug fixes (4)

- 2026-12-25  site: fix(docs): keep a short name in code whole at the start of a table row
- 2026-12-25  site: fix(docs): show a list inside a list as a list instead of its HTML code
- 2026-12-25  site: fix(i18n): shorten the Polish menu so the bar fits at every width
- 2026-12-25  shell: perf(i18n): keep only the language in use in memory

### Small changes (21)

- 2026-12-25  core: docs(release): publish Aequalyn 0.1.30.0
- 2026-12-25  site: docs(i18n): translate the last architecture and shell paragraphs into every language
- 2026-12-25  site: docs(i18n): translate the rest of the plugin and look publishing pages into every language
- 2026-12-25  site: docs(i18n): translate the rest of the security page into every language
- 2026-12-25  market: docs(plugin): name all twelve languages a plugin can follow
- 2026-12-25  shell: docs(plugins): name all twelve languages a plugin can follow
- 2026-12-25  site: docs(i18n): translate the short table headings of the documentation too
- 2026-12-25  site: docs(i18n): bring the changed boot, login screen, FAQ, Control Center and installer paragraphs into all eleven languages
- 2026-12-25  site: docs(i18n): translate the app, cursor, wallpaper and look publishing pages into the seven new languages
- 2026-12-25  site: docs(i18n): translate the plugin and theme publishing pages into the seven new languages
- 2026-12-25  site: docs(i18n): translate the architecture, repository and contributing pages into the seven new languages
- 2026-12-25  site: docs(i18n): translate the security, watchdog and session lock pages into the seven new languages
- 2026-12-25  site: docs(i18n): translate the rest of the FAQ into the seven new languages
- 2026-12-25  site: docs(i18n): translate the first part of the FAQ into the seven new languages
- 2026-12-25  site: docs(i18n): translate the Store, Gaming, Market, plugins and floating windows pages into the seven new languages
- 2026-12-25  site: docs(i18n): translate the sessions, keybinds, virtual machines and download pages into the seven new languages
- 2026-12-25  site: docs(i18n): translate the introduction, installing, updating and help pages into the seven new languages
- 2026-12-25  site: docs(news): announce the seven new languages in every language of the site
- 2026-12-25  shell: docs(i18n): name the twelve languages and the new keyboard layouts
- 2026-12-25  installer: refactor(i18n): give each further language of the installer a table of its own
- 2026-12-25  shell: refactor(i18n): give each further language of the desktop a folder of its own

## 0.1.29.1  ·  2026-12-25

5 commits, 2026-12-25.

### Bug fixes (4)

- 2026-12-25  shell: fix(labwc): remove the Inactive opacity slider and stop promising opacity and blur, which labwc does not have
- 2026-12-25  shell: fix(labwc): save the window and input settings changed in Control Center instead of the old ones
- 2026-12-25  shell: fix(labwc): say that Border width and Corner radius apply as soon as you let go
- 2026-12-25  core: fix(labwc): draw window borders as wide as Border width says

### Small changes (1)

- 2026-12-25  core: docs(release): publish Aequalyn 0.1.29.1

## 0.1.29.0  ·  2026-12-25

7 commits, 2026-12-25.

### Features (4)

- 2026-12-25  shell: feat(firmware): add the service that looks for firmware and follows an install
- 2026-12-25  shell: feat(i18n): add the firmware texts in Romanian, Dutch, French and Spanish
- 2026-12-25  shell: feat(updates): show and install firmware updates on the Updates page in every session
- 2026-12-25  core: feat(firmware): look for firmware updates through fwupd and install one device's at a time safely

### Small changes (3)

- 2026-12-25  core: docs(release): publish Aequalyn 0.1.29.0
- 2026-12-25  shell: docs(updates): describe the firmware part of the Updates page
- 2026-12-25  core: docs(firmware): describe firmware updates in the readme and the script list

## 0.1.28.2  ·  2026-12-25

5 commits, 2026-12-25.

### Bug fixes (2)

- 2026-12-25  core: fix(session): start the next desktop of an automatic login with the updated login script so an update no longer waits for a reboot
- 2026-12-25  core: fix(labwc): start a copy of labwc without its extra privilege while a live window border is chosen so the border can load on Arch

### Small changes (3)

- 2026-12-25  core: docs(release): publish Aequalyn 0.1.28.2
- 2026-12-25  core: docs(sessions): say why live window borders run a copy of labwc
- 2026-12-25  core: docs(release): publish Aequalyn 0.1.28.2

## 0.1.28.1  ·  2026-12-25

2 commits, 2026-12-25.

### Bug fixes (1)

- 2026-12-25  core: fix(labwc): paint the live window border at least three pixels thick and round the corners so its light can be seen

### Small changes (1)

- 2026-12-25  core: docs(release): publish Aequalyn 0.1.28.1

## 0.1.28.0  ·  2026-12-25

28 commits, 2026-12-25.

### Features (16)

- 2026-12-25  shell: feat(startup): list every app that starts by itself on the Start-up page, with a switch and a way into your own list
- 2026-12-25  core: feat(startup): find and switch the apps that start at login through a service, an autostart entry or the session's own file
- 2026-12-25  shell: feat(live): let words drift in the theme's colours and share one editor for everything that moves
- 2026-12-25  shell: feat(showcase): let the widgets' words and cards move
- 2026-12-25  shell: feat(media): let the plate behind the widget move
- 2026-12-25  shell: feat(niri): include the live window border in the config
- 2026-12-25  shell: feat(settings): choose a live window border and its speed on the Window look page of every session
- 2026-12-25  core: feat(labwc): add a small library that paints a moving border on the focused window
- 2026-12-25  core: feat(hyprland): turn the focused window's border, and give apps one in the gaming session, while live borders are on
- 2026-12-25  core: feat(session): bring live window borders to niri and labwc at login, and to existing installs with an update
- 2026-12-25  shell: feat(style): add live lines, surfaces and ornaments that the graphics card moves over a look, in an endless loop
- 2026-12-25  shell: feat(bar): let the lines, the surface and the ornaments of the bar move
- 2026-12-25  shell: feat(docks): let the lines, the surface and the ornaments of each dock move
- 2026-12-25  shell: feat(panels): let the lines, the surface and the ornaments of panels, Aequalyn FM and the gaming console move
- 2026-12-25  shell: feat(settings): choose what moves under Live in the style editor, with a main switch and a battery choice on the Panels page
- 2026-12-25  shell: feat(kit): offer the live settings to community plugins

### Bug fixes (3)

- 2026-12-25  shell: fix(windows): keep the live window border moving on battery, at half the speed
- 2026-12-25  core: fix(hyprland): start a live window border as soon as it is chosen or wakes up instead of at the next focus
- 2026-12-25  shell: fix(settings): give the style editor the Control Center's tabs, joined buttons and rows, and show live looks as moving picture cards

### Small changes (9)

- 2026-12-25  shell: docs(startup): describe the apps that start by themselves
- 2026-12-25  core: docs(changelog): bring 0.1.28.0 up to date
- 2026-12-25  shell: docs(customisation): describe the live looks of Showcase and Media and when a window border starts
- 2026-12-25  core: docs(changelog): add live window borders to 0.1.28.0
- 2026-12-25  shell: docs(settings): describe the live window border
- 2026-12-25  core: docs(borders): describe live window borders in every session
- 2026-12-25  core: docs(changelog): add the style editor's new look to 0.1.28.0
- 2026-12-25  core: docs(release): publish Aequalyn 0.1.28.0
- 2026-12-25  shell: docs(style): explain live looks and their settings

## 0.1.27.0  ·  2026-12-25

6 commits, 2026-12-25.

### Features (3)

- 2026-12-25  shell: feat(bar): turn the equaliser and the noise removal on and off from the Sound panel
- 2026-12-25  core: feat(sound): equalise what plays and clean the microphone through PipeWire without changing the chosen devices
- 2026-12-25  shell: feat(sound): add an equaliser with ready-made curves and ten bands, and noise removal for the microphone, to the Sound page

### Small changes (3)

- 2026-12-25  shell: docs(sound): explain the equaliser and the noise removal
- 2026-12-25  core: docs(sound): describe the equaliser and the noise removal
- 2026-12-25  core: docs(release): publish Aequalyn 0.1.27.0

## 0.1.26.0  ·  2026-12-25

11 commits, 2026-12-24 to 2026-12-25.

### Features (6)

- 2026-12-25  shell: feat(screenshot): open every screenshot in an editor with arrows, text, blur, crop and more, the same in all three sessions
- 2026-12-25  shell: feat(control-center): add a Screenshots page and open the last screenshot again from the capture panel
- 2026-12-25  core: feat(screenshot): hold the screen still while a part is chosen and hand the picture to the editor before it is copied
- 2026-12-25  core: feat(keys): take screenshots in niri and labwc with the same command as on Hyprland so they reach the editor
- 2026-12-24  market: feat(market): approve plugin cava-wallpaper at d78d67390ce3 (#25)
- 2026-12-24  market: feat(market): approve plugin cava-wallpaper at 504b71aa9247 (#24)

### Bug fixes (2)

- 2026-12-25  shell: fix(keybinds): name niri's screenshot keys after what they take
- 2026-12-25  core: fix(hyprland): keep the selection's shade from fading into the screenshot

### Small changes (3)

- 2026-12-25  core: docs(release): publish Aequalyn 0.1.26.0
- 2026-12-25  shell: docs(screenshot): explain the editor, its keys and its settings
- 2026-12-25  core: docs(readme): describe the screenshot editor

## 0.1.25.0  ·  2026-12-24

3 commits, 2026-12-24.

### Features (1)

- 2026-12-24  market: feat(market): approve plugin cava-wallpaper at b5e8d9d48490 (#23)

### Bug fixes (1)

- 2026-12-24  shell: fix(store): run a plugin's new code right after an update instead of only after the shell restarts

### Small changes (1)

- 2026-12-24  core: docs(release): publish Aequalyn 0.1.25.0

## 0.1.24.1  ·  2026-12-24

11 commits, 2026-12-24.

### Bug fixes (6)

- 2026-12-24  shell: fix(fm): stop the shell from crashing when a click opens a folder while the clicked row's picture is still being taken
- 2026-12-24  shell: fix(fm): ignore the second click of a double click when the folder has already changed
- 2026-12-24  shell: fix(bar): stop a white block from flashing behind the bar's widgets when its groups part
- 2026-12-24  shell: fix(fm): stop a GIF preview from keeping every frame in memory until the watchdog restarts the shell
- 2026-12-24  shell: fix(fm): sort folders of thousands of files at once instead of freezing the shell until the watchdog restarts it
- 2026-12-24  shell: fix(fm): leave a file's cell alone when its folder changed before it was placed

### Small changes (5)

- 2026-12-24  core: docs(changelog): add the file manager's crash fix to 0.1.24.1
- 2026-12-24  core: docs(changelog): add the bar's white block fix to 0.1.24.1
- 2026-12-24  core: docs(release): publish Aequalyn 0.1.24.1
- 2026-12-24  shell: docs(fm): explain how a folder's rows change order
- 2026-12-24  shell: docs(watchdog): give the memory limit and check interval in use

## 0.1.24.0  ·  2026-12-24

5 commits, 2026-12-24.

### Features (3)

- 2026-12-24  shell: feat(fm): read what folders hold and what is written in files in the background
- 2026-12-24  shell: feat(fm): show full details for every folder and file in the preview pane and keep them up to date
- 2026-12-24  shell: feat(settings): add a switch for every detail in the file preview

### Small changes (2)

- 2026-12-24  core: docs(release): publish Aequalyn 0.1.24.0
- 2026-12-24  shell: docs(fm): explain where the preview's details come from

## 0.1.23.0  ·  2026-12-24

3 commits, 2026-12-24.

### Features (1)

- 2026-12-24  shell: feat(fm): drag the sidebar's rows and sections into any order and drop folders on the bookmarks to add them

### Small changes (2)

- 2026-12-24  core: docs(release): publish Aequalyn 0.1.23.0
- 2026-12-24  shell: docs(fm): explain how the sidebar is put in order

## 0.1.22.0  ·  2026-12-24

7 commits, 2026-12-24.

### Features (2)

- 2026-12-24  shell: feat(fm): give the windows looks, layouts, effects, a columns view, quick look, a key list and your own actions
- 2026-12-24  shell: feat(control-center): add the Files page for everything Aequalyn FM can change

### Bug fixes (2)

- 2026-12-24  shell: fix(fm): draw the address field's icons instead of writing their names
- 2026-12-24  shell: fix(fm): pick the rows a selection box covers and name the side the sidebar moves to

### Small changes (3)

- 2026-12-24  core: docs(release): publish Aequalyn 0.1.22.0
- 2026-12-24  core: docs(readme): name the Files page
- 2026-12-24  shell: docs(fm): explain the Files page and the new keys

## 0.1.21.0  ·  2026-12-24

7 commits, 2026-12-24.

### Features (4)

- 2026-12-24  pkgs: feat(desktop): bring what printing needs with every new install
- 2026-12-24  shell: feat(printers): add a Printers page that turns printing on, finds and adds printers and shows what waits
- 2026-12-24  shell: feat(fm): print documents, pictures and text from the right-click menu
- 2026-12-24  core: feat(printing): add aequalyn-printing to turn printing on, find and add printers and print files through CUPS

### Small changes (3)

- 2026-12-24  core: docs(release): publish Aequalyn 0.1.21.0
- 2026-12-24  core: docs(printing): name aequalyn-printing and the Printers page
- 2026-12-24  shell: docs(printers): explain the Printers page and how to print

## 0.1.20.0  ·  2026-12-24

24 commits, 2026-12-24.

### Features (8)

- 2026-12-24  shell: feat(settings): keep the terminal cursor's look in the settings and give it to the terminals
- 2026-12-24  shell: feat(plume): write down what the mouse cursor wears so the terminals can wear the same
- 2026-12-24  shell: feat(control-center): add the Terminal cursor page with a moving preview
- 2026-12-24  core: feat(terminals): add aequalyn-terminal-cursor, which gives the terminals' text cursor a light, embers, a trail and a halo
- 2026-12-24  core: feat(theme): recolour the terminals' cursor with every theme change
- 2026-12-24  iso: feat(iso): ask for the update channel in the build menu (AQ_CHANNEL env still wins)
- 2026-12-24  iso: feat(iso): choose the ISO's update channel with AQ_CHANNEL (stable default, edge follows main)
- 2026-12-24  market: feat(market): approve plugin cava-wallpaper at 1663307c1dfe (#22)

### Bug fixes (8)

- 2026-12-24  shell: perf(panels): open bar panels on Hyprland about twice as fast by sharing the click layers around them instead of making new ones each time
- 2026-12-24  core: fix(theme): give open foot windows the new colours, which they kept from when they started
- 2026-12-24  core: fix(terminals): let open kitty, Ghostty and foot windows follow a change of the cursor's shape, blinking and colour
- 2026-12-24  core: fix(install): bring the terminals' cursor to the new version with every update
- 2026-12-24  core: fix(terminals): end the cursor's comet and ribbon trails at the cursor instead of in front of it
- 2026-12-24  shell: fix(control-center): type the terminal cursor's preview letter by letter, with its trail ending at the cursor
- 2026-12-24  shell: fix(watchdog): never hand a community plugin a terminal's settings folder
- 2026-12-24  core: fix(store): refuse community plugins that ask for a terminal's settings folder

### Small changes (8)

- 2026-12-24  core: docs(release): publish Aequalyn 0.1.20.0
- 2026-12-24  core: docs(release): publish Aequalyn 0.1.20.0
- 2026-12-24  shell: docs(control-center): say that open terminals follow the cursor's settings
- 2026-12-24  core: docs(themes): describe aequalyn-foot-live
- 2026-12-24  core: docs(release): publish Aequalyn 0.1.20.0
- 2026-12-24  core: docs(release): publish Aequalyn 0.1.20.0
- 2026-12-24  shell: docs(control-center): describe the Terminal cursor page
- 2026-12-24  core: docs(terminals): describe aequalyn-terminal-cursor

## 0.1.19.0  ·  2026-12-24

5 commits, 2026-12-24.

### Features (3)

- 2026-12-24  shell: feat(kit): give split plugins the sound's levels, Now Playing's visuals and the looks a surface can follow
- 2026-12-24  shell: feat(store): say in every language when a plugin follows the sound playing
- 2026-12-24  core: feat(store): let split plugins declare that they follow the sound playing and say it before installing

### Small changes (2)

- 2026-12-24  core: docs(release): publish Aequalyn 0.1.19.0
- 2026-12-24  market: docs(plugins): describe the sound need, KitVisualizer and KitLook for split plugins

## 0.1.18.0  ·  2026-12-24

10 commits, 2026-12-24.

### Features (4)

- 2026-12-24  shell: feat(settings): say how to choose the Aequalyn theme inside Telegram, in every language
- 2026-12-24  core: feat(apps): let GIMP, darktable, Blender, mpv, VLC, Telegram, Element and the JetBrains IDEs follow the theme
- 2026-12-24  shell: feat(settings): choose on the Theme page whether apps are opened again so they change with the theme
- 2026-12-24  core: feat(apps): open apps that read their colours only at start again after a theme change, on their own workspace and only when nothing open would be lost

### Bug fixes (3)

- 2026-12-24  shell: fix(niri): let Qt apps follow the theme while they are open, as in the other sessions
- 2026-12-24  core: fix(apps): recolour open Konsole, Zathura and btop windows as the theme changes and give KDE apps the theme outside Plasma
- 2026-12-24  core: fix(browser-theme): colour Firefox from the Browsers switch alone, by the names today's Firefox uses, and take out what 0.1.16.0 added beside it

### Small changes (3)

- 2026-12-24  core: docs(release): publish Aequalyn 0.1.18.0
- 2026-12-24  shell: docs(apps): describe which apps follow the theme and when an app is opened again
- 2026-12-24  core: docs(themes): describe the new app themes, the browsers' own helper and aequalyn-reopen

## 0.1.17.0  ·  2026-12-24

2 commits, 2026-12-24.

### Features (1)

- 2026-12-24  pkgs: feat(lists): install qBittorrent instead of Transmission with the Casual profile

### Small changes (1)

- 2026-12-24  core: docs(release): publish Aequalyn 0.1.17.0

## 0.1.16.0  ·  2026-12-24

7 commits, 2026-12-24.

### Features (2)

- 2026-12-24  shell: feat(settings): choose on the Theme page which installed apps follow the desktop's colours
- 2026-12-24  core: feat(apps): dress seventeen more terminals, editors, browsers and desktop apps in the theme's colours, each of which can be left out

### Bug fixes (2)

- 2026-12-24  core: fix(qt): recolour open Qt apps as the theme changes and keep selected text readable on the accent colour
- 2026-12-24  core: fix(apps): keep the user's own Zed theme, VS Code comments, linked settings files and backups intact when app colours are applied or turned off

### Small changes (3)

- 2026-12-24  core: docs(release): publish Aequalyn 0.1.16.0
- 2026-12-24  shell: docs(settings): describe the apps that follow the theme and how to leave one out
- 2026-12-24  core: docs(themes): describe the apps that follow the palette and how to add one

## 0.1.15.0  ·  2026-12-24

6 commits, 2026-12-24.

### Features (3)

- 2026-12-24  shell: feat(settings): add a Start-up page where each session, or several together, opens its apps on a chosen workspace and screen
- 2026-12-24  core: feat(launch): size an app for the screen it will open on with --screen
- 2026-12-24  core: feat(startup): open the user's start-up apps once per login, each on its workspace and screen or the main one when that is not plugged in

### Small changes (3)

- 2026-12-24  core: docs(release): publish Aequalyn 0.1.15.0
- 2026-12-24  shell: test(settings): check how sessions share start-up lists and which screen an app falls back to
- 2026-12-24  shell: docs(settings): describe the Start-up page

## 0.1.14.2  ·  2026-12-24

4 commits, 2026-12-24.

### Bug fixes (2)

- 2026-12-24  shell: fix(bar): keep clicks made beside an open widget panel from reaching its buttons on Hyprland
- 2026-12-24  shell: fix(panels): keep clicks made beside the Clipscape and Showcase panels from reaching their buttons on Hyprland

### Small changes (2)

- 2026-12-24  core: docs(release): publish Aequalyn 0.1.14.2
- 2026-12-24  shell: test(bar): check that no bar panel takes the clicks made outside it

## 0.1.14.1  ·  2026-12-24

2 commits, 2026-12-24.

### Bug fixes (1)

- 2026-12-24  core: fix(store): install wallpaper packs without failing after their files are copied, and test installing, repeating and removing one

### Small changes (1)

- 2026-12-24  core: docs(release): publish Aequalyn 0.1.14.1

## 0.1.14.0  ·  2026-12-23

9 commits, 2026-12-23.

### Features (2)

- 2026-12-23  iso: feat(iso): add aequalyn-iso-publish, one GitHub release per version with an upload that can go on, and write the version into the ISO
- 2026-12-23  site: feat(iso): offer the newest released ISO as one file at /iso/latest, joined, checked and sent to the host by a workflow

### Bug fixes (2)

- 2026-12-23  site: fix(iso): read the host's copy back in a few large, paced ranges and wait out a refusal, as the web server blocked a hundred quick requests
- 2026-12-23  site: fix(site): lead the footer's Get the ISO to the download page instead of the build one

### Small changes (5)

- 2026-12-23  core: docs(release): add the ISO check fix to Aequalyn 0.1.14.0
- 2026-12-23  core: docs(release): publish Aequalyn 0.1.14.0
- 2026-12-23  iso: docs(iso): describe releasing an ISO, on GitHub in parts and on aequalyn.com as one file
- 2026-12-23  site: docs(iso): put the one-file download first on the site, in five languages, and explain how the ISO reaches the host
- 2026-12-23  core: docs: link the one-file ISO download and say how a release's ISO is published

## 0.1.13.0  ·  2026-12-23

9 commits, 2026-12-23.

### Features (5)

- 2026-12-23  shell: feat(i18n): translate the remaining settings, look and Store texts into every language and keep long labels clear of their buttons
- 2026-12-23  shell: feat(control-center): bring the bar, dock, panels, theme, wallpaper and shortcut settings to the same roomy layout, with long explanations beside their title
- 2026-12-23  shell: feat(store): lay the Store's forms and plugin settings out like the Control Center, with its cards as they were
- 2026-12-23  shell: feat(control-center): show the clipboard, window switcher, cursor, media and Showcase settings in the same roomy layout, a section for each heading
- 2026-12-23  shell: feat(control-center): lay every page out with its topic on the left and roomy, readable settings beside it, with previews as they were

### Bug fixes (1)

- 2026-12-23  shell: fix(updates): keep the compositor's blur from showing around the shaped edges of the install and update terminal in every session

### Small changes (3)

- 2026-12-23  core: docs(release): add the terminal blur fix to Aequalyn 0.1.13.0
- 2026-12-23  core: docs(release): publish Aequalyn 0.1.13.0
- 2026-12-23  shell: docs(plugins): describe the roomy settings layout and check that the Store shares it

## 0.1.12.0  ·  2026-12-23

4 commits, 2026-12-23.

### Features (2)

- 2026-12-23  shell: feat(console): show every shape, surface, fill, line and ornament of the bar and the docks on the console's cards, picked with the controller or in the Control Center
- 2026-12-23  shell: feat(console): let the game, launcher and app tiles and the app picker wear the whole look, with covers cut to its shape

### Bug fixes (1)

- 2026-12-23  shell: fix(panels): keep corner ornaments on the shape when its ends lean in, instead of floating beside it or being cut off

### Small changes (1)

- 2026-12-23  core: docs(release): publish Aequalyn 0.1.12.0

## 0.1.11.0  ·  2026-12-23

2 commits, 2026-12-23.

### Features (1)

- 2026-12-23  shell: feat(panels): let the updates and installs window follow the panels' look, with a look of its own or its plain frame by choice

### Small changes (1)

- 2026-12-23  core: docs(release): publish Aequalyn 0.1.11.0

## 0.1.10.1  ·  2026-12-23

2 commits, 2026-12-23.

### Bug fixes (1)

- 2026-12-23  shell: fix(console): list ConsoleWear in the console's qmldir so the gaming session loads again, and test every plugin's qmldir for a missing type

### Small changes (1)

- 2026-12-23  core: docs(release): publish Aequalyn 0.1.10.1

## 0.1.10.0  ·  2026-12-23

2 commits, 2026-12-23.

### Features (1)

- 2026-12-23  shell: feat(kit): let a split plugin's display half wear the bar's panel look through KitPanelBody

### Small changes (1)

- 2026-12-23  core: docs(release): publish Aequalyn 0.1.10.0

## 0.1.9.0  ·  2026-12-23

8 commits, 2026-12-23.

### Features (4)

- 2026-12-23  shell: feat(control-center): add a Gaming console page for what the console follows, its colors, covers, text size and wallpaper
- 2026-12-23  shell: feat(console): go through the console's looks and colors from its own settings with a controller
- 2026-12-23  shell: feat(console): wear the look and colors of the panels, the bar, the dock or the theme on the gaming console
- 2026-12-23  shell: feat(settings): keep what the gaming console's look and colors follow, in every desktop's settings

### Bug fixes (1)

- 2026-12-23  shell: fix(console): count a dock that doesn't say so as following the bar, as the docks do, and line the look editor up on its page

### Small changes (3)

- 2026-12-23  core: docs(release): publish Aequalyn 0.1.9.0
- 2026-12-23  shell: docs(console): describe the Gaming console page and what the console follows
- 2026-12-23  core: docs(gaming): tell how the console follows the desktop's look

## 0.1.8.0  ·  2026-12-23

4 commits, 2026-12-23.

### Features (2)

- 2026-12-23  shell: feat(keybinds): draw the keys that live elsewhere as rows with key chips, like the keys above them
- 2026-12-23  core: feat(theme): run the user's own hooks from ~/.config/aequalyn/hooks after a palette or font change

### Small changes (2)

- 2026-12-23  core: docs(release): publish Aequalyn 0.1.8.0
- 2026-12-23  core: docs(themes): document the user's palette and font hooks

## 0.1.7.0  ·  2026-12-23

45 commits, 2026-12-22 to 2026-12-23.

### Features (23)

- 2026-12-23  shell: feat(panels): let every kind of panel, the bar and the docks draw their border in a custom color
- 2026-12-23  shell: feat(showcase): follow a custom border color on the showcase cards
- 2026-12-23  shell: feat(control-center): give the theme, wallpaper, dock and bar previews the theme picker's size
- 2026-12-23  shell: feat(control-center): grow each page's preview and the theme and login-screen pictures with the window
- 2026-12-23  shell: feat(control-center): size the Control Center by the screen and let the home preview fill the page
- 2026-12-23  shell: feat(store): size the Store by the screen and grow its cards and their pictures with it
- 2026-12-23  market: feat(market): approve plugin pony-yt at 529fe5bb4a8a (#20)
- 2026-12-22  market: feat(market): approve plugin pony-yt at 11837da1c9b0 (#19)
- 2026-12-22  market: feat(market): approve plugin pony-yt at c6cb15268298 (#18)
- 2026-12-22  market: feat(market): approve plugin pony-yt at 149fb23ed7e8 (#17)
- 2026-12-22  core: feat(scripts): provision the core aequalyn skill without hardcoded paths
- 2026-12-22  shell: feat(scripts): help intercepts for tools and plugin helpers
- 2026-12-22  core: feat(scripts): every helper accepts -h/--help
- 2026-12-22  shell: feat(niri): Layer rules page and window rules v3 controls
- 2026-12-22  shell: feat(i18n): translate layer rules and window rules v3
- 2026-12-22  core: feat(niri): layer rules backend and window rules v3
- 2026-12-22  shell: feat(niri): expose window rules v2 and the remaining input options
- 2026-12-22  shell: feat(i18n): translate window rules v2 and the new input options
- 2026-12-22  core: feat(niri): window rules v2 and the remaining input options
- 2026-12-22  shell: feat(niri): Window rules page, animations and input settings in Control Center
- 2026-12-22  shell: feat(i18n): Romanian, Dutch, French and Spanish for the new niri settings
- 2026-12-22  core: feat(niri): window rules backend, blur/animations tuning and the missing input options
- 2026-12-22  market: feat(market): approve plugin aequalyn-minimap at b97ee8f30015 (#16)

### Bug fixes (8)

- 2026-12-22  shell: fix(niri): own borderOn in the shell and keep the Hyprland section in step
- 2026-12-22  core: fix(niri): stale Hyprland values no longer override a compositor's own settings
- 2026-12-22  shell: fix(niri): match the saved column width to its Arranging-windows option
- 2026-12-22  core: fix(niri): honour the Arranging-windows column width in look.kdl
- 2026-12-22  shell: fix(glance): install the libcamera fork build the panel's camera needs
- 2026-12-22  shell: fix(glance): find the lockfile beside the panel, hold the install terminal open, and ask the passphrase in a panel
- 2026-12-22  installer: fix(installer): keep re-checking connectivity until the install starts
- 2026-12-22  shell: fix(bar): ask for the Wi-Fi password in a keyboard-focusable panel

### Small changes (14)

- 2026-12-23  core: docs(release): publish Aequalyn 0.1.7.0
- 2026-12-23  shell: docs(customisation): document the custom border color of panels, the bar, the docks and the showcase
- 2026-12-22  core: docs(skill): improve Aequalyn core development guidance
- 2026-12-22  core: docs(skill): make the core skill standalone with exact names and recipes
- 2026-12-22  shell: docs(skill): add troubleshooting runbook and bugfix recipe
- 2026-12-22  shell: docs(skill): installed-first paths, XDG map, and scope boundary
- 2026-12-22  shell: docs(skill): fix docfind paths, de-duplicate scripts, flesh out compositor refs
- 2026-12-22  core: docs(skill): replace the core monolith with a thin router
- 2026-12-22  shell: docs(skill): split into a router with on-demand references and docfind
- 2026-12-22  shell: docs(skill): scripts all accept -h/--help
- 2026-12-22  shell: docs(skill): synchronize the agent skill across all sessions
- 2026-12-22  pkgs: build(lists): add python-libcamera and libcamera-ipa for glance
- 2026-12-22  pkgs: build(lists): bake wtype and exfatprogs into installs
- 2026-12-22  iso: build(iso): ship the FAT/exFAT/NTFS tools in the live image

## 0.1.6.2  ·  2026-12-22

3 commits, 2026-12-22.

### Bug fixes (2)

- 2026-12-22  shell: fix(bar): show a boxed plugin's icon in its bar slot while its process starts so a plugin turned on in the Store never leaves an empty space
- 2026-12-22  shell: fix(bar): free a boxed plugin's bar slot while the plugin is off and bring it back when it is turned on

### Small changes (1)

- 2026-12-22  core: docs(release): publish Aequalyn 0.1.6.2

## 0.1.6.1  ·  2026-12-22

2 commits, 2026-12-22.

### Bug fixes (1)

- 2026-12-22  shell: fix(bar): put a boxed plugin's widget on the bar and in its widget list when the plugin is turned on

### Small changes (1)

- 2026-12-22  core: docs(release): publish Aequalyn 0.1.6.1

## 0.1.6.0  ·  2026-12-21

6 commits, 2026-12-21.

### Features (1)

- 2026-12-21  shell: feat(docks): show any dock, or every dock, the same on one more screen or all of them, within 4 docks an edge and 16 a screen and as many icons as each screen holds at the dock's size

### Small changes (5)

- 2026-12-21  core: docs(release): publish Aequalyn 0.1.6.0
- 2026-12-21  site: docs(i18n): translate the docks' 16 on each screen and showing a dock on more screens
- 2026-12-21  github: docs(profile): say the docks go up to 16 on each screen
- 2026-12-21  core: docs: say the docks go up to 16 on each screen and can show the same on several
- 2026-12-21  shell: docs(docks): describe 16 docks on each screen and showing a dock on more screens

## 0.1.5.0  ·  2026-12-21

2 commits, 2026-12-21.

### Features (1)

- 2026-12-21  shell: feat(battery): bring the battery day and charge limit to every session

### Small changes (1)

- 2026-12-21  core: docs(release): publish Aequalyn 0.1.5.0

## 0.1.4.0  ·  2026-12-21

3 commits, 2026-12-21.

### Features (2)

- 2026-12-21  shell: feat(battery): record the day's battery use and control the charge limit in its panel
- 2026-12-21  core: feat(battery): add aequalyn-battery-limit for the hardware charge limit

### Small changes (1)

- 2026-12-21  core: docs(release): publish Aequalyn 0.1.4.0

## 0.1.3.1  ·  2026-12-20

3 commits, 2026-12-20.

### Bug fixes (2)

- 2026-12-20  shell: fix(plugins): make KitCompositor a Scope so its focus() is not hidden by an Item's focus property
- 2026-12-20  shell: fix(plugins): check each compositor request against the desktop as the previous one left it

### Small changes (1)

- 2026-12-20  core: docs(release): publish Aequalyn 0.1.3.1

## 0.1.3.0  ·  2026-12-20

4 commits, 2026-12-20.

### Features (2)

- 2026-12-20  shell: feat(plugins): let compositor plugins close, arrange and open the app launcher on a workspace as a minimap needs
- 2026-12-20  core: feat(store): say that managing windows now also arranges and closes them

### Small changes (2)

- 2026-12-20  core: docs(release): publish Aequalyn 0.1.3.0
- 2026-12-20  market: docs(guidelines): list close, the launcher and niri's order among the compositor actions

## 0.1.2.0  ·  2026-12-20

8 commits, 2026-12-20.

### Features (2)

- 2026-12-20  shell: feat(plugins): let walled plugins see and manage windows and workspaces through the watchdog with a declared compositor need
- 2026-12-20  core: feat(store): accept and show the compositor and titles needs of walled plugins

### Bug fixes (3)

- 2026-12-20  installer: fix(webapps): seed web apps with the default browser
- 2026-12-20  core: fix(webapps): follow the default browser, not the install-time one
- 2026-12-20  core: fix(webapps): ship the real Reddit and ChatGPT icons

### Small changes (3)

- 2026-12-20  core: docs(release): publish Aequalyn 0.1.2.0
- 2026-12-20  market: docs(guidelines): describe the compositor need and KitCompositor for split and boxed plugins
- 2026-12-20  core: test(login): drop the ordering check against the lock-screen pack step the update no longer has

## 0.1.1.0  ·  2026-12-20

4 commits, 2026-12-20.

### Features (2)

- 2026-12-20  shell: feat(screens): offer the full scale range
- 2026-12-20  shell: feat(screens): offer 1.8x in place of 1.75x

### Bug fixes (1)

- 2026-12-20  shell: fix(desktopmenu): open the default browser, not chromium

### Small changes (1)

- 2026-12-20  core: docs(release): publish Aequalyn 0.1.1.0

## 0.1.0.1  ·  2026-12-18

6 commits, 2026-12-18.

### Bug fixes (3)

- 2026-12-18  core: fix(session): give the user's service manager the new desktop before it starts so login no longer brings up the last desktop's shell first
- 2026-12-18  core: fix(install): refresh every installed desktop on update instead of only the one whose terminal ran it
- 2026-12-18  site: fix(i18n): stop translating a translated heading a second time, which turned Windows into the name of the window pages

### Small changes (3)

- 2026-12-18  core: docs(release): publish Aequalyn 0.1.0.1
- 2026-12-18  site: docs(news): link the published 0.1.0.0 ISO from the release post
- 2026-12-18  site: docs(site): describe the 0.1.0.0 ISO as it is published, aequalyn-0.1.0.0-x86_64.iso in four parts, with commands that join any number of them

## 0.1.0.0  ·  2026-12-18

1 commit, 2026-12-18.

### Small changes (1)

- 2026-12-18  core: docs(release): bring the dock pinning fix into Aequalyn 0.1.0.0

## 0.0.164.1-1  ·  2026-12-18

1 commit, 2026-12-18.

### Small changes (1)

- 2026-12-18  site: docs(news): list the dock pinning fix among what 0.1.0.0 fixed

## 0.0.164.1  ·  2026-12-17

1 commit, 2026-12-17.

### Bug fixes (1)

- 2026-12-17  shell: fix(docks): pin an app from the + picker before the popup closes

## 0.0.164.0-1  ·  2026-12-17

1 commit, 2026-12-17.

### Small changes (1)

- 2026-12-17  core: docs(release): publish Aequalyn 0.1.0.0

## 0.0.164.0  ·  2026-12-17

1 commit, 2026-12-17.

### Features (1)

- 2026-12-17  site: feat(news): announce Aequalyn 0.1.0.0 and everything in it

## 0.0.163.0-1  ·  2026-12-17

12 commits, 2026-12-17.

### Small changes (12)

- 2026-12-17  site: docs(site): describe the ten login screens and starting fast, and say how to build an ISO while none is published
- 2026-12-17  lockscreens: docs: say in the skill that the pack is retired and link the Market
- 2026-12-17  pkgs: docs: list the profiles and prebuilt packages as they are now
- 2026-12-17  iso: docs: list what the ISO really ships and link the Market
- 2026-12-17  shell: docs: match the context menu, plugin list, root gate and theme button entries to what the code does now
- 2026-12-17  core: docs: match the architecture, skill and README to what the code does now, and credit where the shell began
- 2026-12-17  github: docs(profile): name the three compositors and drop the retired login screen pack
- 2026-12-17  lockscreens: docs: retire the pack, which stays only so that older installs can update
- 2026-12-17  iso: docs: name where the login screens come from now
- 2026-12-17  installer: docs: say how the install keeps starting fast
- 2026-12-17  shell: docs: bring the README, the FAQ and the customisation reference up to the VPN, time zone, updates and login screen pages
- 2026-12-17  core: docs: describe the ten login screens, VPNs and starting fast, and what an update does with files you changed

## 0.0.163.0  ·  2026-12-17

4 commits, 2026-12-17.

### Features (4)

- 2026-12-17  iso: feat(login): ship only Aequalyn's own login screens, taken from the core, for a live image some 900 MB lighter before compression
- 2026-12-17  installer: feat(login): install only Aequalyn's own login screens and drop the choice of themes by others
- 2026-12-17  shell: feat(control-center): always show the Login screen page, now that only Aequalyn's own login screens are offered
- 2026-12-17  core: feat(login): keep only Aequalyn's own login screens and take the pack of themes by others off existing systems

## 0.0.162.1  ·  2026-12-17

6 commits, 2026-12-17.

### Bug fixes (6)

- 2026-12-17  shell: fix(themes): show live wallpapers as pictures in the theme picker instead of blank tiles
- 2026-12-17  shell: fix(themes): load the theme picker on niri and labwc again, where two timers shared one name
- 2026-12-17  core: fix(update): recognise never-edited Hyprland files from a shipped list, as installed systems have no history to look in
- 2026-12-17  core: fix(tests): skip the two root-only migration tests instead of asking for a password, which could lock the account out of sudo
- 2026-12-17  core: fix(update): bring Hyprland files that were never edited up to date and leave changed ones alone
- 2026-12-17  installer: perf(boot): keep the boot image to the driver of the GPU in use and shorten the menu wait when there is one system

## 0.0.162.0  ·  2026-12-17

5 commits, 2026-12-17.

### Features (3)

- 2026-12-17  core: feat(boot): add aequalyn-boot to measure each start against its targets and keep unused graphics drivers out of the boot image
- 2026-12-17  pkgs: feat(packages): include NetworkManager's OpenVPN plugin so VPN files can be added right away
- 2026-12-17  shell: feat(vpn): add WireGuard and OpenVPN connections with a VPN page, quick switches and a lock on the bar

### Bug fixes (1)

- 2026-12-17  core: fix(install): make every shell helper executable so a new one works without being listed

### Small changes (1)

- 2026-12-17  shell: test(wifi): accept the installer's one rule for every shell helper

## 0.0.161.1  ·  2026-12-17

3 commits, 2026-12-17.

### Bug fixes (3)

- 2026-12-17  shell: perf(themes): preview a theme once you rest on it and draw only the visible slices so the picker stays fast with hundreds of themes
- 2026-12-17  shell: perf(control-center): free its pages when it closes so reopening it no longer freezes the shell
- 2026-12-17  shell: fix(store): keep card buttons and the installed label inside their cards at any scale and in any language

## 0.0.161.0  ·  2026-12-17

7 commits, 2026-12-17.

### Features (4)

- 2026-12-17  core: feat(clock): add aequalyn-clock to change the time zone and the time through the approval window
- 2026-12-17  shell: feat(clock): choose another time zone, an offset of your own or the time itself from the Clock page
- 2026-12-17  shell: feat(updates): run the update in a terminal inside the Control Center and choose how much memory installs may use
- 2026-12-17  shell: feat(wifi): run the speed test in its own centered panel over the blurred desktop

### Bug fixes (3)

- 2026-12-17  shell: fix(watchdog): wait for a shell that misses its heartbeat while the machine is short of memory instead of killing it
- 2026-12-17  shell: fix(store): give every install its own memory limit and session so a large build can no longer take the shell down
- 2026-12-17  core: fix(launch): draw JetBrains IDEs and other Java apps sharp and full size at any desktop scale

## 0.0.160.3  ·  2026-12-17

6 commits, 2026-12-17.

### Bug fixes (6)

- 2026-12-17  shell: fix(wifi): sign in to eduroam and other enterprise networks from every Wi-Fi panel, with setup files and the real reason when it fails
- 2026-12-17  shell: perf(panels): draw glows and shadows as soft strokes so opening a panel no longer blurs pixels for seconds on the shell's thread
- 2026-12-17  shell: fix(docks): keep every icon inside the dock at any shape and desktop scale
- 2026-12-17  shell: perf(apps): build the app list once instead of once per installed app, and list snaps in the docks and launchers
- 2026-12-17  shell: fix(input): add two-finger click toggle, defaulting to corner buttons
- 2026-12-17  core: fix(input): default to button-areas so the corner button right-clicks

## 0.0.160.2  ·  2026-12-16

2 commits, 2026-12-16.

### Bug fixes (2)

- 2026-12-16  shell: fix(input): add tap-to-click toggle to the Input settings page
- 2026-12-16  core: fix(input): write tap-to-click and natural scroll for every compositor

## 0.0.160.1  ·  2026-12-15

2 commits, 2026-12-15.

### Bug fixes (2)

- 2026-12-15  installer: fix(repair): show backup times in UTC in the restore listing
- 2026-12-15  core: fix(install): UTC-stamp backup names so ISO restores stay unambiguous

## 0.0.160.0  ·  2026-12-15

1 commit, 2026-12-15.

### Features (1)

- 2026-12-15  installer: feat(repair): reinstall compositors and restore settings from backup

## 0.0.159.3-1  ·  2026-12-15

4 commits, 2026-12-15.

### Small changes (4)

- 2026-12-15  site: docs(i18n): translate the removed-everything recovery FAQ into Romanian, Dutch, French and Spanish
- 2026-12-15  shell: docs: FAQ recovery entry for a removed-everything system
- 2026-12-15  site: docs(i18n): translate never-gaming-only wording into Romanian, Dutch, French and Spanish
- 2026-12-15  shell: docs: a gaming-only system is never reachable

## 0.0.159.3  ·  2026-12-15

2 commits, 2026-12-15.

### Bug fixes (2)

- 2026-12-15  core: fix(packages): gaming removal refuses when no daily compositor remains
- 2026-12-15  core: fix(session): never remove the running session; verify pull staging

## 0.0.159.2-1  ·  2026-12-15

3 commits, 2026-12-15.

### Small changes (3)

- 2026-12-15  site: docs(i18n): translate home-file removal; fix the installer paragraph key
- 2026-12-15  installer: docs: removal backs up and removes the session's home files
- 2026-12-15  shell: docs: compositor removal backs up and removes its home files too

## 0.0.159.2  ·  2026-12-15

2 commits, 2026-12-15.

### Bug fixes (2)

- 2026-12-15  core: fix(packages): removal backs up and removes home trees; ISO record from pacman's log
- 2026-12-15  core: fix(packages): derive the ISO compositor from pacman's log, not autologin

## 0.0.159.1-1  ·  2026-12-15

3 commits, 2026-12-15.

### Small changes (3)

- 2026-12-15  site: docs(i18n): translate the removal-transfer wording into Romanian, Dutch, French and Spanish
- 2026-12-15  installer: docs: removal transfers ISO protection to the boot compositor
- 2026-12-15  shell: docs: removal transfers ISO protection to the boot compositor

## 0.0.159.1  ·  2026-12-15

2 commits, 2026-12-15.

### Bug fixes (2)

- 2026-12-15  core: fix(packages): allow removing the ISO compositor once another boots
- 2026-12-15  installer: fix(install): sudo-visible dispatcher copy, ISO-compositor record, wizard arg guards

## 0.0.159.0  ·  2026-12-15

4 commits, 2026-12-15.

### Features (2)

- 2026-12-15  core: feat(packages): aequalyn remove compositor, with ISO/last-daily guards
- 2026-12-15  installer: feat(install): multi-select desktops, stage only what was selected

### Small changes (2)

- 2026-12-15  site: docs: home page reflects multi-select compositor installs
- 2026-12-15  site: docs(i18n): translate the multi-select compositor wording into Romanian, Dutch, French and Spanish

## 0.0.158.1  ·  2026-12-15

2 commits, 2026-12-15.

### Bug fixes (1)

- 2026-12-15  core: fix(install): copy only the selected sessions into the home

### Small changes (1)

- 2026-12-15  shell: docs: compositors are multi-select; the pull stages configs and shell

## 0.0.158.0-1  ·  2026-12-15

4 commits, 2026-12-15.

### Small changes (4)

- 2026-12-15  site: docs: standalone compositor installs on the home page and install docs
- 2026-12-15  site: docs(i18n): translate the standalone compositor changes into Romanian, Dutch, French and Spanish
- 2026-12-15  shell: docs: FAQ answers installing only one compositor and adding another later
- 2026-12-15  core: docs: one compositor installed standalone, the others pulled later

## 0.0.158.0  ·  2026-12-15

4 commits, 2026-12-15.

### Features (3)

- 2026-12-15  installer: feat(install): mandatory desktop selection, optional gaming session
- 2026-12-15  core: feat(packages): aequalyn install compositor pulls a runner later
- 2026-12-15  pkgs: feat(lists): add gaming-session list for the optional Aequalyn Gaming session

### Small changes (1)

- 2026-12-15  iso: build(iso): bake the gaming-session packages into the live image and offline repo

## 0.0.157.2  ·  2026-12-15

2 commits, 2026-12-15.

### Bug fixes (2)

- 2026-12-15  installer: fix(install): make the chosen browser the default on installed systems
- 2026-12-15  core: fix(keys): open the default browser with Super/Mod+B

## 0.0.157.1-1  ·  2026-12-15

4 commits, 2026-12-15.

### Small changes (4)

- 2026-12-15  site: docs(i18n): translate the FAQ page into Romanian, Dutch, French and Spanish
- 2026-12-15  site: docs: publish the frequently asked questions page
- 2026-12-15  shell: docs: add frequently asked questions
- 2026-12-15  shell: docs: add Customisation reference

## 0.0.157.1  ·  2026-12-15

1 commit, 2026-12-15.

### Bug fixes (1)

- 2026-12-15  iso: perf(iso): drop NetworkManager-wait-online from the live image

## 0.0.157.0  ·  2026-12-15

3 commits, 2026-12-15.

### Features (2)

- 2026-12-15  installer: feat(install): theme Discord and boot without waiting on the network
- 2026-12-15  core: feat(themes): theme the official Discord from the desktop palette

### Small changes (1)

- 2026-12-15  shell: docs(themes): Discord follows the palette too

## 0.0.156.2  ·  2026-12-15

1 commit, 2026-12-15.

### Bug fixes (1)

- 2026-12-15  core: perf(boot): migration 20261215-1 drops NetworkManager-wait-online

## 0.0.156.1  ·  2026-12-14

3 commits, 2026-12-14.

### Bug fixes (2)

- 2026-12-14  installer: fix(path): ~/.local/bin first in the installed profile.d
- 2026-12-14  core: fix(path): put ~/.local/bin before the packaged copy everywhere

### Small changes (1)

- 2026-12-14  iso: build(iso): force aequalyn-app-themes executable in the profile

## 0.0.156.0-1  ·  2026-12-14

1 commit, 2026-12-14.

### Small changes (1)

- 2026-12-14  pkgs: build(lists): add zed to the dev profile

## 0.0.156.0  ·  2026-12-14

2 commits, 2026-12-14.

### Features (2)

- 2026-12-14  shell: feat(themes): follow the palette in Vesktop, Zed and VS Code
- 2026-12-14  core: feat(themes): theme Vesktop, Zed and VS Code from the desktop palette

## 0.0.155.2  ·  2026-12-13

2 commits, 2026-12-13.

### Bug fixes (2)

- 2026-12-13  shell: fix(idleInhibitor): drop the on-screen caffeine badge
- 2026-12-13  shell: fix(fm): ask to replace, keep both or skip when a copy lands on a taken name

## 0.0.155.1  ·  2026-12-12

8 commits, 2026-12-12.

### Bug fixes (4)

- 2026-12-12  core: fix(packages): migration 20261212-2 installs ntfs-3g
- 2026-12-12  pkgs: fix(lists): sync the combined desktop list with the split lists
- 2026-12-12  installer: fix(install): write the Windows entry for the newest Limine
- 2026-12-12  core: fix(limine): migration 20261212-1 brings dual boot to the newest Limine

### Small changes (4)

- 2026-12-12  iso: build(iso): read the AUR pkgver from SRCINFO's tabbed lines
- 2026-12-12  pkgs: build(lists): bake ntfs-3g into installs
- 2026-12-12  iso: build(iso): bake the latest Limine, and prove it
- 2026-12-12  pkgs: build(aur-cache): refresh the Limine stack to the latest AUR builds

## 0.0.155.0  ·  2026-12-11

5 commits, 2026-12-11.

### Features (5)

- 2026-12-11  market: feat(market): approve plugin localllm at 9e9c094a7667 (#15)
- 2026-12-11  market: feat(market): approve plugin localllm at 95ed87612f12 (#14)
- 2026-12-11  market: feat(market): approve plugin localllm at c97e4d0d7330 (#13)
- 2026-12-11  market: feat(market): approve plugin localllm at 65ea1ec38080 (#12)
- 2026-12-11  market: feat(market): approve plugin localllm at 964a6b4de9c9 (#11)

## 0.0.154.2  ·  2026-12-11

2 commits, 2026-12-11.

### Bug fixes (1)

- 2026-12-11  shell: fix(bar): close quick panels on a click on the desktop while the desktop menu's layer takes it

### Small changes (1)

- 2026-12-11  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.154.2

## 0.0.154.1-1  ·  2026-12-11

3 commits, 2026-12-11.

### Small changes (3)

- 2026-12-11  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.154.1
- 2026-12-11  shell: revert(bar): drop the unseen quick panel warm-up, which left the panels without the grab that closes them on a click outside
- 2026-12-11  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.154.1

## 0.0.154.1  ·  2026-12-11

6 commits, 2026-12-11.

### Bug fixes (3)

- 2026-12-11  shell: fix(bar): set up each widget's quick panel unseen after startup so its first open is as quick as the next
- 2026-12-11  shell: fix(hyprland): name the desktop menu's layers so existing blur rules never blur the whole wallpaper
- 2026-12-11  core: fix(hyprland): keep the desktop menu's click catcher from blurring the wallpaper and blur the menu only behind its card

### Small changes (3)

- 2026-12-11  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.154.1
- 2026-12-11  core: revert(hyprland): drop the desktop menu layer rules now that the shell names its layers clear of the blur rules
- 2026-12-11  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.154.1

## 0.0.154.0-1  ·  2026-12-11

2 commits, 2026-12-11.

### Small changes (2)

- 2026-12-11  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.154.0-1
- 2026-12-11  shell: docs(readme): describe the desktop right-click menu on every compositor

## 0.0.154.0  ·  2026-12-11

8 commits, 2026-12-11.

### Features (5)

- 2026-12-11  shell: feat(settings): add a Context menu page to Hyprland and niri to turn the desktop menu on and edit its items
- 2026-12-11  shell: feat(desktop): bring the panel-look right-click menu to Hyprland and niri, off until it is turned on
- 2026-12-11  core: feat(labwc): open the shell's panel-look menu on desktop clicks unless labwc's own menu is chosen
- 2026-12-11  shell: feat(settings): choose between the panel-look menu and labwc's own on the Context menu page
- 2026-12-11  shell: feat(labwc): draw the desktop's right-click menu in the panel look, with a Context menu family in Atelier's panels

### Bug fixes (1)

- 2026-12-11  core: fix(labwc): bind desktop scrolling in labwc's Root context so the shell's workspace switch is the one that runs

### Small changes (2)

- 2026-12-11  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.154.0-1
- 2026-12-11  shell: docs(labwc): describe the panel-look desktop menu and its switch

## 0.0.153.0-1  ·  2026-12-11

3 commits, 2026-12-11.

### Small changes (3)

- 2026-12-11  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.153.0-1
- 2026-12-11  shell: docs(readme): describe where notifications pop up
- 2026-12-11  shell: style(i18n): translate the Notifications page

## 0.0.153.0  ·  2026-12-11

2 commits, 2026-12-11.

### Features (2)

- 2026-12-11  shell: feat(notifications): pop up at a chosen place, never over the bar or a dock
- 2026-12-11  shell: feat(settings): add a Notifications page to choose where they pop up

## 0.0.152.0-1  ·  2026-12-11

3 commits, 2026-12-11.

### Small changes (3)

- 2026-12-11  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.152.0-1
- 2026-12-11  shell: docs(readme): describe panel families, looks' panels and community parts
- 2026-12-11  market: docs(guidelines): describe looks' panels piece and community parts

## 0.0.152.0  ·  2026-12-11

16 commits, 2026-12-11.

### Features (10)

- 2026-12-11  core: feat(store): check looks' community parts and gather them for the shell
- 2026-12-11  shell: feat(style): draw community ends, surfaces and ornaments from looks' data
- 2026-12-11  shell: feat(panels): guard panels' readability and paint them only when they change
- 2026-12-11  installer: feat(install): paint the installer's boxes with the shell's panel painter
- 2026-12-11  core: feat(store): check and apply a look's panels piece
- 2026-12-11  shell: feat(match): let the panels join one look everywhere
- 2026-12-11  shell: feat(looks): wear a community look's panels piece
- 2026-12-11  shell: feat(panels): dress notifications, the OSD, the power menu and dialogs in the panel look
- 2026-12-11  shell: feat(style): paint tall thin panels along their height
- 2026-12-11  shell: feat(watchdog): hold walled plugins to a CPU, task and memory share by the kernel

### Small changes (6)

- 2026-12-11  core: test(store): cover looks' community parts
- 2026-12-11  shell: style(i18n): translate the panels joining one look
- 2026-12-11  core: test(store): cover a look's panels piece
- 2026-12-11  shell: style(i18n): translate the new panel families
- 2026-12-11  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.152.0-1
- 2026-12-11  shell: docs(watchdog): describe the CPU, task and memory share of walled plugins

## 0.0.151.1  ·  2026-12-11

3 commits, 2026-12-11.

### Bug fixes (2)

- 2026-12-11  core: fix(store): reach the running shell through aequalyn-qs-ipc so niri and labwc sessions rescan plugins too
- 2026-12-11  core: fix(store): restart a walled plugin after installing it so its process never runs on the deleted old folder

### Small changes (1)

- 2026-12-11  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.151.1

## 0.0.151.0-1  ·  2026-12-11

1 commit, 2026-12-11.

### Small changes (1)

- 2026-12-11  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.151.0

## 0.0.151.0  ·  2026-12-11

4 commits, 2026-12-11.

### Features (2)

- 2026-12-11  market: feat(catalog): approve dev-stats 1.3.0, its panel in the bar's look
- 2026-12-11  shell: feat(bar): give bar widgets and boxed plugins the bar widgets' panel look to wear

### Small changes (2)

- 2026-12-11  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.151.0-1
- 2026-12-11  shell: docs(plugins): show how a plugin's panel wears the bar widgets' panel look

## 0.0.150.1  ·  2026-12-11

12 commits, 2026-12-11.

### Bug fixes (8)

- 2026-12-11  shell: fix(watchdog): give a boxed widget's window a real anchor before the bar first says where it is
- 2026-12-11  core: fix(version): date changelog entries in UTC so they never depend on the machine's timezone
- 2026-12-11  shell: fix(watchdog): size the status name column to the longest plugin id so it never runs into the state
- 2026-12-11  shell: fix(bar): never drop a widget before the logo that opens the bar
- 2026-12-11  shell: fix(watchdog): keep a boxed widget's window the whole bar strip so a fast drag never reads the pointer in a moving frame
- 2026-12-11  shell: fix(watchdog): dress boxed plugins' panels in the distro's whole theme
- 2026-12-11  shell: fix(watchdog): open a boxed widget's panel on click only, never at a drag's end
- 2026-12-11  shell: fix(kit): keep a boxed plugin's panel within the screen

### Small changes (4)

- 2026-12-11  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.150.1
- 2026-12-11  shell: docs(watchdog): describe the strip-wide window and drop rules of boxed bar widgets
- 2026-12-11  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.150.1
- 2026-12-11  shell: docs(plugins): describe the theme and placement of boxed plugins' panels

## 0.0.150.0-1  ·  2026-12-10

2 commits, 2026-12-10.

### Small changes (2)

- 2026-12-10  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.150.0-1
- 2026-12-10  shell: style(i18n): translate the panel part opacities

## 0.0.150.0  ·  2026-12-10

3 commits, 2026-12-10.

### Features (2)

- 2026-12-10  shell: feat(clipboard): give the clipboard the panel look
- 2026-12-10  shell: feat(panels): set the surface, lines and ornament opacity of panels

### Small changes (1)

- 2026-12-10  shell: style(surfaces): scatter fewer terrazzo chips

## 0.0.149.1  ·  2026-12-10

7 commits, 2026-12-10.

### Bug fixes (4)

- 2026-12-10  shell: fix(style): size surface patterns like a bar's on panels
- 2026-12-10  shell: fix(style): size ornaments like a bar's on panels so all of them show
- 2026-12-10  shell: fix(panels): widen panels to clear ornaments that sit inside each end
- 2026-12-10  shell: fix(launcher): keep the install buttons' words inside them in every language

### Small changes (3)

- 2026-12-10  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.149.1
- 2026-12-10  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.149.1
- 2026-12-10  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.149.1

## 0.0.149.0  ·  2026-12-10

1 commit, 2026-12-10.

### Features (1)

- 2026-12-10  shell: feat(panels): give the launcher and programs menu the panel look

## 0.0.148.1  ·  2026-12-10

3 commits, 2026-12-10.

### Bug fixes (2)

- 2026-12-10  shell: fix(style): draw panel ends whole and narrowed, as their pictures show them
- 2026-12-10  shell: fix(panels): widen panels by their ends so the content always fits inside

### Small changes (1)

- 2026-12-10  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.148.1

## 0.0.148.0-1  ·  2026-12-10

3 commits, 2026-12-10.

### Small changes (3)

- 2026-12-10  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.148.0-1
- 2026-12-10  shell: style(i18n): translate the panel parts editor
- 2026-12-10  shell: docs(readme): describe the panel parts and the shared painter

## 0.0.148.0  ·  2026-12-10

3 commits, 2026-12-10.

### Features (3)

- 2026-12-10  shell: feat(panels): paint panels with the bar and dock painter
- 2026-12-10  shell: feat(settings): edit every part of the panel look on the Panels page
- 2026-12-10  shell: feat(style): keep ends bar-sized on shapes thicker than a bar

## 0.0.147.1  ·  2026-12-10

1 commit, 2026-12-10.

### Bug fixes (1)

- 2026-12-10  shell: fix(watchdog): give plugins with a boxed widget a 512 MB budget

## 0.0.147.0-1  ·  2026-12-10

2 commits, 2026-12-10.

### Small changes (2)

- 2026-12-10  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.147.0-1
- 2026-12-10  shell: docs(readme): describe the panel look and its families

## 0.0.147.0  ·  2026-12-10

7 commits, 2026-12-10.

### Features (6)

- 2026-12-10  installer: feat(install): dress the installer's panels in the panel look
- 2026-12-10  shell: feat(kit): dress panels opened by keys in the keybinds panel look
- 2026-12-10  shell: feat(panels): dress the Control Center, Store and welcome page in the panel look
- 2026-12-10  shell: feat(settings): add a Panels page to change the panel look
- 2026-12-10  shell: feat(settings): add panel looks, shared or per panel family
- 2026-12-10  shell: feat(quick): let the quick panel and widget panels wear the panel look

### Small changes (1)

- 2026-12-10  shell: style(i18n): translate the Panels page

## 0.0.146.1  ·  2026-12-10

12 commits, 2026-12-10.

### Bug fixes (9)

- 2026-12-10  shell: fix(bar): keep a boxed widget on the bar and visible through every move
- 2026-12-10  shell: fix(host): widen a pressed boxed widget to the bar strip so a drag holds
- 2026-12-10  shell: fix(kit): name plugin panels outside the shell's own blur rule
- 2026-12-10  shell: fix(bar): move a boxed widget with its slot at once and give it its ink
- 2026-12-10  shell: fix(bar): write boxed widget slots in place, without a delay
- 2026-12-10  shell: fix(host): carry a dragged boxed widget with the pointer and keep its window
- 2026-12-10  shell: fix(bar): send boxed widgets new colours whenever the theme's change
- 2026-12-10  shell: fix(host): keep clicks on boxed widgets and size their slots to them
- 2026-12-10  shell: fix(bar): hide a boxed widget while its slot moves or is scrolled out of view

### Small changes (3)

- 2026-12-10  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.146.1
- 2026-12-10  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.146.1
- 2026-12-10  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.146.1

## 0.0.146.0-1  ·  2026-12-10

2 commits, 2026-12-10.

### Small changes (2)

- 2026-12-10  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.146.0-1
- 2026-12-10  market: docs(guidelines): say full-access plugins are no longer taken and the theme is a choice

## 0.0.146.0  ·  2026-12-10

1 commit, 2026-12-10.

### Features (1)

- 2026-12-10  market: feat(check): take only boxed or split plugins into the Market

## 0.0.145.1  ·  2026-12-10

3 commits, 2026-12-10.

### Bug fixes (3)

- 2026-12-10  shell: fix(host): open a boxed widget's popup without a grab when a key asked
- 2026-12-10  shell: fix(settings): write and apply nothing inside a plugin's wall
- 2026-12-10  shell: fix(bar): drag boxed widgets by the widget itself, without a grip

## 0.0.145.0  ·  2026-12-10

1 commit, 2026-12-10.

### Features (1)

- 2026-12-10  shell: feat(host): pass a drag of a boxed widget to the bar

## 0.0.144.1  ·  2026-12-10

3 commits, 2026-12-10.

### Bug fixes (3)

- 2026-12-10  shell: fix(bar): add a grip to move boxed widgets like any other
- 2026-12-10  shell: fix(bar): hide boxed widgets until a new bar has laid out their slots
- 2026-12-10  shell: fix(watchdog): hide boxed widgets while the shell is down

## 0.0.144.0  ·  2026-12-10

8 commits, 2026-12-10.

### Features (5)

- 2026-12-10  market: feat(catalog): approve dev-stats 1.2.0, boxed behind its wall
- 2026-12-10  shell: feat(bar): give boxed widgets the same bar API as widgets in the shell
- 2026-12-10  shell: feat(watchdog): give a walled plugin its declared logins read-only
- 2026-12-10  shell: feat(store): show a walled plugin's declared logins before install
- 2026-12-10  core: feat(store): let a walled plugin ask to read a GitHub or GitLab login

### Bug fixes (2)

- 2026-12-10  shell: fix(watchdog): load Store plugins by file URL and hand a declared GitHub login its token
- 2026-12-10  shell: fix(host): make the bar's parts and the theme known to boxed plugins

### Small changes (1)

- 2026-12-10  shell: style(i18n): translate the login line in the Store

## 0.0.143.1  ·  2026-12-10

1 commit, 2026-12-10.

### Bug fixes (1)

- 2026-12-10  core: fix(wall): keep plugin popups panel-sized and their windows out of fullscreen

## 0.0.143.0-1  ·  2026-12-10

4 commits, 2026-12-10.

### Small changes (4)

- 2026-12-10  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.143.0-1
- 2026-12-10  market: docs(guidelines): describe boxed plugins as the recommended way
- 2026-12-10  core: docs(security): mark the Wayland gap closed for plugins
- 2026-12-10  shell: docs(plugins): describe boxed widgets, quick panels and keybinds

## 0.0.143.0  ·  2026-12-10

10 commits, 2026-12-10.

### Features (7)

- 2026-12-10  shell: feat(watchdog): let keybinds and widgets call a walled plugin's functions
- 2026-12-10  shell: feat(kit): add KitBoxPanel, a quick panel under a boxed plugin's slot
- 2026-12-10  core: feat(store): let a background plugin have a boxed bar widget
- 2026-12-10  shell: feat(bar): keep bar slots for boxed plugin widgets drawn from their walls
- 2026-12-10  shell: feat(watchdog): give walled plugins their gatekeeper as their only display
- 2026-12-10  core: feat(wall): let the gatekeeper end when its plugin has gone
- 2026-12-10  core: feat(wall): add a Wayland gatekeeper that holds plugins to safe surfaces

### Bug fixes (2)

- 2026-12-10  core: fix(wall): let a plugin's surface sit over a bar without reserving space
- 2026-12-10  core: fix(wall): offer plugins only an allow list of safe Wayland features

### Small changes (1)

- 2026-12-10  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.143.1

## 0.0.142.1  ·  2026-12-10

5 commits, 2026-12-10.

### Bug fixes (3)

- 2026-12-10  installer: fix(install): check the computer name, username and keymap in the wizard
- 2026-12-10  installer: fix(apply): check the install values before using them
- 2026-12-10  installer: fix(apply): read the hardware detection without eval

### Small changes (2)

- 2026-12-10  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.142.1
- 2026-12-10  installer: docs(security): mark the eval and field findings fixed

## 0.0.142.0-1  ·  2026-12-10

1 commit, 2026-12-10.

### Small changes (1)

- 2026-12-10  core: docs(security): describe the firewall

## 0.0.142.0  ·  2026-12-10

1 commit, 2026-12-10.

### Features (1)

- 2026-12-10  installer: feat(apply): turn the firewall on in new installs

## 0.0.141.1  ·  2026-12-10

2 commits, 2026-12-10.

### Bug fixes (1)

- 2026-12-10  shell: fix(settings): keep the firewall on when an app is toggled before any choice

### Small changes (1)

- 2026-12-10  pkgs: build(lists): add nftables for the firewall

## 0.0.141.0-1  ·  2026-12-10

1 commit, 2026-12-10.

### Small changes (1)

- 2026-12-10  shell: style(i18n): translate the Firewall page

## 0.0.141.0  ·  2026-12-10

3 commits, 2026-12-10.

### Features (2)

- 2026-12-10  shell: feat(settings): add a Firewall page to the Control Center
- 2026-12-10  core: feat(firewall): block incoming connections except replies and allowed local apps

### Small changes (1)

- 2026-12-10  shell: chore(cc): add the update channel to the settings search index

## 0.0.140.0-1  ·  2026-12-10

5 commits, 2026-12-10.

### Small changes (5)

- 2026-12-10  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.140.0-1
- 2026-12-10  market: docs(guidelines): describe split plugins and full access
- 2026-12-10  core: docs(security): describe split plugins and the full-access yes
- 2026-12-10  shell: docs(plugins): describe split plugins, KitChannel and full access
- 2026-12-10  shell: style(i18n): translate the full-access and split lines in the Store

## 0.0.140.0  ·  2026-12-10

5 commits, 2026-12-10.

### Features (4)

- 2026-12-10  shell: feat(store): ask for a clear yes before installing a full-access plugin
- 2026-12-10  core: feat(store): check a split plugin's display half and report its worker
- 2026-12-10  shell: feat(kit): add KitChannel for a split plugin's two halves
- 2026-12-10  shell: feat(watchdog): run a split plugin's worker behind the wall

### Bug fixes (1)

- 2026-12-10  shell: fix(kit): accept only plain ids and file names in KitStore and KitChannel

## 0.0.139.1-1  ·  2026-12-10

3 commits, 2026-12-10.

### Small changes (3)

- 2026-12-10  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.139.1
- 2026-12-10  core: docs(security): record the screen-capture permissions finding
- 2026-12-10  core: docs(security): give every finding its status

## 0.0.139.1  ·  2026-12-10

6 commits, 2026-12-10.

### Bug fixes (5)

- 2026-12-10  shell: fix(theme): refuse theme palettes that are not plain hex colours
- 2026-12-10  installer: fix(install): hand the password to apply.sh on stdin, not as an argument
- 2026-12-10  installer: fix(apply): pass install values to setup.sh quoted, never as script text
- 2026-12-10  core: fix(dpms): refuse monitor names that could inject Lua
- 2026-12-10  core: fix(themes): refuse theme ids that leave the themes folder

### Small changes (1)

- 2026-12-10  installer: docs(security): mark the password and setup.sh findings fixed

## 0.0.139.0-1  ·  2026-12-10

5 commits, 2026-12-10.

### Small changes (5)

- 2026-12-10  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.139.0-1
- 2026-12-10  market: docs(guidelines): describe needs and the wall for background plugins
- 2026-12-10  core: docs(security): describe the wall around Store plugins
- 2026-12-10  shell: docs(watchdog): describe the plugin wall and its needs
- 2026-12-10  shell: style(i18n): translate the plugin wall's lines in the Store

## 0.0.139.0  ·  2026-12-10

5 commits, 2026-12-10.

### Features (4)

- 2026-12-10  shell: feat(store): show what a walled plugin's wall lets through
- 2026-12-10  core: feat(store): check and report a walled plugin's declared needs
- 2026-12-10  shell: feat(watchdog): add a seccomp filter to the plugin wall
- 2026-12-10  shell: feat(watchdog): wall Store plugins in with bubblewrap

### Small changes (1)

- 2026-12-10  pkgs: build(lists): add bubblewrap and xdg-dbus-proxy for the plugin wall

## 0.0.138.1  ·  2026-12-10

3 commits, 2026-12-10.

### Bug fixes (1)

- 2026-12-10  market: fix(check): ask for a code review of every plugin

### Small changes (2)

- 2026-12-10  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.138.1
- 2026-12-10  market: docs(guidelines): say that every plugin is read and its powers shown

## 0.0.138.0-1  ·  2026-12-10

3 commits, 2026-12-10.

### Small changes (3)

- 2026-12-10  core: docs(security): note that community plugins run as you and what the Store shows
- 2026-12-10  shell: docs(store): describe the plugin permissions sheet
- 2026-12-10  shell: style(i18n): translate the Store's plugin permissions sheet

## 0.0.138.0  ·  2026-12-10

2 commits, 2026-12-10.

### Features (2)

- 2026-12-10  shell: feat(store): show what a plugin can do before installing it
- 2026-12-10  core: feat(store): list what a plugin can do, read from its code

## 0.0.137.3-1  ·  2026-12-09

3 commits, 2026-12-09.

### Small changes (3)

- 2026-12-09  core: docs(version): add the approval window fixes to CHANGELOG.md under 0.0.137.3
- 2026-12-09  shell: docs(watchdog): note that the approval window takes the keyboard from open panels
- 2026-12-09  shell: style(i18n): translate the approval window's title and its countdown

## 0.0.137.3  ·  2026-12-09

4 commits, 2026-12-09.

### Bug fixes (3)

- 2026-12-09  shell: fix(watchdog): let the approval window's password field take the keyboard even with the Control Center or another panel open
- 2026-12-09  core: fix(session): export the shell's config path so bar buttons open their panels on labwc
- 2026-12-09  shell: fix(watchdog): give the shell its config path so its qs ipc calls reach it on labwc

### Small changes (1)

- 2026-12-09  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.137.3

## 0.0.137.2-1  ·  2026-12-09

4 commits, 2026-12-09.

### Small changes (4)

- 2026-12-09  shell: docs(watchdog): note that the shell and its hosts know their config path
- 2026-12-09  market: docs(plugin): say that the shell's parts in a plugin keep its words as written
- 2026-12-09  shell: docs(i18n): describe how the shared parts tell a community plugin's texts from the shell's
- 2026-12-09  shell: docs(i18n): say that the shared parts leave a community plugin's words as its creator wrote them

## 0.0.137.2  ·  2026-12-09

1 commit, 2026-12-09.

### Bug fixes (1)

- 2026-12-09  shell: fix(i18n): leave community plugins' texts untranslated in the shared parts they build with

## 0.0.137.1-1  ·  2026-12-09

3 commits, 2026-12-09.

### Small changes (3)

- 2026-12-09  core: docs(version): bring CHANGELOG.md and VERSION up to 0.0.137.1
- 2026-12-09  market: docs(plugin): say that a plugin's languages are its creator's and how to show its own texts per language
- 2026-12-09  shell: docs(i18n): say that community items keep their creators' texts and how a plugin can add its own languages

## 0.0.137.1  ·  2026-12-09

4 commits, 2026-12-09.

### Bug fixes (2)

- 2026-12-09  shell: fix(i18n): show community items' names and descriptions as their creators wrote them instead of translating them
- 2026-12-09  shell: fix(console): show key and controller button names as printed instead of translating them

### Small changes (2)

- 2026-12-09  core: style(game): send the did-not-start message so the console shows it in its own language
- 2026-12-09  shell: style(i18n): translate the gaming console's remaining hints, confirmations and messages

## 0.0.137.0-1  ·  2026-12-09

1 commit, 2026-12-09.

### Small changes (1)

- 2026-12-09  core: docs(version): give today's commits their 0.0.x versions and describe the history running until 0.1.0.0

## 0.0.137.0  ·  2026-12-09

1 commit, 2026-12-09.

### Features (1)

- 2026-12-09  core: feat(version): read every commit before the first publish as a 0.0.x version, so the history keeps going until 0.1.0.0

## 0.0.136.1  ·  2026-12-09

3 commits, 2026-12-09.

### Bug fixes (1)

- 2026-12-09  shell: fix(updates): check stable against the newest released version, never main for one repository

### Small changes (2)

- 2026-12-09  core: docs(readme): describe stable as releases only and the way back from edge
- 2026-12-09  core: docs(version): describe releases, the two channels and going back from edge to stable

## 0.0.136.0  ·  2026-12-09

4 commits, 2026-12-09.

### Features (3)

- 2026-12-09  core: feat(version): mark a published version released so the stable channel gets it
- 2026-12-09  core: feat(update): give stable only released versions and put back your pre-edge settings when you return from edge
- 2026-12-09  core: feat(version): tag the head of every repository with the published version in one command

### Small changes (1)

- 2026-12-09  core: docs(version): describe switching channels both ways and tagging every repository at once

## 0.0.135.1  ·  2026-12-09

6 commits, 2026-12-09.

### Bug fixes (3)

- 2026-12-09  core: fix(update): keep stable on the published version in every repository and say when edge goes back to it
- 2026-12-09  shell: fix(i18n): show Clipscape, Showcase and Altscape in the desktop's language instead of English
- 2026-12-09  shell: fix(fm): show Aequalyn FM's menus, dialogs, messages and status bar in the desktop's language

### Small changes (3)

- 2026-12-09  shell: docs(i18n): note that the plugins' own text types need Tr.maybe like plain Text
- 2026-12-09  shell: style(i18n): translate the bar, panels, Store, console and keybind texts that name an app, device or count
- 2026-12-09  shell: style(i18n): translate the Control Center's messages that name a network, snapshot, theme or count

## 0.0.135.0-1  ·  2026-12-09

4 commits, 2026-12-09.

### Small changes (4)

- 2026-12-09  shell: style(i18n): translate the wallpaper modes, search words, bar widget names, panels and root actions that still showed in English
- 2026-12-09  site: docs(news): announce the desktop, installer and website in Romanian, Dutch, French and Spanish
- 2026-12-09  site: docs(news): title the 0.0.22 and 0.0.23 posts with their A.B.C.D-N versions, 0.0.112.2 and 0.0.119.1
- 2026-12-09  site: docs(news): describe the A.B.C.D-N versions in the 0.0.1.0 post and its translations

## 0.0.135.0  ·  2026-12-09

2 commits, 2026-12-09.

### Features (2)

- 2026-12-09  site: feat(i18n): translate the privacy and terms pages into Romanian, Dutch, French and Spanish, with the English text prevailing
- 2026-12-09  site: feat(i18n): translate the news posts into Romanian, Dutch, French and Spanish

## 0.0.134.0-1  ·  2026-12-09

1 commit, 2026-12-09.

### Small changes (1)

- 2026-12-09  site: style(i18n): put the news byline in its own element so it can be translated

## 0.0.134.0  ·  2026-12-09

14 commits, 2026-12-09.

### Features (10)

- 2026-12-09  site: feat(i18n): translate the last docs pages and their headings in the On this page list into Romanian, Dutch, French and Spanish
- 2026-12-09  site: feat(i18n): translate the docs pages on themes, wallpapers, the repositories, security, the session lock and the sessions
- 2026-12-09  site: feat(i18n): translate the docs pages for publishing apps, cursors, looks and plugins into Romanian, Dutch, French and Spanish
- 2026-12-09  site: feat(i18n): translate the docs pages from the installer to the plugins into Romanian, Dutch, French and Spanish
- 2026-12-09  site: feat(i18n): translate the first docs pages, from architecture to the installer, into Romanian, Dutch, French and Spanish
- 2026-12-09  site: feat(i18n): pick the site's language from a dropdown list on phones
- 2026-12-09  shell: feat(about): show the installed version with its channel
- 2026-12-09  shell: feat(updates): choose the stable or edge channel on the Updates page and check against what that channel gets
- 2026-12-09  core: feat(update): get the newest published version on the stable channel or main on the edge channel, kept in your settings
- 2026-12-09  core: feat(version): version every publish as A.B.C.D-N from its commit types, with the history read as the versions it would have shipped as

### Small changes (4)

- 2026-12-09  site: style(i18n): translate the docs pages' breadcrumb section name
- 2026-12-09  site: style(i18n): translate the docs pages' source line, previous and next links and the last section titles
- 2026-12-09  core: docs(version): explain the stable and edge channels and list the unreleased changes
- 2026-12-09  core: docs(version): write the changelog from the first commit as A.B.C.D-N versions and describe them

## 0.0.133.1  ·  2026-12-09

8 commits, 2026-12-08 to 2026-12-09.

### Bug fixes (5)

- 2026-12-09  shell: fix(layouts): keep the workspace row inside the page so the layouts grid and its settings are no longer cut off
- 2026-12-08  installer: fix(i18n): show the missing-manual message in the chosen language
- 2026-12-08  installer: fix(ui): let the installer's step bar fit its window and grow each step to its description
- 2026-12-08  installer: fix(i18n): size the installer's row labels for the longest of the five languages so none is cut
- 2026-12-08  shell: fix(ui): give the Control Center and Store lists one width for every language and center their names without icons

### Small changes (3)

- 2026-12-09  shell: style(settings): widen text fields to fit their placeholder in every language
- 2026-12-08  installer: docs(install): describe how every language fits the wizard
- 2026-12-08  shell: docs(i18n): describe the one-width centered side lists

## 0.0.133.0  ·  2026-12-08

1 commit, 2026-12-08.

### Features (1)

- 2026-12-08  shell: feat(i18n): add Tr.every to read a text in all five languages

## 0.0.132.1  ·  2026-12-08

4 commits, 2026-12-08.

### Bug fixes (3)

- 2026-12-08  shell: fix(i18n): translate the lock screen style description on the Sleep page
- 2026-12-08  shell: fix(ui): widen the Control Center and Store side lists to fit their longest name in every category
- 2026-12-08  shell: fix(ui): keep button and header labels inside their boxes in every language

### Small changes (1)

- 2026-12-08  shell: docs(i18n): describe how buttons and side lists fit every language

## 0.0.132.0  ·  2026-12-08

40 commits, 2026-12-08.

### Features (30)

- 2026-12-08  shell: feat(i18n): translate the counts and page ranges over lists
- 2026-12-08  shell: feat(i18n): translate the Control Center greeting and the Home tile counts
- 2026-12-08  shell: feat(i18n): translate the power menu's title and key hints
- 2026-12-08  shell: feat(i18n): translate texts that start with an icon by looking up their words
- 2026-12-08  shell: feat(i18n): translate the Store's lists, sentences and app blurbs and fit its side list
- 2026-12-08  shell: feat(i18n): translate the bar quick panels, their counts and their section labels
- 2026-12-08  shell: feat(i18n): write dates, day and month names in the desktop's language
- 2026-12-08  shell: feat(i18n): translate the plugin descriptions, the remaining tabs and the look badges
- 2026-12-08  shell: feat(i18n): translate the short lowercase labels the panels show
- 2026-12-08  shell: feat(i18n): translate the plugin names, bar and dock looks and backdrop styles
- 2026-12-08  shell: feat(i18n): translate key hints, screensaver scenes, the root approval window and the small plugins
- 2026-12-08  shell: feat(i18n): translate the manual
- 2026-12-08  shell: feat(i18n): translate the Atelier theme and wallpaper picker
- 2026-12-08  shell: feat(i18n): translate the install menu and the gaming console
- 2026-12-08  shell: feat(i18n): translate the Altscape window switcher
- 2026-12-08  shell: feat(i18n): translate Clipscape and the clipboard history
- 2026-12-08  shell: feat(i18n): translate the Aequalyn FM file manager
- 2026-12-08  shell: feat(i18n): translate the Plume cursor designer
- 2026-12-08  shell: feat(i18n): translate the Showcase plugin
- 2026-12-08  shell: feat(i18n): translate the Media plugin
- 2026-12-08  shell: feat(i18n): translate the Store
- 2026-12-08  site: feat(i18n): build the site in English, Romanian, Dutch, French and Spanish with a language switcher in the bar
- 2026-12-08  shell: feat(i18n): translate the bar, its quick panels and the central tools
- 2026-12-08  shell: feat(i18n): translate the welcome guide, power menu, notifications, launchers and docks
- 2026-12-08  shell: feat(i18n): show the plugins' texts in the desktop language where a translation exists
- 2026-12-08  shell: feat(i18n): translate every Control Center page into Romanian, Dutch, French and Spanish
- 2026-12-08  shell: feat(i18n): show the Control Center, its search and its shared controls in the desktop language
- 2026-12-08  shell: feat(i18n): add a desktop language setting and a Language page that pick English, Romanian, Dutch, French or Spanish
- 2026-12-08  installer: feat(i18n): speak English, Romanian, Dutch, French and Spanish in the installer and install the language picked as the system locale
- 2026-12-08  shell: feat(welcome): open the welcome guide over the shared backdrop like every central panel

### Bug fixes (6)

- 2026-12-08  shell: fix(i18n): keep Arch and Snap as names by giving the Showcase shape and grid option their own labels
- 2026-12-08  shell: fix(ui): shrink or wrap text so every language fits instead of being cut off
- 2026-12-08  site: fix(i18n): give the site's scripts their language from a file the Content-Security-Policy allows
- 2026-12-08  shell: fix(i18n): close the translation around the whole Wi-Fi and Keybinds status texts that span several lines
- 2026-12-08  shell: fix(watchdog): link the desktop's translations into every plugin sandbox
- 2026-12-08  shell: fix(wifi): keep what is typed in a network's settings and a picked fixed address while the page refreshes

### Small changes (4)

- 2026-12-08  shell: docs(i18n): describe dates, icon lookups, label clashes and how text fits every language
- 2026-12-08  shell: docs(i18n): say every plugin is translated now
- 2026-12-08  shell: docs(i18n): describe the desktop's languages and how to add a translated text
- 2026-12-08  installer: docs(install): describe the wizard's languages and the locale they install

## 0.0.131.2  ·  2026-12-08

7 commits, 2026-12-08.

### Bug fixes (4)

- 2026-12-08  shell: fix(monitors): turn XWayland zero-scaling on or off when Monitor Manager changes a scale on Hyprland
- 2026-12-08  core: fix(launch): start Chromium and Electron apps on Wayland above scale 1 so they stay sharp
- 2026-12-08  shell: fix(settings): save the niri border, gaps and corners changed in Control Center
- 2026-12-08  core: fix(niri): keep niri's config free of warnings and write user binds niri can load

### Small changes (3)

- 2026-12-08  core: docs(scale): say how apps stay sharp above 1 and that Monitor Manager keeps zero-scaling in step
- 2026-12-08  installer: docs(install): tell the debug agent the live user's sudo asks for its password
- 2026-12-08  iso: docs(iso): say the live user's sudo asks for its password, as sudoers.d/live has it

## 0.0.131.1  ·  2026-12-08

3 commits, 2026-12-08.

### Bug fixes (3)

- 2026-12-08  shell: labwc: keep the battery quick menu steady while it reads
- 2026-12-08  shell: labwc: fix Window decorations page and its controls
- 2026-12-08  core: labwc: make the Print keybinds run

## 0.0.131.0  ·  2026-12-07

2 commits, 2026-12-07.

### Features (2)

- 2026-12-07  shell: feat(settings): manage system snapshots from Backup
- 2026-12-07  core: feat(snapshots): add aequalyn-snapshot-manager for Backup

## 0.0.130.1  ·  2026-12-07

4 commits, 2026-12-07.

### Bug fixes (4)

- 2026-12-07  core: fix(sddm): show the session names in the expanded session list
- 2026-12-07  shell: fix(atelier): lay the saved looks out as five rows of four places
- 2026-12-07  shell: fix(atelier): keep the looks hint out of the slot grid so saved-look places share the row evenly
- 2026-12-07  installer: fix(install): use the efi protocol for the Windows Boot Manager entry

## 0.0.130.0  ·  2026-12-07

5 commits, 2026-12-07.

### Features (5)

- 2026-12-07  installer: feat(sessions): hide the bare compositor sessions from the greeter
- 2026-12-07  core: feat(sddm): arrows and an upward session list on every Aequalyn login screen
- 2026-12-07  core: feat(sddm): offer only Aequalyn's own sessions in the greeter
- 2026-12-07  shell: feat(niri): keep fixed numbered workspaces on the bar
- 2026-12-07  shell: feat(settings): move plugin management from Control Center to Store → Get → Plugins

## 0.0.129.0-1  ·  2026-12-07

1 commit, 2026-12-07.

### Small changes (1)

- 2026-12-07  core: docs(changelog): add the welcome guide on niri and labwc and its key to 0.0.26

## 0.0.129.0  ·  2026-12-07

2 commits, 2026-12-07.

### Features (2)

- 2026-12-07  core: feat(keys): bind Super + Alt + H to the welcome guide on niri and labwc
- 2026-12-07  shell: feat(welcome): port the welcome guide to niri and labwc, with each compositor's own keys

## 0.0.128.1  ·  2026-12-07

1 commit, 2026-12-07.

### Bug fixes (1)

- 2026-12-07  core: fix(migrations): add Super + Alt + H for the welcome guide to existing installs' keybinds.lua

## 0.0.128.0-1  ·  2026-12-07

1 commit, 2026-12-07.

### Small changes (1)

- 2026-12-07  core: docs(changelog): add 0.0.24, 0.0.25 and 0.0.26 and set the version to 0.0.26

## 0.0.128.0  ·  2026-12-07

8 commits, 2026-12-07.

### Features (6)

- 2026-12-07  shell: feat(store): run several installs at once in tabs of a live panel that can be made small or large again
- 2026-12-07  shell: feat(notifications): show notification history as a central panel over the blurred desktop with its views as tabs
- 2026-12-07  shell: feat(watchdog): stream a Store package run's output as it prints with exec-root --stream
- 2026-12-07  shell: feat(kit): draw the central panels' chips and the Applications menu's categories as one shared tab row
- 2026-12-07  core: feat(store): add an outdated command and make update-all update only what has a newer commit
- 2026-12-07  core: feat(store): run the gate's pacman in a pseudo-terminal so its full terminal output reaches the Store

### Bug fixes (2)

- 2026-12-07  shell: fix(store): center the text and placeholder of the Store's text fields and give them a focused look
- 2026-12-07  shell: fix(store): offer Update all on the Updates page only for what has a newer commit, with a check again button

## 0.0.127.0  ·  2026-12-06

2 commits, 2026-12-06.

### Features (2)

- 2026-12-06  core: feat(plymouth): make the boot splash Horizon, the aequalyn name over waves the boot lights up, with the disk password in the login screens' field
- 2026-12-06  core: feat(migrations): bring the Horizon boot splash to existing installs, keeping each machine's boot timing

## 0.0.126.1  ·  2026-12-06

1 commit, 2026-12-06.

### Bug fixes (1)

- 2026-12-06  core: fix(lock): read the design list whole before checking the chosen design so every hyprlock design locks as itself instead of as Classic

## 0.0.126.0-1  ·  2026-12-06

1 commit, 2026-12-06.

### Small changes (1)

- 2026-12-06  shell: docs(store): say every browser's web apps share its sessions and cookies, and that Firefox-based ones open as browser windows

## 0.0.126.0  ·  2026-12-06

3 commits, 2026-12-06.

### Features (3)

- 2026-12-06  core: feat(webapp): open Firefox-based web apps in the browser's own profile so every browser shares its sessions and cookies with its web apps
- 2026-12-06  shell: feat(store): pick the browser each web app opens in from Store web apps, beside the default browser
- 2026-12-06  core: feat(webapp): open Chromium web apps in the browser's own profile so they share its sign-ins, and let each web app pick its own browser

## 0.0.125.1  ·  2026-12-06

4 commits, 2026-12-06.

### Bug fixes (4)

- 2026-12-06  core: fix(launch): keep Chromium-based browsers on Wayland below scale 1 with WaylandUiScale so their web apps keep their own window ids
- 2026-12-06  core: fix(webapp): run each Chromium web app in its own profile seeded with the browser's sign-ins so it keeps its own dock icon under X11 too
- 2026-12-06  core: fix(webapp): stop passing --class to Chromium so the browser's own windows no longer group under the web app in the dock
- 2026-12-06  shell: fix(look): drop the note that Aequalyn Dawn follows light themes only, now that it follows every theme

## 0.0.125.0  ·  2026-12-06

3 commits, 2026-12-06.

### Features (3)

- 2026-12-06  core: feat(sddm): give Aequalyn Dawn a night palette like the other login screens and let it follow every theme
- 2026-12-06  shell: feat(look): follow the theme's colours on the Aequalyn login screens, with a switch on the Login screen page
- 2026-12-06  core: feat(sddm): give the Aequalyn login screens the desktop theme's colours, kept across updates, and mend the preview's broken lines

## 0.0.124.1  ·  2026-12-06

1 commit, 2026-12-06.

### Bug fixes (1)

- 2026-12-06  core: fix(migrations): install the new Aequalyn login screens in the same update that brings them

## 0.0.124.0-1  ·  2026-12-06

1 commit, 2026-12-06.

### Small changes (1)

- 2026-12-06  lockscreens: refactor(lockscreens): leave the Aequalyn login screens to Aequalyn itself so a stale copy never replaces them

## 0.0.124.0  ·  2026-12-06

6 commits, 2026-12-06.

### Features (5)

- 2026-12-06  iso: feat(iso): show the new Aequalyn Main login screen in the live session
- 2026-12-06  core: feat(sddm): rebuild the login screen as Aequalyn Main and add nine animated Aequalyn login screens, each with its own layout
- 2026-12-06  core: feat(brand): add the ae, ae horizon and aequalyn logos in white on transparent, with square versions for avatars
- 2026-12-06  site: feat(team): list testing among Trefty's areas
- 2026-12-06  site: feat(team): list the website among qempexe's areas

### Bug fixes (1)

- 2026-12-06  core: fix(brand): keep only the ae and aequalyn logos, without the lines under the mark

## 0.0.123.1  ·  2026-12-06

3 commits, 2026-12-06.

### Bug fixes (2)

- 2026-12-06  site: fix(news): open every tag as its own news/tag page and show the posts a search brings back
- 2026-12-06  site: fix(site): give the text pages the same side margins as the Market and docs on every screen

### Small changes (1)

- 2026-12-06  site: refactor(site): take the news tags and search out of the footer

## 0.0.123.0  ·  2026-12-06

3 commits, 2026-12-06.

### Features (2)

- 2026-12-06  site: feat(news): tag every post and search and filter the news by word or tag, from the news page and the footer
- 2026-12-06  site: feat(team): add Trefty as a member for virtual machines and the core desktop

### Small changes (1)

- 2026-12-06  site: docs(news): write out every post in full and add nine posts on the latest releases

## 0.0.122.1  ·  2026-12-06

1 commit, 2026-12-06.

### Bug fixes (1)

- 2026-12-06  site: fix(site): keep the footer's bottom line inside the page width like the rest of the footer

## 0.0.122.0-1  ·  2026-12-06

1 commit, 2026-12-06.

### Small changes (1)

- 2026-12-06  site: docs(ci): say the Market's rebuild signal needs its SITE_DISPATCH_TOKEN secret

## 0.0.122.0  ·  2026-12-06

1 commit, 2026-12-06.

### Features (1)

- 2026-12-06  market: feat(ci): tell the website to rebuild when the catalog changes

## 0.0.121.3  ·  2026-12-06

1 commit, 2026-12-06.

### Bug fixes (1)

- 2026-12-06  market: fix(market): restore the Local LLM preview lost when it was re-pinned by hand

## 0.0.121.2-1  ·  2026-12-06

3 commits, 2026-12-06.

### Small changes (3)

- 2026-12-06  site: docs(site): name the themes and wallpapers picker and list every repository to report problems to
- 2026-12-06  shell: docs(shell): describe the per-session variant trees in the layout and skill
- 2026-12-06  core: docs: match the keybinds, package lists, shell paths and helper names to the code

## 0.0.121.2  ·  2026-12-06

1 commit, 2026-12-06.

### Bug fixes (1)

- 2026-12-06  pkgs: fix(lists): bundle wlr-randr with labwc and keep the combined desktop list equal to the split lists

## 0.0.121.1-2  ·  2026-12-06

1 commit, 2026-12-06.

### Small changes (1)

- 2026-12-06  pkgs: docs(pkgs): describe the shared and per-session desktop lists

## 0.0.121.1-1  ·  2026-12-05

3 commits, 2026-12-05.

### Small changes (3)

- 2026-12-05  iso: docs(iso): list the VM guest tools among the live session defaults
- 2026-12-05  installer: docs(install): note the full-disk install and BIOS boot partition on legacy BIOS
- 2026-12-05  core: docs(vm): describe the guest tools on the live ISO and the BIOS boot partition

## 0.0.121.1  ·  2026-12-05

6 commits, 2026-12-05.

### Bug fixes (4)

- 2026-12-05  installer: fix(install): name the BIOS Boot Partition in one parted argument so its name is kept whole
- 2026-12-05  installer: fix(install): create the BIOS Boot Partition Limine needs on legacy BIOS
- 2026-12-05  installer: fix(install): draw the wizard in software inside VirtualBox and VMware
- 2026-12-05  iso: fix(iso): drop releng's virtualbox-guest-utils-nox for the full guest tools

### Small changes (2)

- 2026-12-05  site: docs(site): present virtual machines as a way to test and the disk install for daily use
- 2026-12-05  core: docs(vm): recommend the disk install for daily use and state how well each VM runs Aequalyn

## 0.0.121.0  ·  2026-12-05

3 commits, 2026-12-05.

### Features (3)

- 2026-12-05  iso: feat(iso): support the desktop inside VirtualBox and VMware guests
- 2026-12-05  installer: feat(install): give VMware guests software GL as well
- 2026-12-05  core: feat(session): render in software inside VirtualBox and VMware

## 0.0.120.1  ·  2026-12-05

4 commits, 2026-12-05.

### Bug fixes (2)

- 2026-12-05  iso: fix(iso): state the ISO's current size of about 8 GiB
- 2026-12-05  core: fix(update): clone /usr/share/aequalyn back when it is missing and re-apply the desktop

### Small changes (2)

- 2026-12-05  site: docs(site): give the ISO's size as about 8 GiB in five parts and recommend a minimal Arch
- 2026-12-05  core: docs(install): recommend a minimal Arch and note the automatic VM guest tools

## 0.0.120.0-1  ·  2026-12-05

1 commit, 2026-12-05.

### Small changes (1)

- 2026-12-05  site: docs(site): add a Virtual machines page and link it from the home page

## 0.0.120.0  ·  2026-12-05

7 commits, 2026-12-05.

### Features (5)

- 2026-12-05  iso: feat(iso): keep VM guest utilities in the offline repository
- 2026-12-05  installer: feat(install): set up VM guest tools inside VirtualBox and VMware
- 2026-12-05  core: feat(migrations): set up VirtualBox and VMware guests on existing installs
- 2026-12-05  market: feat(market): re-pin localllm to 234f530 (exec-root needsRoot + backend switching)
- 2026-12-05  market: feat(market): re-pin localllm to 334a0e5 (works from the Store; preview.png; no undefined install note)

### Bug fixes (1)

- 2026-12-05  shell: fix(watchdog): let an in-process Store plugin's needsRoot ride the gate

### Small changes (1)

- 2026-12-05  core: docs(vm): describe running Aequalyn in GNOME Boxes, VirtualBox and VMware Workstation

## 0.0.119.2  ·  2026-12-05

1 commit, 2026-12-05.

### Bug fixes (1)

- 2026-12-05  iso: fix(iso): retry mkarchiso once when pacman removed a damaged package download

## 0.0.119.1  ·  2026-12-04

17 commits, 2026-12-04.

### Bug fixes (12)

- 2026-12-04  installer: perf(install): install NVIDIA's prebuilt open driver, build the initramfs once through Limine and take no snapshots while installing
- 2026-12-04  installer: perf(install): pre-read the login screens' themes too, each part only while it fits in half the free memory
- 2026-12-04  site: fix(site): stop the closed phone menu's invisible Market links from catching taps meant for the page
- 2026-12-04  site: fix(site): open the link or button a picture belongs to instead of enlarging the picture
- 2026-12-04  site: fix(market): turn the carousel with a finger swipe without taking the tap that ends it
- 2026-12-04  site: fix(site): close the phone menu on a tap outside it or on one of its links
- 2026-12-04  site: fix(site): hide the closed theme picker from taps, the keyboard and screen readers
- 2026-12-04  site: fix(site): give small links a finger-sized tap area on touch screens
- 2026-12-04  installer: perf(install): build the initramfs once, check package names in one listing, cache fonts in the new system and log each step's elapsed time
- 2026-12-04  installer: perf(install): read the bundled packages into memory at idle priority while the wizard is filled in
- 2026-12-04  core: fix(webapp): open web apps from the dock again by keeping Chromium's options off aequalyn-webapp and giving them to its browser
- 2026-12-04  site: fix(build): take a built-in theme's borderColors from beside its palette too

### Small changes (5)

- 2026-12-04  core: docs(changelog): add the faster NVIDIA, boot image and snapshot-free install to 0.0.23
- 2026-12-04  core: docs(changelog): add the website's phone fixes to 0.0.23
- 2026-12-04  core: docs(changelog): add the faster install to 0.0.23
- 2026-12-04  core: docs(changelog): add web apps opening from the dock again to 0.0.23
- 2026-12-04  core: docs(changelog): add the border gradient beside a theme's palette to 0.0.23

## 0.0.119.0  ·  2026-12-04

1 commit, 2026-12-04.

### Features (1)

- 2026-12-04  core: feat(themes): accept a theme's borderColors beside its palette as well as inside it, the palette's winning

## 0.0.118.1  ·  2026-12-04

2 commits, 2026-12-04.

### Bug fixes (1)

- 2026-12-04  core: fix(update): keep going when no gaming controller reader is running instead of stopping at the shell restart

### Small changes (1)

- 2026-12-04  core: docs(changelog): add the update's controller check fix to 0.0.23

## 0.0.118.0-1  ·  2026-12-04

1 commit, 2026-12-04.

### Small changes (1)

- 2026-12-04  core: docs(changelog): add the sessions documentation and the site's Sessions pages to 0.0.23

## 0.0.118.0  ·  2026-12-04

1 commit, 2026-12-04.

### Features (1)

- 2026-12-04  site: feat(site): add a Sessions section to the home page, fade its hero's compositor through niri, labwc and Gaming every five seconds and update its numbers

## 0.0.117.1-1  ·  2026-12-04

6 commits, 2026-12-04.

### Small changes (6)

- 2026-12-04  site: docs(site): add pages for the sessions, Hyprland, niri, labwc and Aequalyn Gaming and name all three compositors
- 2026-12-04  installer: docs(readme): say which sessions an install gets and what the compositor option chooses
- 2026-12-04  shell: docs(shell): describe the three compositor variants and labwc as it ships, and drop the duplicate labwc.md
- 2026-12-04  shell: docs(dev): name labwc in the build, run and check scripts' usage
- 2026-12-04  core: docs(sessions): describe the Hyprland, niri, labwc and gaming sessions and what they share and do differently
- 2026-12-04  core: docs(changelog): add the signed HTTPS deploy and the site going live on aequalyn.com to 0.0.23

## 0.0.117.1  ·  2026-12-04

1 commit, 2026-12-04.

### Bug fixes (1)

- 2026-12-04  site: fix(deploy): ignore spaces and newlines around the deploy key on both ends

## 0.0.117.0  ·  2026-12-04

1 commit, 2026-12-04.

### Features (1)

- 2026-12-04  site: feat(deploy): send the site over HTTPS in signed batches to its own receiver when DEPLOY_KEY is set

## 0.0.116.1-1  ·  2026-12-04

4 commits, 2026-12-04.

### Small changes (4)

- 2026-12-04  site: docs(readme): describe the EasyHost setup and the signed HTTPS deploy
- 2026-12-04  site: ci(deploy): upload over FTP with TLS through lftp, trying explicit then implicit TLS and refusing plain FTP unless allowed
- 2026-12-04  core: docs(changelog): add the site's security hardening and its move to aequalyn.com to 0.0.23
- 2026-12-04  site: refactor(site): move the inline scripts into files so every page runs under a script policy without inline code

## 0.0.116.1  ·  2026-12-04

1 commit, 2026-12-04.

### Bug fixes (1)

- 2026-12-04  site: fix(docs): rebuild raw HTML in Markdown from an allow-list, keep only safe link schemes and escape quotes in alt text

## 0.0.116.0  ·  2026-12-04

1 commit, 2026-12-04.

### Features (1)

- 2026-12-04  site: feat(site): send a Content-Security-Policy, HSTS and cross-origin headers, refuse hidden and source files and redirect www to the bare domain

## 0.0.115.1  ·  2026-12-04

1 commit, 2026-12-04.

### Bug fixes (1)

- 2026-12-04  site: fix(api): hide PHP errors, count IPv6 clients by their /64 and cap the contact form per day under a lock

## 0.0.115.0-1  ·  2026-12-04

1 commit, 2026-12-04.

### Small changes (1)

- 2026-12-04  site: ci(deploy): pin the FTP upload action to the commit of v4.3.5

## 0.0.115.0  ·  2026-12-04

1 commit, 2026-12-04.

### Features (1)

- 2026-12-04  site: feat(site): serve the site at aequalyn.com

## 0.0.114.1-1  ·  2026-12-04

3 commits, 2026-12-04.

### Small changes (3)

- 2026-12-04  site: docs(readme): explain how to put the site on EasyHost or any cPanel host and what keeps it secure
- 2026-12-04  core: docs(changelog): add the media tooltip fix and the Market's site fixes to 0.0.23
- 2026-12-04  site: docs(readme): describe how the Market's counters count views, copies and hearts

## 0.0.114.1  ·  2026-12-04

4 commits, 2026-12-04.

### Bug fixes (4)

- 2026-12-04  site: fix(market): apply the night and day filter only to themes, check the filters in the address and show No preview for items without one
- 2026-12-04  site: fix(site): keep the Market's view switcher in the toolbar's last track so its last button is never clipped
- 2026-12-04  site: fix(build): link community items only to https addresses and keep only hex commits and numeric issues
- 2026-12-04  site: fix(api): count views and hearts and limit writes per address as well as per cookie, and read the counters under a lock

## 0.0.114.0  ·  2026-12-04

1 commit, 2026-12-04.

### Features (1)

- 2026-12-04  shell: feat(aequalynfm): mirror whole app on Move sidebar to left

## 0.0.113.1  ·  2026-12-04

1 commit, 2026-12-04.

### Bug fixes (1)

- 2026-12-04  shell: fix(media): skip the bar's tooltip calls in the media controls when the bar has none

## 0.0.113.0-1  ·  2026-12-04

1 commit, 2026-12-04.

### Small changes (1)

- 2026-12-04  core: docs(changelog): add the bar's notification bell to 0.0.23

## 0.0.113.0  ·  2026-12-04

1 commit, 2026-12-04.

### Features (1)

- 2026-12-04  shell: feat(notifications): add a bar bell that counts new notifications and opens its own quick panel in every session

## 0.0.112.3  ·  2026-12-04

2 commits, 2026-12-04.

### Bug fixes (1)

- 2026-12-04  core: fix(floating): size only the windows the floating sweep floats so menus, popups and dialogs keep their own size

### Small changes (1)

- 2026-12-04  core: docs(changelog): start 0.0.23 with menus and popups keeping their own size on floating workspaces

## 0.0.112.2  ·  2026-12-03

7 commits, 2026-12-03.

### Bug fixes (6)

- 2026-12-03  core: fix(pad): give the on-screen keyboard's text to an app's text field through the input method so spaces are typed
- 2026-12-03  shell: fix(console): show the slot a game or launcher already runs in instead of starting it again
- 2026-12-03  shell: fix(osk): name B Close and Select Erase in the on-screen keyboard's hints
- 2026-12-03  core: fix(gaming): open a launcher as a window on its slot, end any copy of it left outside the slots, and on closing end all it started and free the slot
- 2026-12-03  core: fix(pad): bring the on-screen keyboard up only when A clicks an app's text field, close it with B and erase with Select
- 2026-12-03  core: fix(update): restart the gaming session's controller reader so an update made from inside the session reaches it at once

### Small changes (1)

- 2026-12-03  core: docs(changelog): add the on-screen keyboard's spaces in apps to 0.0.22

## 0.0.112.1-1  ·  2026-12-03

3 commits, 2026-12-03.

### Small changes (3)

- 2026-12-03  core: docs(readme): describe the launchers' windows and the on-screen keyboard's A, B and Select
- 2026-12-03  core: docs(changelog): add the launchers' windows and closing, the keyboard's A, B and Select and the controller's restart to 0.0.22
- 2026-12-03  core: docs(changelog): add the pad's app switching fix to 0.0.22

## 0.0.112.1  ·  2026-12-03

1 commit, 2026-12-03.

### Bug fixes (1)

- 2026-12-03  core: fix(pad): switch apps with the session's own aequalyn-game rather than a system copy that can be an update behind

## 0.0.112.0-1  ·  2026-12-03

1 commit, 2026-12-03.

### Small changes (1)

- 2026-12-03  core: docs(changelog): add the five slots, the apps on the other screen and the controller's pointer over apps to 0.0.22

## 0.0.112.0  ·  2026-12-03

14 commits, 2026-12-03.

### Features (7)

- 2026-12-03  shell: feat(console): list five game slots and the apps open in the Playing tab and add a setting to put the apps on the other screen
- 2026-12-03  core: feat(pad): drive an app with the controller as a pointer so a click on a text field brings the on-screen keyboard
- 2026-12-03  core: feat(gaming): run five games or launchers and five apps at once, and open the apps on the other screen when there are two
- 2026-12-03  core: feat(pad): bring the on-screen keyboard up by itself when an app's text field takes the keyboard and let the controller type and send on it over apps
- 2026-12-03  core: feat(gaming): add aequalyn-game cycle to focus the next or previous app on the console's workspace
- 2026-12-03  core: feat(pad): run the terminal's command with A, name the on-screen keyboard's Enter key Send and switch apps with LB and RB
- 2026-12-03  shell: feat(console): tell the controller when an app has the screen so LB and RB can switch between the apps

### Bug fixes (2)

- 2026-12-03  shell: fix(osk): show the on-screen keyboard at the foot of the screen that has the keyboard, the app's
- 2026-12-03  shell: fix(console): leave the controller to Steam's Big Picture while it is open and ask again before logging out, restarting or shutting down

### Small changes (5)

- 2026-12-03  shell: test(console): check the hints by the controller's own button names, as the view now writes them
- 2026-12-03  core: docs(readme): describe the five slots, the apps on the other screen and the controller's pointer over apps
- 2026-12-03  core: docs(changelog): add the pad's on-screen keyboard for apps' text fields to 0.0.22
- 2026-12-03  core: docs(changelog): add the Big Picture and shut down safety fix to 0.0.22
- 2026-12-03  core: docs(changelog): add the terminal's Enter and app switching to 0.0.22

## 0.0.111.1  ·  2026-12-03

8 commits, 2026-12-03.

### Bug fixes (6)

- 2026-12-03  shell: fix(osk): name Start's key Send in the on-screen keyboard's hints
- 2026-12-03  core: fix(pad): type each button as a whole key so a controller dropping out mid-press can never leave Enter held
- 2026-12-03  shell: perf(store): keep the installed list and the catalog when an open brings the same answer, so nothing showing them is rebuilt
- 2026-12-03  shell: fix(console): take the keyboard back when a window that comes up under the console takes it
- 2026-12-03  core: fix(pad): let go of every key it pressed, type only while the console has the keyboard and bring the on-screen keyboard over its terminal
- 2026-12-03  core: fix(gaming): make Minecraft full screen whichever launcher starts it

### Small changes (2)

- 2026-12-03  core: docs(changelog): add the pad's whole-key typing to 0.0.22
- 2026-12-03  core: docs(changelog): add the gaming console fixes to 0.0.22

## 0.0.111.0  ·  2026-12-03

1 commit, 2026-12-03.

### Features (1)

- 2026-12-03  core: feat(gaming): float the console's terminal so the console can put it inside its Settings tab

## 0.0.110.1  ·  2026-12-03

2 commits, 2026-12-03.

### Bug fixes (2)

- 2026-12-03  shell: fix(console): scroll the game slots inside their page and always give Enter to the list of the tab shown
- 2026-12-03  shell: fix(console): open the terminal inside the Settings tab and share the keyboard with windows on other screens

## 0.0.110.0-1  ·  2026-12-03

1 commit, 2026-12-03.

### Small changes (1)

- 2026-12-03  core: docs(changelog): add the niri and labwc window switcher work to 0.0.22

## 0.0.110.0  ·  2026-12-03

2 commits, 2026-12-03.

### Features (2)

- 2026-12-03  core: feat(niri): leave Alt + Tab to the window switcher's own altscape.kdl, and to niri's switcher when it is off
- 2026-12-03  core: feat(labwc): bind Alt or Super + Tab to the window switcher from its Shortcut setting, and labwc's own switcher when it is off

## 0.0.109.1  ·  2026-12-03

4 commits, 2026-12-03.

### Bug fixes (4)

- 2026-12-03  core: fix(labwc): keep Keyboard shortcuts edits and run the theme helper from ~/.local/bin whenever rc.xml is rewritten
- 2026-12-03  shell: fix(niri): keep the window list, focus and urgency current from niri's window events instead of only the first snapshot
- 2026-12-03  shell: fix(labwc): give every window an id of its own that survives others closing, and list new windows at once
- 2026-12-03  shell: fix(labwc): run aequalyn-labwc-theme from ~/.local/bin where it is installed, so window and menu colours follow the theme

## 0.0.109.0  ·  2026-12-03

1 commit, 2026-12-03.

### Features (1)

- 2026-12-03  shell: feat(altscape): give niri and labwc Hyprland's full Alt + Tab window switcher, with its twelve layouts, Shift to go back, switch on release and Window switcher page

## 0.0.108.1  ·  2026-12-03

3 commits, 2026-12-03.

### Bug fixes (1)

- 2026-12-03  installer: fix(packages): always install wlr-randr so labwc's Super + O can set the screens

### Small changes (2)

- 2026-12-03  shell: docs(labwc): record that labwc has the full window switcher and what it cannot show there
- 2026-12-03  core: docs(changelog): add the niri and labwc cursor and Super + O work to 0.0.22

## 0.0.108.0  ·  2026-12-03

7 commits, 2026-12-03.

### Features (5)

- 2026-12-03  shell: feat(plume): bring the full cursor, its trails, halos, shake to find and looks to niri and labwc, the same as on Hyprland
- 2026-12-03  shell: feat(monitors): give niri and labwc the same Super + O monitor manager and Screens page as Hyprland
- 2026-12-03  core: feat(pointer): add aequalyn-pointer, which reports the pointer's position on labwc through cursor capture and on niri through libinput anchored by screencopy
- 2026-12-03  core: feat(cursor): write the cursor theme, size and hiding to niri's and labwc's own config and reload it live
- 2026-12-03  core: feat(monitors): list, apply live and keep the screens on niri and labwc for the full Super + O manager, restoring labwc's at login

### Small changes (2)

- 2026-12-03  shell: chore(variants): load the new cursor and monitor plugins on niri and labwc and index their pages
- 2026-12-03  shell: docs(variants): record that niri and labwc now have the cursor effects and live screen changes

## 0.0.107.1  ·  2026-12-03

5 commits, 2026-12-03.

### Bug fixes (3)

- 2026-12-03  core: fix(scale): run Chromium apps through XWayland below scale 1 so they fill their window, and size the title bars to match
- 2026-12-03  shell: fix(launch): start apps from the launcher, the programs menu and the docks through aequalyn-launch, so a screen below scale 1 no longer shrinks them
- 2026-12-03  core: fix(scale): start apps the size they were made for and keep X11 apps sharp on a screen scaled below 1

### Small changes (2)

- 2026-12-03  core: docs(changelog): add the Chromium and title bar fixes to 0.0.22
- 2026-12-03  core: docs(changelog): add the scale fixes to 0.0.22

## 0.0.107.0-1  ·  2026-12-03

2 commits, 2026-12-03.

### Small changes (2)

- 2026-12-03  core: docs(changelog): bring 0.0.22 up to date with the day's work
- 2026-12-03  site: refactor(site): lead with the aequalyn word mark and the install paths, list the Market as rows and lanes, and flip themes with T and D

## 0.0.107.0  ·  2026-12-03

5 commits, 2026-12-03.

### Features (4)

- 2026-12-03  shell: feat(welcome): add a getting-started guide laid out like the installer, shown at the first login and on Super + Alt + H
- 2026-12-03  core: feat(keybinds): open the welcome guide with Super + Alt + H
- 2026-12-03  core: feat(version): number each day of work 0.0.x until the 0.1.0 release, with a changelog of every day
- 2026-12-03  shell: feat(about): show the version installed instead of a fixed 0.1

### Bug fixes (1)

- 2026-12-03  installer: fix(apply): write 0.0 as the release when the source has no VERSION, as 0.1.0 is not released yet

## 0.0.106.1  ·  2026-12-03

3 commits, 2026-12-03.

### Bug fixes (3)

- 2026-12-03  shell: fix(atelier): load only the slices in sight on niri and labwc too
- 2026-12-03  shell: fix(atelier): load only the slices in sight, so a folder of hundreds of wallpapers no longer freezes the picker
- 2026-12-03  core: fix(wallpaper): make still previews as sharp as a live one's frame, one at a time in the background instead of an ImageMagick per picture

## 0.0.106.0  ·  2026-12-03

3 commits, 2026-12-03.

### Features (3)

- 2026-12-03  shell: feat(console): add an Applications tab of up to 30 apps, the battery, the screen settings and each controller's own button hints, with every card the size of a game's
- 2026-12-03  core: feat(pad): write which controller was pressed last, a PlayStation, an Xbox or another, for the console's button hints
- 2026-12-03  core: feat(gaming): list Steam and emulators with the launchers and ROMs with the games, hide a launcher's window behind its game, pick the session's screen or mirror it, and open apps with their own icons

## 0.0.105.2  ·  2026-12-02

8 commits, 2026-12-02.

### Bug fixes (8)

- 2026-12-02  shell: fix(docks): make every dock again when the screens change, so the docks come back after a suspend
- 2026-12-02  shell: fix(lock): show the still frame of a live wallpaper behind the lock screen instead of no wallpaper
- 2026-12-02  shell: fix(settings): take only a known lock design as the lock style, so an undefined one is no longer saved
- 2026-12-02  shell: fix(monitors): run the labwc monitor helper from ~/.local/bin, where it is installed
- 2026-12-02  core: fix(idle): restart swayidle on niri and labwc only when its config changes, keep disabled power toggles off and log each idle step
- 2026-12-02  core: fix(lock): lock with Classic when the saved lock style names no design, such as an undefined one
- 2026-12-02  core: fix(logout): stop the live wallpaper before the compositor so mpvpaper no longer crashes at logout
- 2026-12-02  core: fix(session): skip processes whose environment cannot be read without writing permission errors to the log

## 0.0.105.1-1  ·  2026-12-02

2 commits, 2026-12-02.

### Small changes (2)

- 2026-12-02  core: chore(lock): remove the sleep lock service that was never installed, as the idle daemons already lock before suspend
- 2026-12-02  core: test(gaming): keep the run without a session off the host's display and its real gamescope

## 0.0.105.1  ·  2026-12-02

4 commits, 2026-12-02.

### Bug fixes (4)

- 2026-12-02  shell: fix(watchdog): keep the shell's videos off the NVIDIA card on hybrid graphics, so the console's live wallpaper no longer breaks suspend
- 2026-12-02  core: fix(wallpaper): keep live wallpapers off the NVIDIA card on hybrid graphics, so a CUDA client no longer breaks suspend
- 2026-12-02  core: fix(universal): ask niri or labwc, whichever runs, for the focused app, so Super+C copies in a terminal on niri instead of interrupting it
- 2026-12-02  core: fix(install): remove a shell's staging copy when it fails to build

## 0.0.105.0  ·  2026-12-02

7 commits, 2026-12-02.

### Features (5)

- 2026-12-02  shell: feat(console): list the launchers on a tab of their own, apart from the games
- 2026-12-02  shell: feat(console): open a terminal from the settings, and stay away while a launcher hands itself over to its game
- 2026-12-02  core: feat(gaming): keep a Minecraft launcher's slot from its loader through the game it starts, until the launcher is closed
- 2026-12-02  core: feat(gaming): list more Minecraft launchers in the console, known by their name whatever their desktop file is called, and the instances of the ones that keep them
- 2026-12-02  core: feat(gaming): free a game's slot when it is closed before it shows and end what its launcher brings up after, and list Sober, the Minecraft launchers and their instances, and the other game launchers in the console

### Bug fixes (2)

- 2026-12-02  core: fix(gaming): run games in gamescope at the screen's own pixels, whatever its scale, instead of 1280x720 stretched
- 2026-12-02  shell: fix(console): name the launchers and Minecraft instances it lists and say that X gives up a game that has not shown

## 0.0.104.1  ·  2026-12-02

1 commit, 2026-12-02.

### Bug fixes (1)

- 2026-12-02  core: fix(gaming): keep hypridle off in the gaming session when the shell reloads its settings, so the console no longer suspends overnight

## 0.0.104.0  ·  2026-12-02

1 commit, 2026-12-02.

### Features (1)

- 2026-12-02  core: feat(gaming): list Lutris and Heroic games in the console, start them through their launchers and follow them by their directory

## 0.0.103.1  ·  2026-12-01

18 commits, 2026-12-01.

### Bug fixes (18)

- 2026-12-01  core: fix(wallpaper): leave live wallpapers to the console in the gaming session
- 2026-12-01  shell: fix(console): play a live wallpaper behind the console
- 2026-12-01  shell: fix(console): come back when a game's window is gone
- 2026-12-01  shell: fix(console): come back when a game started from Steam closes and open over a running game with Guide
- 2026-12-01  core: fix(gaming): follow Steam games by what Steam runs, close all their processes and keep tearing off and Steam's windows out of full screen
- 2026-12-01  core: fix(session): log how the compositor ended so a drop back to the login screen can be explained
- 2026-12-01  core: fix(migrations): turn the Store and the screensaver back on where their failed loads turned them off
- 2026-12-01  shell: fix(console): bring the console back when a game ends
- 2026-12-01  shell: fix(console): take the screen when a game starts while it is up
- 2026-12-01  shell: fix(console): name the buttons after the controller in use
- 2026-12-01  shell: fix(console): show the still frame of a live wallpaper
- 2026-12-01  shell: fix(console): show the current wallpaper behind the console
- 2026-12-01  shell: fix(console): keep the console under the settings it opens
- 2026-12-01  shell: fix(plugins): register the sibling types of plugins loaded by path
- 2026-12-01  shell: fix(console): say in the shell's log when the gaming session and its console come up
- 2026-12-01  core: fix(gaming): keep the gaming session from locking and suspending mid-game and its games free of titlebars
- 2026-12-01  shell: fix(console): show the desktop with a notice when the gaming console cannot load instead of an empty screen
- 2026-12-01  core: fix(gaming): add the gaming session's packages through aequalyn-add-packages so every update gets them, retried at the next start when offline

## 0.0.103.0  ·  2026-12-01

18 commits, 2026-12-01.

### Features (15)

- 2026-12-01  pkgs: feat(packages): add wtype so the gaming session's on-screen keyboard types on any layout
- 2026-12-01  shell: feat(console): show an on-screen keyboard for the controller and switch the hints between controller and keyboard as either is used
- 2026-12-01  core: feat(gaming): add a controller on-screen keyboard and tell the shell whether the controller or a keyboard and mouse is in use
- 2026-12-01  pkgs: feat(packages): add gamescope and python-evdev for the gaming session
- 2026-12-01  installer: feat(installer): offer the Aequalyn Gaming session and let its controller type keys in the console
- 2026-12-01  shell: feat(console): show the gaming session's games, running slots and settings in a full-screen console driven by the controller
- 2026-12-01  core: feat(gaming): add the Aequalyn Gaming session, a controller console where every game runs in gamescope, two at once on their own workspaces
- 2026-12-01  core: Add migration 20261201-3: install aequalyn-restore-defaults on existing installs
- 2026-12-01  core: Add aequalyn-restore-defaults: restore ISO default theme/bar/fonts/style
- 2026-12-01  shell: feat(screensaver): show one of 30 looping ae and aequalyn scenes after the computer is left alone
- 2026-12-01  core: feat(screensaver): turn the screensaver on for new and existing installs
- 2026-12-01  shell: feat(store): show every install and removal live in a panel that can answer its questions
- 2026-12-01  shell: feat(snap): free the windows from their layout with a first choice in Super + G's list
- 2026-12-01  shell: feat(look): offer the ae, aequalyn and Arch Linux logos and the logo below in the Fastfetch gallery
- 2026-12-01  core: feat(fastfetch): sort the logos into ae, aequalyn and Arch Linux, drop the pictures and add the logo below the details

### Bug fixes (3)

- 2026-12-01  shell: fix(build): start the shared theme from the theme the user had picked instead of resetting it to basalt on the first update
- 2026-12-01  shell: fix(build): correct relative path for shared wallpaper-theme.json symlink
- 2026-12-01  core: fix(install): don't clobber shared-state symlinks; handle dangling symlinks

## 0.0.102.1  ·  2026-12-01

4 commits, 2026-12-01.

### Bug fixes (4)

- 2026-12-01  shell: fix(build): recreate shared state files not owned by the user
- 2026-12-01  installer: fix(installer): repair shared theme links and gparted launcher
- 2026-12-01  shell: fix(build): use relative links for shared theme/wallpaper state
- 2026-12-01  core: fix(install): make theme state shared and gparted launcher portable

## 0.0.102.0  ·  2026-12-01

2 commits, 2026-12-01.

### Features (2)

- 2026-12-01  core: feat(migration): install yay-bin on existing installs
- 2026-12-01  installer: feat(install): ship and install yay-bin during setup for Store AUR route

## 0.0.101.1  ·  2026-12-01

4 commits, 2026-12-01.

### Bug fixes (3)

- 2026-12-01  core: fix(update): only restart the invoking user session
- 2026-12-01  iso: fix(iso): ship /opt/aequalyn as a git clone
- 2026-12-01  pkgs: fix(pkgbuild): ship /usr/share/aequalyn as a git clone

### Small changes (1)

- 2026-12-01  core: docs(security): note yay-bin is shipped and installed by default

## 0.0.101.0  ·  2026-12-01

3 commits, 2026-12-01.

### Features (3)

- 2026-12-01  iso: feat(iso): include gparted and xorg-xhost on the live ISO
- 2026-12-01  pkgs: feat(packages): add gparted and xorg-xhost
- 2026-12-01  core: feat(gparted): add root GUI launcher for GParted

## 0.0.100.1  ·  2026-12-01

4 commits, 2026-12-01.

### Bug fixes (4)

- 2026-12-01  shell: fix(watchdog): keep the shell with its actual desktop session
- 2026-12-01  core: fix(session): stop the real compositor on logout
- 2026-12-01  shell: fix(build): key shared-state links on final dest, not staging dir
- 2026-12-01  core: fix(install): preserve user files across staged shell swap without cp same-file

## 0.0.100.0  ·  2026-12-01

3 commits, 2026-12-01.

### Features (3)

- 2026-12-01  iso: feat(labwc): wire labwc variant into ISO
- 2026-12-01  installer: feat(labwc): wire labwc variant into installer
- 2026-12-01  pkgs: feat(labwc): compositor-labwc package set (labwc, libinput, swayidle, wlsunset, wtype)

## 0.0.99.0  ·  2026-12-01

1 commit, 2026-12-01.

### Features (1)

- 2026-12-01  shell: feat(labwc): choose monitor for screen recording

## 0.0.98.2  ·  2026-12-01

1 commit, 2026-12-01.

### Bug fixes (1)

- 2026-12-01  core: fix(record): capture monitors directly on labwc

## 0.0.98.1  ·  2026-11-30

1 commit, 2026-11-30.

### Bug fixes (1)

- 2026-11-30  shell: fix: keep theme and wallpaper state in sync across sessions

## 0.0.98.0  ·  2026-11-30

8 commits, 2026-11-30.

### Features (4)

- 2026-11-30  shell: feat(labwc): edit keybinds from the control center
- 2026-11-30  core: labwc: install the gesture helper and drive workspaces through ext-workspace-v1
- 2026-11-30  core: wire labwc into installer and updates
- 2026-11-30  shell: feat(labwc): bring the Fastfetch page and the eduroam sign-in to the labwc variant

### Bug fixes (4)

- 2026-11-30  shell: fix(labwc): show rc.xml keybinds in the control center
- 2026-11-30  shell: fix(labwc): read and switch workspaces through ext-workspace-v1
- 2026-11-30  core: labwc: kill foreign quickshell shells so extra bars don't accumulate
- 2026-11-30  shell: fix(look): show Fastfetch's logos crisper in the gallery

## 0.0.97.1  ·  2026-11-30

3 commits, 2026-11-30.

### Bug fixes (2)

- 2026-11-30  core: fix(fastfetch): draw the logos cleanly from the mark's own shape, as dots, pixels or solid blocks
- 2026-11-30  shell: labwc: ContextMenu editor + labwcCfg persistence fix (setIn now persists)

### Small changes (1)

- 2026-11-30  shell: labwc: context menu editor inserts new items at top; reactive ctxItems

## 0.0.97.0  ·  2026-11-30

3 commits, 2026-11-30.

### Features (3)

- 2026-11-30  shell: labwc: Context menu editor page (reorder/add/remove/edit + regenerate menu.xml)
- 2026-11-30  core: aequalyn-labwc-apply generates menu.xml from labwc.contextMenu (configurable context menu)
- 2026-11-30  core: labwc: delegate themerc/themerc-override to aequalyn-labwc-theme; add menu+window fonts to rc.xml

## 0.0.96.1  ·  2026-11-30

1 commit, 2026-11-30.

### Bug fixes (1)

- 2026-11-30  shell: labwc: bar LayoutsButton shows Floating instead of Scrolling

## 0.0.96.0-1  ·  2026-11-30

1 commit, 2026-11-30.

### Small changes (1)

- 2026-11-30  shell: labwc.md: document touchpad gesture runtime requirements

## 0.0.96.0  ·  2026-11-30

4 commits, 2026-11-30.

### Features (4)

- 2026-11-30  core: migration 20261130-2: install labwc + libinput, add users to input group
- 2026-11-30  core: labwc variant helpers + compositor/session updates
- 2026-11-30  shell: Port labwc variant (standalone); add runtime reqs + window-decor editor + gestures + universal clipboard
- 2026-11-30  market: feat(market): approve plugin localllm at a443506efcef (#10)

## 0.0.95.1  ·  2026-11-30

3 commits, 2026-11-30.

### Bug fixes (3)

- 2026-11-30  shell: fix(look): open Fastfetch through its launcher so a right-hand logo stays beside the details
- 2026-11-30  core: fix(fastfetch): keep the logo one column from the details on the left and on the right
- 2026-11-30  core: fix(fastfetch): keep the logo centred beside the details and draw pictures at their own proportions

## 0.0.95.0  ·  2026-11-30

6 commits, 2026-11-30.

### Features (4)

- 2026-11-30  shell: feat(look): choose Fastfetch's layout, theme colour and gradient in the control center
- 2026-11-30  core: feat(fastfetch): place the logo left, right or above and colour it in the theme's colours or a gradient
- 2026-11-30  shell: feat(look): choose Fastfetch's logo and its colour from a gallery in the control center
- 2026-11-30  core: feat(fastfetch): choose from 37 Aequalyn and Arch Linux logos and keep the choice through updates

### Bug fixes (2)

- 2026-11-30  shell: fix(wifi): join eduroam and other enterprise networks with TTLS, TLS, an anonymous identity and the server's domain
- 2026-11-30  shell: fix(tools): index the control center pages of every variant

## 0.0.94.1  ·  2026-11-30

5 commits, 2026-11-29 to 2026-11-30.

### Bug fixes (5)

- 2026-11-30  core: Migration: hide niri hotkey overlay on existing installs
- 2026-11-30  core: Hide niri hotkey overlay manual trigger
- 2026-11-30  shell: Hide niri hotkey overlay at startup
- 2026-11-29  iso: fix(iso): limit mksquashfs to 4 processors to avoid OOM
- 2026-11-29  iso: fix(iso): build NVIDIA 580xx stack in /var/tmp (avoid permission/space issues)

## 0.0.94.0  ·  2026-11-29

5 commits, 2026-11-29.

### Features (5)

- 2026-11-29  iso: feat(iso): build and cache NVIDIA 580xx legacy stack from AUR when missing
- 2026-11-29  pkgs: feat(gpu): add dkms and 580xx offline deps
- 2026-11-29  installer: feat(gpu): generation-aware NVIDIA driver selection and nouveau blacklist
- 2026-11-29  installer: install: enable KillUserProcesses for clean session switches
- 2026-11-29  core: migration: enable KillUserProcesses for clean session switches

## 0.0.93.1  ·  2026-11-29

3 commits, 2026-11-29.

### Bug fixes (3)

- 2026-11-29  core: fix(session): kill GUI apps left from previous compositor session
- 2026-11-29  core: fix(awww): start wallpaper daemon per compositor display
- 2026-11-29  shell: fix(watchdog): replace stale supervisor across compositor/session switches

## 0.0.93.0  ·  2026-11-29

3 commits, 2026-11-29.

### Features (3)

- 2026-11-29  shell: feat: add display scaling controls to Screens page (niri and hyprland)
- 2026-11-29  shell: feat(niri): make cursor theme selector a collapsible dropdown
- 2026-11-29  shell: feat(niri): scan installed cursor themes and show a searchable selector in Cursor settings

## 0.0.92.2  ·  2026-11-29

1 commit, 2026-11-29.

### Bug fixes (1)

- 2026-11-29  shell: fix(niri): add missing QtQuick.Layouts import in Cursor settings page

## 0.0.92.1  ·  2026-11-29

8 commits, 2026-11-29.

### Bug fixes (7)

- 2026-11-29  iso: fix(iso): point the Hyprland session at Hyprland itself
- 2026-11-29  installer: fix(installer): run Hyprland without start-hyprland
- 2026-11-29  core: fix(compositor): prefer the running compositor over an inherited NIRI_SOCKET
- 2026-11-29  core: perf(session): start the shell before theme resolution and wallpaper restore
- 2026-11-29  core: fix(session): launch Hyprland directly instead of start-hyprland
- 2026-11-29  core: fix(hypr): revert timer deferral in config.reloaded handlers
- 2026-11-29  core: fix(hypr): avoid re-entrant deadlock in config.reloaded handlers

### Small changes (1)

- 2026-11-29  core: chore(hypr): log Hyprland startup to stdout

## 0.0.92.0  ·  2026-11-29

2 commits, 2026-11-29.

### Features (2)

- 2026-11-29  shell: feat(watchdog): make Always allow this skip the password for a built-in's plain command
- 2026-11-29  core: feat(gate): let Always allow this run a listed root command without the password

## 0.0.91.1  ·  2026-11-29

4 commits, 2026-11-29.

### Bug fixes (2)

- 2026-11-29  iso: fix(iso): ship complete Aequalyn tree in /opt/aequalyn whitelist
- 2026-11-29  core: fix(wallpaper): fall back to theme backgrounds when current/theme has none

### Small changes (2)

- 2026-11-29  shell: test: follow the watchdog IPC call shape and the installer helper link loop
- 2026-11-29  core: test: follow the variant split and aequalyn-qs-ipc in the floating and lock tests

## 0.0.91.0  ·  2026-11-29

2 commits, 2026-11-29.

### Features (2)

- 2026-11-29  shell: feat(niri): label and document the Hyprland-matching niri keys
- 2026-11-29  core: feat(niri): bind the same shell and window keys as Hyprland

## 0.0.90.1  ·  2026-11-29

6 commits, 2026-11-28 to 2026-11-29.

### Bug fixes (6)

- 2026-11-29  iso: fix(iso): stage the full niri config folder into the skel
- 2026-11-29  installer: fix(install): stage the Aequalyn tree and niri config, link all shell helpers
- 2026-11-28  iso: fix(iso): make the installer dock icon and live niri config work
- 2026-11-28  installer: fix(install): stage the full Aequalyn tree and PATH tools, verify the result
- 2026-11-28  shell: fix(watchdog): address the active shell over IPC on niri live sessions
- 2026-11-28  core: fix(shell): pin QS_CONFIG_PATH for variant shells and use a relative niri include

## 0.0.90.0  ·  2026-11-28

1 commit, 2026-11-28.

### Features (1)

- 2026-11-28  pkgs: feat(niri): install swayidle and wlsunset with niri

## 0.0.89.1  ·  2026-11-28

4 commits, 2026-11-28.

### Bug fixes (4)

- 2026-11-28  shell: fix(watchdog): stop Quickshell relaunching crashed shells itself and never load a patched Qt made for an older Qt
- 2026-11-28  shell: fix(settings): apply the niri power settings through aequalyn-idle-niri
- 2026-11-28  core: fix(idle): start swayidle on niri with its real config flag and whole quoted commands
- 2026-11-28  core: fix(dpms): power the monitors off and on through niri in a niri session

## 0.0.89.0  ·  2026-11-28

1 commit, 2026-11-28.

### Features (1)

- 2026-11-28  core: feat(migrations): install swayidle and wlsunset on systems with niri

## 0.0.88.1  ·  2026-11-28

5 commits, 2026-11-28.

### Bug fixes (5)

- 2026-11-28  core: fix(qs-ipc): stop passing a dash as the shell pid while the shell is down
- 2026-11-28  core: fix(themes): read the running shell variant's theme.conf and reach that shell through aequalyn-qs-ipc
- 2026-11-28  iso: fix: derive ISO name from live runner and set permissions for new config files
- 2026-11-28  shell: fix: remove remaining compositor conditionals from the niri variant and fold in watchdog fixes
- 2026-11-28  core: fix: make the SDDM niri entry actually launch niri and restore niri helpers

## 0.0.88.0  ·  2026-11-28

1 commit, 2026-11-28.

### Features (1)

- 2026-11-28  core: migration: install niri runtime packages on existing systems

## 0.0.87.0-1  ·  2026-11-28

4 commits, 2026-11-28.

### Small changes (4)

- 2026-11-28  github: docs: restore screenshot links after moving docs to common/
- 2026-11-28  shell: docs: restore screenshot links after moving docs to common/
- 2026-11-28  core: docs: restore screenshot links after moving docs to common/
- 2026-11-28  pkgs: refactor: split desktop packages by compositor

## 0.0.87.0  ·  2026-11-28

4 commits, 2026-11-28.

### Features (3)

- 2026-11-28  iso: feat: boot both Aequalyn runners with a build-time default
- 2026-11-28  installer: feat: install both compositor sets and both session entries
- 2026-11-28  core: feat: add runner-separated variants and shared theme resolver

### Small changes (1)

- 2026-11-28  shell: refactor: split Hyprland and niri into standalone variant trees

## 0.0.86.1-1  ·  2026-11-28

1 commit, 2026-11-28.

### Small changes (1)

- 2026-11-28  shell: docs(screenshots): show the shell over the Aequalyn wallpaper and theme

## 0.0.86.1  ·  2026-11-28

1 commit, 2026-11-28.

### Bug fixes (1)

- 2026-11-28  site: fix(site): keep every button of the Market's view switcher inside its frame

## 0.0.86.0  ·  2026-11-28

1 commit, 2026-11-28.

### Features (1)

- 2026-11-28  site: feat(site): give every card the Market cards' lean, pointer light and running ring

## 0.0.85.1  ·  2026-11-28

1 commit, 2026-11-28.

### Bug fixes (1)

- 2026-11-28  site: fix(site): spin card rings only while pointed at and move the pointer lights without layout, so hovers keep up with the pointer

## 0.0.85.0-1  ·  2026-11-28

1 commit, 2026-11-28.

### Small changes (1)

- 2026-11-28  site: refactor(site): order the nav, line up every page and the footer, and fold the themes page into the Market

## 0.0.85.0  ·  2026-11-28

6 commits, 2026-11-28.

### Features (3)

- 2026-11-28  site: feat(site): give the feature cards their own accents, icon echoes and a pointer light, and lay the home page's out unevenly
- 2026-11-28  market: feat(market): require strict new ids named after their repository and reserve Aequalyn's own
- 2026-11-28  site: feat(community): add a community page with the rules and how to publish and name a repository

### Bug fixes (1)

- 2026-11-28  iso: fix(boot): fill the screen with the theme's colour while GRUB boots instead of a black box

### Small changes (2)

- 2026-11-28  site: docs(site): remove external references
- 2026-11-28  market: docs(market): remove external references

## 0.0.84.1  ·  2026-11-28

3 commits, 2026-11-28.

### Bug fixes (3)

- 2026-11-28  core: fix(update): install the Wi-Fi password reveal helper on existing installs
- 2026-11-28  core: fix(keys): bring Super + Ctrl + N to existing installs
- 2026-11-28  shell: fix(watchdog): stop only the sandbox hosts under this watchdog's own hosts folder

## 0.0.84.0  ·  2026-11-28

3 commits, 2026-11-28.

### Features (3)

- 2026-11-28  shell: feat(quick-panel): add night light, power mode, microphone and airplane tiles, a microphone level and quick actions
- 2026-11-28  shell: feat(wifi): add per-network settings in the style of KDE and joining hidden networks
- 2026-11-28  shell: feat(store): show only community plugins on the live ISO

## 0.0.83.0-2  ·  2026-11-28

1 commit, 2026-11-28.

### Small changes (1)

- 2026-11-28  shell: shell: silence startup icon, colour and binding warnings

## 0.0.83.0-1  ·  2026-11-27

1 commit, 2026-11-27.

### Small changes (1)

- 2026-11-27  shell: tests: document the suite and vendor the live-session harness with watchdog restore

## 0.0.83.0  ·  2026-11-27

6 commits, 2026-11-27.

### Features (5)

- 2026-11-27  core: keys: bind Super + Ctrl + N to notification history
- 2026-11-27  shell: notifications: keep a persistent, grouped history you can re-read and manage
- 2026-11-27  shell: settings: reach sandboxed plugin stores over IPC (night light, battery guard, breaks, disk watch)
- 2026-11-27  shell: key hints: enable by default so Super + / has an IPC target
- 2026-11-27  shell: wifi: support captive portals, eduroam, network details and fast.com speed test

### Small changes (1)

- 2026-11-27  installer: install: ship the Wi-Fi helpers and the pinned password-reveal helper

## 0.0.82.0-2  ·  2026-11-27

1 commit, 2026-11-27.

### Small changes (1)

- 2026-11-27  core: install: link the new Wi-Fi helpers on PATH

## 0.0.82.0-1  ·  2026-11-27

1 commit, 2026-11-27.

### Small changes (1)

- 2026-11-27  iso: docs: document every option of every script

## 0.0.82.0  ·  2026-11-27

8 commits, 2026-11-27.

### Features (5)

- 2026-11-27  iso: add aequalyn-sign-iso: interactive menu to GPG-sign an ISO
- 2026-11-27  iso: iso-make: write .sha256, offer to split into .00x parts and push to GitHub Releases
- 2026-11-27  site: contact: add Discord and Reddit community cards
- 2026-11-27  site: nav: add Discord icon next to GitHub, linking to discord.gg/VwfceB5JbZ
- 2026-11-27  site: Add click-to-enlarge lightbox for pictures; reword homepage lead

### Small changes (3)

- 2026-11-27  site: docs: add 'Download and re-assemble the ISO' page
- 2026-11-27  site: docs: don't leak copy-button placeholder into meta description
- 2026-11-27  core: docs: add git clone command to 'On an existing Arch system'

## 0.0.81.0  ·  2026-11-26

3 commits, 2026-11-26.

### Features (2)

- 2026-11-26  site: feat(news): give every post a page of its own, with its full text from Markdown
- 2026-11-26  site: feat(theme): dress the backdrop in each theme's blurred wallpaper and its own colours

### Small changes (1)

- 2026-11-26  site: refactor(nav): drop the night and day filter from the theme picker

## 0.0.80.1  ·  2026-11-26

8 commits, 2026-11-26.

### Bug fixes (6)

- 2026-11-26  core: fix(session): lock at once after an automatic login on a disk that is not encrypted
- 2026-11-26  shell: fix(watchdog): show the staged packages in the root prompt and pin them by sha256
- 2026-11-26  core: fix(store): install only the package list that was approved, checked by its sha256
- 2026-11-26  core: fix(migrations): edit each home as its owner so a planted symlink cannot steer a root write
- 2026-11-26  core: fix(store): refuse package names that pacman would read as options
- 2026-11-26  shell: fix(batteryGuard): count a charge-limited battery as plugged in

### Small changes (2)

- 2026-11-26  installer: docs(security): note that autologin locks at once without disk encryption
- 2026-11-26  core: chore(legacy): remove the 20261509 scripts and their installed copies

## 0.0.80.0  ·  2026-11-26

1 commit, 2026-11-26.

### Features (1)

- 2026-11-26  shell: feat(manual): add a Quickshell section and the shortcuts page key

## 0.0.79.1  ·  2026-11-26

6 commits, 2026-11-26.

### Bug fixes (6)

- 2026-11-26  shell: fix(theme): recolour kitty without remote control or building a command from the colours
- 2026-11-26  shell: fix(watchdog): size the root prompt to its content and the screen so nothing overlaps
- 2026-11-26  shell: fix(nightLight): put the warm filter back whenever Hyprland reloads its config
- 2026-11-26  core: fix(webapps): keep web apps off Aequalyn's own Super + Shift keys and move YouTube to U
- 2026-11-26  core: fix(keybinds): bind Super + F1 to the manual and Super + Alt + K to the shortcuts page
- 2026-11-26  core: fix(kitty): turn remote control off and recolour open windows by reloading their config

## 0.0.79.0  ·  2026-11-26

1 commit, 2026-11-26.

### Features (1)

- 2026-11-26  site: feat(api): count one copy of an item a day and one rating per IP address

## 0.0.78.1  ·  2026-11-26

4 commits, 2026-11-26.

### Bug fixes (3)

- 2026-11-26  site: fix(theme): keep a theme with only one variant on instead of switching to another
- 2026-11-26  site: fix(home): send Get the ISO to the build guide while there is no release yet
- 2026-11-26  site: fix(design): size an icon inside a sentence like the text around it

### Small changes (1)

- 2026-11-26  site: refactor(build): drop every GitHub API lookup, so stars come only from visitors' ratings and the team from site.json

## 0.0.78.0  ·  2026-11-26

2 commits, 2026-11-26.

### Features (2)

- 2026-11-26  site: feat(themes): show each theme's preview with its colours as a small corner square
- 2026-11-26  site: feat(docs): build the documentation from the repositories' own Markdown, with search

## 0.0.77.1  ·  2026-11-26

1 commit, 2026-11-26.

### Bug fixes (1)

- 2026-11-26  site: fix(themes): name each card on the themes page after its theme, not its collection

## 0.0.77.0-1  ·  2026-11-26

3 commits, 2026-11-26.

### Small changes (3)

- 2026-11-26  site: chore(license): license the site under GPL-3.0 like the rest of Aequalyn
- 2026-11-26  site: ci(deploy): build the site and upload it to easyhost over FTPS
- 2026-11-26  site: docs(readme): describe the site and its build

## 0.0.77.0  ·  2026-11-26

6 commits, 2026-11-26.

### Features (6)

- 2026-11-26  site: feat(build): render every page, one page per Market item and the data the scripts read
- 2026-11-26  site: feat(design): bring the shell's Control Center look and every built-in theme to the site
- 2026-11-26  site: feat(market): show the Market nine to a page in five views with filters, sorting and star ratings
- 2026-11-26  site: feat(api): count views, hearts, copies and star ratings, and send contact messages from the host
- 2026-11-26  site: feat(pages): add the home, themes, news, team, contact, privacy and terms pages
- 2026-11-26  site: feat(coming-soon): add a standalone coming soon page

## 0.0.76.1  ·  2026-11-26

3 commits, 2026-11-26.

### Bug fixes (3)

- 2026-11-26  iso: fix(iso): always end the live session cleanly so SDDM brings its greeter back
- 2026-11-26  installer: fix(install): start the tty1 desktop fallback only on a console login
- 2026-11-26  shell: fix(watchdog): stop with the Hyprland session that started it and replace one left from a log out

## 0.0.76.0-1  ·  2026-11-26

1 commit, 2026-11-26.

### Small changes (1)

- 2026-11-26  shell: test(watchdog): expect a supervisor never to outlive its Hyprland session

## 0.0.76.0  ·  2026-11-26

1 commit, 2026-11-26.

### Features (1)

- 2026-11-26  core: feat(session): start a fresh desktop on log out with autologin on instead of SDDM relogin

## 0.0.75.3  ·  2026-11-26

8 commits, 2026-11-26.

### Bug fixes (8)

- 2026-11-26  core: fix(session): bring the SDDM greeter back after log out instead of a black screen
- 2026-11-26  core: fix(migrations): keep the tty1 desktop fallback from starting inside SDDM
- 2026-11-26  iso: fix(iso): start a fresh live desktop on log out instead of SDDM relogin
- 2026-11-26  installer: fix(install): autologin into the Aequalyn session with SDDM relogin off
- 2026-11-26  shell: fix(power): log out through aequalyn-logout
- 2026-11-26  iso: fix(iso): log the live user straight back in after log out
- 2026-11-26  installer: fix(install): log straight back in after log out when autologin is on
- 2026-11-26  shell: fix(power): end the login session on log out so SDDM always shows

## 0.0.75.2  ·  2026-11-26

1 commit, 2026-11-26.

### Bug fixes (1)

- 2026-11-26  installer: fix(install): quit when the installer window is closed from outside

## 0.0.75.1  ·  2026-11-25

5 commits, 2026-11-25.

### Bug fixes (5)

- 2026-11-25  iso: fix(build): bring the titlebar plugin's source into the ISO
- 2026-11-25  shell: fix(launchers): avoid DelegateModel crashes from search row moves
- 2026-11-25  iso: fix(build): build the titlebar plugin for the ISO's own Hyprland
- 2026-11-25  installer: fix(install): leave the titlebar plugin to be made for the installed Hyprland
- 2026-11-25  shell: fix(bar): scroll a full region from anywhere on the bar

## 0.0.75.0  ·  2026-11-25

1 commit, 2026-11-25.

### Features (1)

- 2026-11-25  core: feat(hyprbars): ship the titlebar plugin's source

## 0.0.74.1  ·  2026-11-25

1 commit, 2026-11-25.

### Bug fixes (1)

- 2026-11-25  core: fix(hyprbars): build the titlebar plugin for the Hyprland that is running

## 0.0.74.0-1  ·  2026-11-25

1 commit, 2026-11-25.

### Small changes (1)

- 2026-11-25  market: docs(look): name the glass surface as the shell has it

## 0.0.74.0  ·  2026-11-25

2 commits, 2026-11-25.

### Features (2)

- 2026-11-25  themes: feat(themes): start with the Aequalyn themes and offer the rest in the Store
- 2026-11-25  iso: feat(live): change themes without asking for the password

## 0.0.73.1  ·  2026-11-25

4 commits, 2026-11-25.

### Bug fixes (4)

- 2026-11-25  iso: fix(build): show every bar widget and keep the package database readable
- 2026-11-25  installer: fix(install): install every chosen profile's apps and every bar widget
- 2026-11-25  installer: fix(repair): write files every user can read
- 2026-11-25  core: fix(store): wear a look's bar and timings through the shell

## 0.0.73.0  ·  2026-11-25

1 commit, 2026-11-25.

### Features (1)

- 2026-11-25  core: feat(themes): leave built-in themes to be installed from the Store

## 0.0.72.1  ·  2026-11-25

2 commits, 2026-11-25.

### Bug fixes (2)

- 2026-11-25  core: fix(pacman): keep the package database readable for every user
- 2026-11-25  core: fix(bar): turn the ISO's hidden widgets back on

## 0.0.72.0-1  ·  2026-11-25

1 commit, 2026-11-25.

### Small changes (1)

- 2026-11-25  core: test(floating): expect no polling while the snap picker is closed

## 0.0.72.0  ·  2026-11-25

1 commit, 2026-11-25.

### Features (1)

- 2026-11-25  shell: feat(performance): add a lighter desktop that old hardware gets by itself

## 0.0.71.1  ·  2026-11-25

5 commits, 2026-11-25.

### Bug fixes (5)

- 2026-11-25  shell: perf(plume): paint the pointer effects only when they change
- 2026-11-25  shell: perf(bar): read the system without starting programs and redraw shapes only on change
- 2026-11-25  shell: fix(snap): ask Hyprland only when needed and keep sorted windows in place over a restart
- 2026-11-25  shell: fix(store): keep installed built-in themes under Built-in
- 2026-11-25  shell: fix(looks): wear a published look the same on any desktop

## 0.0.71.0  ·  2026-11-25

9 commits, 2026-11-25.

### Features (6)

- 2026-11-25  shell: feat(watchdog): read Hyprland's workspaces again without a restart
- 2026-11-25  shell: feat(theme): hand the browsers the whole palette
- 2026-11-25  core: feat(gate): change themes without asking for the password
- 2026-11-25  core: feat(browser-theme): colour Firefox and its like from the theme
- 2026-11-25  core: feat(keyring): open the keyring by itself on an automatic login
- 2026-11-25  core: feat(packages): add the installer's chosen apps at the first start with internet

### Bug fixes (3)

- 2026-11-25  shell: fix(watchdog): keep the session's file mode and run checked theme changes without asking
- 2026-11-25  shell: fix(showcase): place the default clock and date above the mark
- 2026-11-25  core: fix(session): load the titlebar without restarting the shell

## 0.0.70.2  ·  2026-11-25

1 commit, 2026-11-25.

### Bug fixes (1)

- 2026-11-25  core: fix(settings): honour settings that are turned off and leave out effects on old hardware

## 0.0.70.1  ·  2026-11-25

5 commits, 2026-11-25.

### Bug fixes (5)

- 2026-11-25  iso: fix(live): ship the browser colour so login does not ask for the admin password
- 2026-11-25  installer: fix(gate): find the display without the staged socket and refuse a second installer
- 2026-11-25  shell: fix(watchdog): keep root requests alive through shell restarts and busy moments
- 2026-11-25  shell: fix(control-center): let the installer's request outlive the shell and open only once
- 2026-11-25  core: fix(session): restart the shell at login only after open approval windows are answered

## 0.0.70.0  ·  2026-11-25

20 commits, 2026-11-25.

### Features (16)

- 2026-11-25  themes: feat(themes): move Spectral to the market
- 2026-11-25  market: feat(market): approve wallpaper spectral at 99d6a7bc3793 (#9)
- 2026-11-25  market: feat(market): approve theme spectral at 3b67e2005c22 (#8)
- 2026-11-25  core: feat(hypr): add quick panel keys for the cursor, Showcase and one look everywhere
- 2026-11-25  shell: feat(follow): let Showcase and the cursor follow the theme, the bar or a dock
- 2026-11-25  shell: feat(match): keep one look on the bar, docks, Showcase, cursor and text or one per theme
- 2026-11-25  shell: feat(quick-looks): add panels for the cursor, Showcase and one look everywhere
- 2026-11-25  themes: feat(themes): add gold, silver, bronze, ruby, emerald and platinum with day variants
- 2026-11-25  themes: feat(themes): make the metals and stones built in
- 2026-11-25  themes: feat(artgen): draw gradients in the shades of one metal or stone
- 2026-11-25  themes: feat(themes): add thirty gradient themes with day variants
- 2026-11-25  themes: feat(themes): list the themes every installed system has
- 2026-11-25  installer: feat(install): fetch the built-in themes after installation
- 2026-11-25  core: feat(themes): link the built-in themes on installed systems
- 2026-11-25  themes: feat(artgen): draw themes from a gradient of one, two or three colours
- 2026-11-25  core: feat(fastfetch): show the ae letters beside boxed system information

### Bug fixes (3)

- 2026-11-25  iso: fix(build): prefer Aequalyn's own packages over Arch's
- 2026-11-25  shell: perf(store): read the themes the system already keeps
- 2026-11-25  core: perf(themes): list every theme in one pass

### Small changes (1)

- 2026-11-25  shell: refactor(store): drop the special case for Spectral

## 0.0.69.1-1  ·  2026-11-25

8 commits, 2026-11-25.

### Small changes (8)

- 2026-11-25  github: docs(profile): show the desktop and list every repository
- 2026-11-25  lockscreens: docs(readme): list the Aequalyn login screen
- 2026-11-25  market: docs(guidelines): name the theme picker
- 2026-11-25  themes: docs(readme): point at the picker and the market
- 2026-11-25  pkgs: docs(readme): describe the minimal profile and the foot build
- 2026-11-25  iso: docs(readme): describe and show the boot menu
- 2026-11-25  installer: docs(screenshots): retake every page of the installer
- 2026-11-25  installer: docs(readme): describe the start page and the profiles

## 0.0.69.1  ·  2026-11-25

8 commits, 2026-11-25.

### Bug fixes (6)

- 2026-11-25  shell: fix(lock): keep the name clear of the clock on the classic lock screen
- 2026-11-25  shell: fix(watchdog): never start a second supervisor beside a busy one
- 2026-11-25  shell: fix(calculator): move its key to Super + Alt + C
- 2026-11-25  core: fix(keybinds): move the calculator off the main pane's key
- 2026-11-25  core: fix(hypr): ship no screens of another machine
- 2026-11-25  core: fix(migrations): move the calculator's key and drop the shipped screens on existing installs

### Small changes (2)

- 2026-11-25  shell: docs(screenshots): show the desktop as it is now
- 2026-11-25  shell: docs(readme): describe the shell as it is now

## 0.0.69.0-1  ·  2026-11-25

1 commit, 2026-11-25.

### Small changes (1)

- 2026-11-25  core: docs(readme): describe the core as it is now

## 0.0.69.0  ·  2026-11-24

2 commits, 2026-11-24.

### Features (2)

- 2026-11-24  market: feat(market): approve plugin dev-stats at cbc249c374c0 (#7)
- 2026-11-24  market: feat(market): review updates and keep an id with its owner

## 0.0.68.1  ·  2026-11-24

2 commits, 2026-11-24.

### Bug fixes (1)

- 2026-11-24  shell: fix(store): show one card for an installed id wherever it came from

### Small changes (1)

- 2026-11-24  market: docs(readme): describe how an update is reviewed

## 0.0.68.0-1  ·  2026-11-24

1 commit, 2026-11-24.

### Small changes (1)

- 2026-11-24  market: docs(guidelines): document a plugin's bar widget

## 0.0.68.0  ·  2026-11-24

2 commits, 2026-11-24.

### Features (2)

- 2026-11-24  shell: feat(bar): give Store plugins their own bar widget
- 2026-11-24  core: feat(store): check the bar widget a plugin declares

## 0.0.67.1  ·  2026-11-24

2 commits, 2026-11-24.

### Bug fixes (2)

- 2026-11-24  shell: fix(store): keep tiles and the catalog current
- 2026-11-24  core: fix(store): read the newest catalog and list built apps

## 0.0.67.0-1  ·  2026-11-24

1 commit, 2026-11-24.

### Small changes (1)

- 2026-11-24  core: test(store): cover records, catalog states and apps

## 0.0.67.0  ·  2026-11-24

7 commits, 2026-11-24.

### Features (6)

- 2026-11-24  market: feat(market): approve plugin dev-stats at 9e6586789c21 (#1)
- 2026-11-24  market: feat(market): approve cursor facet at 57e5ddf99822 (#3)
- 2026-11-24  market: feat(market): approve look lichen at 472826b4ad68 (#5)
- 2026-11-24  market: feat(market): approve wallpaper lichen at 295e297efc92 (#4)
- 2026-11-24  market: feat(market): approve app nudu at 1bd2afabb3fa (#6)
- 2026-11-24  shell: feat(plume): add heart and spade cursor shapes

### Bug fixes (1)

- 2026-11-24  shell: fix(store): fit the community buttons inside their cards

## 0.0.66.1  ·  2026-11-24

1 commit, 2026-11-24.

### Bug fixes (1)

- 2026-11-24  shell: fix(store): drop what the removed apps left behind

## 0.0.66.0-1  ·  2026-11-24

1 commit, 2026-11-24.

### Small changes (1)

- 2026-11-24  shell: test(shell): follow the new chooser, lock list and core folder

## 0.0.66.0  ·  2026-11-24

14 commits, 2026-11-24.

### Features (9)

- 2026-11-24  market: feat(market): record a preview picture for each item
- 2026-11-24  shell: feat(store): show approved market items in each community list
- 2026-11-24  market: feat(market): approve theme lichen at 74c192688886 (#2)
- 2026-11-24  market: feat(review): review submissions with labels instead of comments
- 2026-11-24  pkgs: feat(profiles): offer casual and work, and drop the category lists
- 2026-11-24  iso: feat(boot): give the live boot menus the Aequalyn look
- 2026-11-24  installer: feat(profiles): choose from eight profiles and scroll in low windows
- 2026-11-24  core: feat(keybinds): add the quick looks keys
- 2026-11-24  shell: feat(quick-looks): switch the bar, docks, lock and login screens from a key

### Bug fixes (5)

- 2026-11-24  core: fix(store): update market items only to reviewed commits
- 2026-11-24  core: fix(store): refuse plugins with broken QML and drop the lint noise
- 2026-11-24  market: fix(market): key submissions by kind and the id the store installs
- 2026-11-24  installer: fix(install): never leave an install without its browser
- 2026-11-24  core: fix(store): check a plugin's scripts and tell same-named items apart

## 0.0.65.1  ·  2026-11-24

4 commits, 2026-11-24.

### Bug fixes (4)

- 2026-11-24  shell: fix(store): install catalog items by kind and name
- 2026-11-24  shell: fix(plugins): turn community plugins on and off over ipc
- 2026-11-24  pkgs: fix(nudu): ship the package with its icon
- 2026-11-24  shell: fix(install-menu): point every choice at a package that exists

## 0.0.65.0  ·  2026-11-24

22 commits, 2026-11-24.

### Features (17)

- 2026-11-24  shell: feat(install-menu): show app icons in the install and remove choosers
- 2026-11-24  iso: feat(fonts): use the full Aequalyn font on the live login screen
- 2026-11-24  lockscreens: feat(fonts): use the full Aequalyn font on the login screen
- 2026-11-24  installer: feat(fonts): install the Aequalyn fonts system-wide
- 2026-11-24  shell: feat(manual): add the Aequalyn manual
- 2026-11-24  shell: feat(updates): check themes, package lists, installer and lock screens
- 2026-11-24  shell: feat(install-menu): open the remove menu over ipc
- 2026-11-24  shell: feat(fonts): use the chosen fonts across the shell and list every installed font
- 2026-11-24  shell: feat(plugins): register showcase, manual and fonts
- 2026-11-24  shell: feat(showcase): add desktop widgets
- 2026-11-24  core: feat(lock): lock with the chosen screen only and add face unlock on space
- 2026-11-24  core: feat(update): keep themes, package lists and the installer current
- 2026-11-24  core: feat(fonts): ship the Aequalyn fonts and use the UI font in titlebars
- 2026-11-24  core: feat(migrations): bring live fonts to existing installs
- 2026-11-24  pkgs: feat(foot): reload fonts live and fit proportional fonts
- 2026-11-24  pkgs: feat(lists): add python-fonttools for the font script
- 2026-11-24  core: feat(fonts): apply any chosen font across apps and terminals

### Bug fixes (4)

- 2026-11-24  core: fix(migrations): bring the nudu icon to existing installs
- 2026-11-24  iso: fix(iso): restore the build scripts a merge filled with blank lines
- 2026-11-24  shell: fix(lock): keep custom lock layouts unlockable
- 2026-11-24  shell: fix(keybinds): wait for the saved state before syncing binds

### Small changes (1)

- 2026-11-24  shell: docs(style): reword the accent comment

## 0.0.64.2  ·  2026-11-24

2 commits, 2026-11-24.

### Bug fixes (2)

- 2026-11-24  installer: fix(sync): restore the installer the local merge gutted and keep the upstream fixes
- 2026-11-24  core: fix(sync): restore the core tree the local merge gutted and keep the upstream fixes

## 0.0.64.1  ·  2026-11-23

1 commit, 2026-11-23.

### Bug fixes (1)

- 2026-11-23  core: fix(install): repair syntax errors in install script

## 0.0.64.0  ·  2026-11-23

1 commit, 2026-11-23.

### Features (1)

- 2026-11-23  shell: feat(plume): add new cursor arrow shapes with poker suit icons

## 0.0.63.1  ·  2026-11-23

5 commits, 2026-11-23.

### Bug fixes (5)

- 2026-11-23  iso: fix(iso): resolve leftover merge conflict markers
- 2026-11-23  shell: fix(bar): show ae logo in apps menu widget
- 2026-11-23  shell: fix(install-menu): remove app icons from install and remove choosers
- 2026-11-23  installer: fix(installer): keep browser theme policy readable on target
- 2026-11-23  iso: fix(iso): ship readable browser policy dirs and theme sync on

## 0.0.63.0  ·  2026-11-23

1 commit, 2026-11-23.

### Features (1)

- 2026-11-23  shell: feat(settings): enable browser theme sync by default

## 0.0.62.2  ·  2026-11-23

10 commits, 2026-11-23.

### Bug fixes (10)

- 2026-11-23  core: fix(browser-theme): publish a policy the browser can actually read
- 2026-11-23  core: fix(hypr): put ~/.local/bin on Hyprland's PATH
- 2026-11-23  installer: fix(installer): always provision the watchdog on PATH
- 2026-11-23  core: fix(install): link the watchdog with a portable relative path
- 2026-11-23  iso: fix: install live lock PAM stacks and fix aequalyn share modes
- 2026-11-23  installer: fix: install lock PAM stacks on fresh installs
- 2026-11-23  core: fix: install lock PAM stacks in migration
- 2026-11-23  iso: fix: restore shell helper and pacman directory modes
- 2026-11-23  installer: fix: pin Aequalyn FM and restore pacman dir modes
- 2026-11-23  core: fix: repair FM launcher, dock pin and pacman permissions

## 0.0.62.1  ·  2026-11-23

2 commits, 2026-11-23.

### Bug fixes (2)

- 2026-11-23  shell: fix(plugins): avoid disabling plugins during config swaps
- 2026-11-23  core: fix(update): mark quickshell config swaps during updates

## 0.0.62.0-1  ·  2026-11-23

1 commit, 2026-11-23.

### Small changes (1)

- 2026-11-23  shell: test(navigation): cover arrow switching in control center and store

## 0.0.62.0  ·  2026-11-23

1 commit, 2026-11-23.

### Features (1)

- 2026-11-23  shell: feat(navigation): enhance control center and store with arrow list switching

## 0.0.61.0  ·  2026-11-23

4 commits, 2026-11-22 to 2026-11-23.

### Features (2)

- 2026-11-23  shell: feat(installMenu): filter chooser actions by installed state
- 2026-11-22  core: feat(migrations): add chooser key migrations

### Bug fixes (1)

- 2026-11-23  shell: fix(settings): restore theme and wallpaper keys

### Small changes (1)

- 2026-11-23  shell: test(installMenu): cover installed-state chooser behavior

## 0.0.60.1-1  ·  2026-11-22

3 commits, 2026-11-22.

### Small changes (3)

- 2026-11-22  shell: test(store): add app page regression coverage
- 2026-11-22  shell: docs(store): document app chooser and metadata
- 2026-11-22  shell: refactor(store): share compact control center controls

## 0.0.60.1  ·  2026-11-22

6 commits, 2026-11-22.

### Bug fixes (6)

- 2026-11-22  shell: fix(store): finish side navigation wiring
- 2026-11-22  shell: fix(store): finish search result labels
- 2026-11-22  shell: fix(store): finish AI app page opener
- 2026-11-22  shell: fix(store): finish web app icon fallback
- 2026-11-22  shell: fix(store): finish category chips wiring
- 2026-11-22  shell: fix(store): use icon policy for installed rows

## 0.0.60.0  ·  2026-11-22

8 commits, 2026-11-22.

### Features (7)

- 2026-11-22  shell: feat(store): show AI apps with app pages
- 2026-11-22  shell: feat(store): use generated icons and badges everywhere
- 2026-11-22  shell: feat(store): route package installs and removals through IPC
- 2026-11-22  shell: feat(store): browse apps by curated categories
- 2026-11-22  shell: feat(store): fetch app details with validated names
- 2026-11-22  shell: feat(store): add shared app browser helpers
- 2026-11-22  shell: feat(store): generate package descriptions and icons

### Small changes (1)

- 2026-11-22  shell: refactor(store): share app card grids

## 0.0.59.1  ·  2026-11-22

4 commits, 2026-11-22.

### Bug fixes (4)

- 2026-11-22  shell: fix(lock): ensure lock plugin loads and clean up debug status
- 2026-11-22  shell: fix(lock-editor): match preview resolution and element sizes to real lock
- 2026-11-22  shell: fix(lock): show custom layout elements on real lock screen
- 2026-11-22  shell: fix(settings): make lock preview follow current wallpaper

## 0.0.59.0  ·  2026-11-22

11 commits, 2026-11-22.

### Features (9)

- 2026-11-22  shell: feat(settings): redesign lock screen editor with palette and larger preview
- 2026-11-22  shell: feat(lock): add custom lock layout editor with draggable elements
- 2026-11-22  shell: feat(store): add checked Flatpak and Snap ids
- 2026-11-22  shell: feat(settings): add live lock screen editor preview with drag handles
- 2026-11-22  shell: feat(installMenu): add two-list chooser panel
- 2026-11-22  shell: feat(installOptions): add curated package choices
- 2026-11-22  shell: feat(store): add deterministic app icon set
- 2026-11-22  shell: feat(lock): add lock screen editor settings
- 2026-11-22  core: feat(keybinds): open install and remove choosers

### Bug fixes (2)

- 2026-11-22  shell: fix(settings): show wallpaper in lock screen preview
- 2026-11-22  shell: fix(settings): repair lock screen editor section in Sleep page

## 0.0.58.1  ·  2026-11-22

1 commit, 2026-11-22.

### Bug fixes (1)

- 2026-11-22  shell: fix(lock): add breathing room to lock style layouts

## 0.0.58.0-1  ·  2026-11-22

1 commit, 2026-11-22.

### Small changes (1)

- 2026-11-22  shell: test(lock): add lock style and settings wiring checks

## 0.0.58.0  ·  2026-11-22

44 commits, 2026-11-22.

### Features (34)

- 2026-11-22  shell: feat(lock): implement legacy lock style layouts in LockView
- 2026-11-22  shell: feat(lock): wire use24h and lock style settings into lock view
- 2026-11-22  core: feat(lock): wire Quickshell lock setup, PAM helpers, and idle/sleep integration
- 2026-11-22  shell: feat(lock): add Aequalyn session lock service with glance unlock
- 2026-11-22  core: feat(store): prefer checked sources in app info
- 2026-11-22  core: feat(store): resolve package ids for app pages
- 2026-11-22  shell: feat(plugins): register install chooser plugin
- 2026-11-22  installer: feat(installer): offer package profiles for store categories
- 2026-11-22  pkgs: feat(profiles): add category package lists
- 2026-11-22  shell: feat(atelier): enhance bar and dock settings with clipboard-style controls
- 2026-11-22  shell: feat(settings): enhance control center with shared segmented choices
- 2026-11-22  shell: feat(settings): redesign clipboard settings with control center rows
- 2026-11-22  shell: Add wallpaper blur to lock screen
- 2026-11-22  core: Use Aequalyn lock plugin when enabled
- 2026-11-22  shell: Add minimal Aequalyn lock screen plugin (hyprlock-style)
- 2026-11-22  shell: Show sudo status message and hide button when wired
- 2026-11-22  core: Enable hyprlock empty input for Glance face unlock
- 2026-11-22  shell: Add sudo face auth button to Glance panel
- 2026-11-22  shell: Port omarchy-glance face unlock widget to Aequalyn bar
- 2026-11-22  shell: feat(store): rebuild Get pages with stable media previews
- 2026-11-22  shell: feat(settings): carry plugin preview metadata from manifests
- 2026-11-22  shell: feat(store): add Installed filter for themes
- 2026-11-22  shell: feat(store): show theme status as labels instead of top list
- 2026-11-22  shell: feat(store): theme detail page with preview, colors, readme
- 2026-11-22  shell: feat(store): view theme README inside the Store
- 2026-11-22  shell: feat(store): wider previews and open README on click
- 2026-11-22  shell: feat(store): add video previews for wallpaper cards
- 2026-11-22  shell: feat(store): larger theme/wallpaper preview thumbnails
- 2026-11-22  shell: feat(store): compact plugin-style cards for themes/wallpapers
- 2026-11-22  shell: feat(store): paginate theme/wallpaper catalog 15 per page
- 2026-11-22  shell: feat(store): filter themes by Built-in/Community label
- 2026-11-22  shell: feat(store): label themes as Built-in or Community
- 2026-11-22  shell: feat(store): sync themes/wallpapers from aequalyn-themes as cards
- 2026-11-22  pkgs: nudu: add custom nudu.svg icon and install it

### Bug fixes (5)

- 2026-11-22  shell: Load wallpaper from hyprlock config when settings path is empty
- 2026-11-22  shell: Keep sudo setup terminal open after completion
- 2026-11-22  shell: fix(store): remove invalid MediaPlayer loop constant
- 2026-11-22  shell: fix(store): move readme click to preview, restore install button
- 2026-11-22  shell: fix(store): keep 3-row catalog page with ghost cards

### Small changes (5)

- 2026-11-22  core: chore(migrations): install Aequalyn lock PAM stacks
- 2026-11-22  pkgs: docs(profiles): list category package profiles
- 2026-11-22  shell: chore(settings): refresh indexed lock editor settings
- 2026-11-22  shell: Refine lock plugin; keep experimental and off by default
- 2026-11-22  themes: docs: add README.md for every theme

## 0.0.57.1  ·  2026-11-22

5 commits, 2026-11-22.

### Bug fixes (3)

- 2026-11-22  shell: fix(watchdog): raise shell RAM ceiling to 2048 MiB
- 2026-11-22  installer: fix(installer): raise sudo wrong-password attempts to 10 for installed user
- 2026-11-22  iso: fix(iso): raise sudo wrong-password attempts to 10 for live user

### Small changes (2)

- 2026-11-22  installer: nudu: use custom nudu icon instead of drive-harddisk
- 2026-11-22  core: nudu: use custom nudu icon instead of drive-harddisk

## 0.0.57.0  ·  2026-11-22

4 commits, 2026-11-22.

### Features (4)

- 2026-11-22  installer: feat: plant btop/nudu .desktop entries on install
- 2026-11-22  shell: feat: launch console apps in terminal (add ghostty fallback)
- 2026-11-22  pkgs: feat(nudu): .desktop launches via xdg-terminal-exec
- 2026-11-22  core: feat: add .desktop entries for btop and nudu (terminal via xdg-terminal-exec)

## 0.0.56.1-1  ·  2026-11-22

7 commits, 2026-11-22.

### Small changes (7)

- 2026-11-22  themes: docs: regenerate and update documentation
- 2026-11-22  lockscreens: docs: regenerate and update documentation
- 2026-11-22  shell: docs: regenerate and update documentation
- 2026-11-22  pkgs: docs: regenerate and update documentation
- 2026-11-22  iso: docs: regenerate and update documentation
- 2026-11-22  installer: docs: regenerate and update documentation
- 2026-11-22  core: docs: regenerate and update documentation

## 0.0.56.1  ·  2026-11-22

5 commits, 2026-11-22.

### Bug fixes (5)

- 2026-11-22  shell: watchdog: don't kill sudo in detached (setsid) terminals
- 2026-11-22  shell: fix(snap): enhance snap with key-only flyout trigger
- 2026-11-22  shell: fix(layouts): enhance cycle picker with one-entry cycle support
- 2026-11-22  core: fix(layouts): enhance layout tool with one-entry cycle support
- 2026-11-22  core: fix(floating): enhance floating with key-only snap trigger

## 0.0.56.0-1  ·  2026-11-22

1 commit, 2026-11-22.

### Small changes (1)

- 2026-11-22  core: docs(floating): enhance docs with key-only snap trigger

## 0.0.56.0  ·  2026-11-22

4 commits, 2026-11-22.

### Features (4)

- 2026-11-22  shell: feat(docks): enhance plugin with imported looks and hex colors
- 2026-11-22  shell: feat(bar): enhance plugin with imported looks and style options
- 2026-11-22  shell: feat(bar): add screen decor, button, and full settings controls
- 2026-11-22  shell: feat(media): enhance plugin with wheel action setting

## 0.0.55.1  ·  2026-11-22

3 commits, 2026-11-22.

### Bug fixes (3)

- 2026-11-22  iso: fix(iso): ship hyprbars plugin to live user home
- 2026-11-22  installer: fix(installer): copy default SDDM theme and hyprbars plugin
- 2026-11-22  core: fix(floating): only emit hyprbars rules when plugin is loaded

## 0.0.55.0  ·  2026-11-21

2 commits, 2026-11-21.

### Features (2)

- 2026-11-21  iso: feat(iso): add interactive build menu (fresh vs skip download)
- 2026-11-21  core: feat(migration): keep LocalSend port 53317 open; document in architecture

## 0.0.54.1  ·  2026-11-21

5 commits, 2026-11-21.

### Bug fixes (5)

- 2026-11-21  core: fix(floating): per-workspace hyprbar rules without catch-all
- 2026-11-21  shell: fix(bar): highlight active workspace via focusedWorkspace fallback
- 2026-11-21  shell: fix(bar): highlight active workspace by active state too
- 2026-11-21  core: fix(floating): show hyprbar only on floating workspaces
- 2026-11-21  core: fix(floating): restart shell after loading titlebar to resync workspace state

## 0.0.54.0  ·  2026-11-21

2 commits, 2026-11-21.

### Features (2)

- 2026-11-21  core: feat: ship hyprbars.so and migration to install it for existing users
- 2026-11-21  core: feat(migration): add 20261121-2 to deploy floating titlebar keybind and deferred load

## 0.0.53.1  ·  2026-11-21

3 commits, 2026-11-21.

### Bug fixes (3)

- 2026-11-21  shell: fix(snap): reduce fallback top margin to 20px
- 2026-11-21  shell: fix(snap): reserve top margin when bar is non-exclusive to avoid hiding titlebars
- 2026-11-21  core: fix(floating): prevent duplicate titlebar buttons on repeated load

## 0.0.53.0  ·  2026-11-21

3 commits, 2026-11-21.

### Features (2)

- 2026-11-21  core: feat(floating): load hyprbars titlebar 10s after session start
- 2026-11-21  core: feat(floating): add Super+Shift+T keybind to load titlebar on demand

### Bug fixes (1)

- 2026-11-21  core: fix(floating): never auto-load hyprbars during startup; load only on demand

## 0.0.52.1  ·  2026-11-21

3 commits, 2026-11-21.

### Bug fixes (2)

- 2026-11-21  core: fix(floating): delay hyprbars load to 60s
- 2026-11-21  core: fix(floating): delay hyprbars load to 15s to avoid startup crash

### Small changes (1)

- 2026-11-21  core: revert: disable automatic hyprbars loading to restore stability

## 0.0.52.0  ·  2026-11-21

1 commit, 2026-11-21.

### Features (1)

- 2026-11-21  core: feat(floating): load hyprbars titlebar after session start to avoid startup crash

## 0.0.51.1  ·  2026-11-21

9 commits, 2026-11-21.

### Bug fixes (7)

- 2026-11-21  core: fix(floating): load hyprbars safely via deferred IPC, avoiding startup crash
- 2026-11-21  core: fix(floating): load hyprbars plugin asynchronously without deadlocking reload
- 2026-11-21  core: fix(floating): load titlebar decorations on first config pass
- 2026-11-21  shell: fix(fm): route shell startup through the watchdog instead of a bare qs -n -d
- 2026-11-21  shell: fix(snap): restore layout area clicks and keep floaters clear of moved bars and docks
- 2026-11-21  core: fix(store): make app-info resilient and accept spaced app names
- 2026-11-21  shell: fix(store): make app pages complete and show source failures in red

### Small changes (2)

- 2026-11-21  core: revert: restore original floating.lua to avoid startup crashes
- 2026-11-21  core: test(snap): cover preset identity and bar reflow invariants

## 0.0.51.0  ·  2026-11-21

6 commits, 2026-11-21.

### Features (5)

- 2026-11-21  core: feat(store): add app-info with source-specific package identifiers
- 2026-11-21  shell: feat(store): show settings in search and give each app a full organized page
- 2026-11-21  shell: feat(store): show live search results in the control center style
- 2026-11-21  shell: feat(shell): retitle the control center, add a Store search and the About wordmark
- 2026-11-21  core: feat(floating): start new windows at half-screen size

### Small changes (1)

- 2026-11-21  core: style(floating): swap titlebar colors and simplify button glyphs

## 0.0.50.1  ·  2026-11-21

4 commits, 2026-11-21.

### Bug fixes (4)

- 2026-11-21  core: fix(floating): restore minimize state and align snap trigger
- 2026-11-21  shell: fix(snap): open from the top edge without a drag
- 2026-11-21  iso: fix(iso): no sudo lecture for the live user -- the gate's pipe cannot meet it
- 2026-11-21  shell: fix(watchdog): sudo's first-time lecture breaks the gate's password pipe -- say it plainly

## 0.0.50.0  ·  2026-11-21

7 commits, 2026-11-21.

### Features (6)

- 2026-11-21  shell: feat(snap): add resolution-aware layout picker flyout — one-row layouts, area chooser, drag-to-top and titlebar-safe zones
- 2026-11-21  shell: feat(snap): register the flyout plugin and enable it for new and existing installs
- 2026-11-21  core: feat(floating): add Floating to the catalogue and layout CLI — 38th arrangement, guarded workspace rules
- 2026-11-21  core: feat(floating): add guarded compositor module — decorations, resize hooks, drag tracking and per-workspace state
- 2026-11-21  core: feat(floating): add Floating to the layout picker — Super + Ctrl + L, then f
- 2026-11-21  core: feat(snap): bind Super + G to the shell flyout

### Bug fixes (1)

- 2026-11-21  shell: fix(settings): preserve unmanaged sections such as per-workspace layouts when saving

## 0.0.49.1  ·  2026-11-21

7 commits, 2026-11-21.

### Bug fixes (5)

- 2026-11-21  core: fix(migration): repair stale Floating rules, add it to the cycle and keep Super + G on updates
- 2026-11-21  iso: fix(iso): the supervisor's RAM budgets must fit software rendering
- 2026-11-21  core: fix(session-start): never race the watchdog with an unsupervised shell
- 2026-11-21  shell: fix(watchdog): a boot race that left the desktop unsupervised -- socket first, longer start wait, self-healing adoption
- 2026-11-21  iso: fix(iso): the live watchdog link, against mkarchiso's mode stripping

### Small changes (2)

- 2026-11-21  core: docs(floating): document arrangements, the snap flyout and live bar-aware placement
- 2026-11-21  core: test(floating): add offline checks for rules, module safety and snap integration

## 0.0.49.0  ·  2026-11-21

4 commits, 2026-11-21.

### Features (4)

- 2026-11-21  iso: feat(iso): Install Aequalyn through the desktop's root gate
- 2026-11-21  installer: feat(install): --gate -- the root gate's half, for the live ISO's launcher
- 2026-11-21  shell: feat(gate): Install Aequalyn rides the gate on the live ISO -- qs ipc call aequalyn install
- 2026-11-21  iso: feat(iso): the live session carries its password like an installed one

## 0.0.48.1  ·  2026-11-21

5 commits, 2026-11-21.

### Bug fixes (3)

- 2026-11-21  iso: fix(iso): a supervised live desktop, and a /usr/local/bin that cannot drift stale
- 2026-11-21  shell: fix(rootTest): an update's restart starts the demo quietly -- AEQUALYN_PLUGIN_PLANNED
- 2026-11-21  shell: fix(store): Arch packages through the gate, detached consoles for the rest

### Small changes (2)

- 2026-11-21  core: docs(architecture): the Store's Arch packages ride the gate too (missed in the store commit)
- 2026-11-21  shell: docs(watchdog): the gate's boundary, said plainly -- the desktop's code is supervised, the person's terminal is not

## 0.0.48.0  ·  2026-11-21

5 commits, 2026-11-21.

### Features (5)

- 2026-11-21  core: feat(store): Arch package installs ride the root gate -- gate-pkg
- 2026-11-21  shell: feat(gate): the control center's own privileged actions ride the same gate
- 2026-11-21  core: feat(gate): browser-theme and sddm ride the root gate -- one password prompt for the whole desktop
- 2026-11-21  shell: feat(rootTest): the root gate's own self-test, beside watchdogTest -- and the built-in root manifest that makes it possible
- 2026-11-21  core: feat(store): a plugin's root actions are declared up front -- needsRoot in plugin.json is validated (fixed argv, no shells, no nested sudo) and printed while the Store checks it, before anything installs; aequalyn-watchdog is an allowed program so a plugin can ask the gate

## 0.0.47.1  ·  2026-11-21

2 commits, 2026-11-21.

### Bug fixes (2)

- 2026-11-21  core: fix(askpass): say which process is asking for the password -- the title names the caller's chain from /proc, so a plugin's helper can never look like 'the system' asking
- 2026-11-21  core: fix(update): restart the supervisor onto its new binary -- stop (the desktop keeps running), start (the fresh one adopts the shell), then restart-all; a failed start clears the stop marker so the shell's keep-alive never respects a stale one

## 0.0.47.0-1  ·  2026-11-21

1 commit, 2026-11-21.

### Small changes (1)

- 2026-11-21  core: docs: architecture.md tells the supervisor and root-gate story (declared, pinned, approved, sudo -S -- and what happens to a plugin that tries otherwise); Security.md records the plugin-root gap the gate closes, and drops the stale maintainer-sudoless note

## 0.0.47.0  ·  2026-11-21

4 commits, 2026-11-21.

### Features (2)

- 2026-11-21  shell: feat(watchdog): the root gate -- a plugin runs as root only through one declared, approved door
- 2026-11-21  shell: feat(watchdogTest): the sandbox's built-in demo, on the Plugins page -- turned on, it crashes, leaks and crashes again on purpose, each step narrated, and the watchdog turns it off while the shell stays up; turning it on again replays it

### Bug fixes (2)

- 2026-11-21  shell: fix(watchdog): a plugin turned on again in Settings starts again -- the disable note and failure window clear when settings wants it back, not only through the CLI
- 2026-11-21  shell: fix(watchdog): hosts link the root JS modules too -- settings/UserPlugins.qml imports ../Plugins.js, which resolved nowhere inside a host config and made every sandboxed plugin fail to load

## 0.0.46.1  ·  2026-11-21

4 commits, 2026-11-21.

### Bug fixes (4)

- 2026-11-21  shell: fix(bar): hide empty slots above the configured workspace count
- 2026-11-21  shell: fix(plugins): a load failure gets a ten-second grace before anything is turned off -- an update swaps the config tree under the running shell, its watcher reloads onto a half-copied tree, and those failures are transient; only a plugin still failing after the grace is disabled (a good load anywhere stops the clock)
- 2026-11-21  shell: fix(watchdog): run the daemon and every child from $HOME -- an update replaces the config folder, and a shell spawned with a cwd inside it is born broken in ways a heartbeat cannot see
- 2026-11-21  core: fix(update): restart through the supervisor when it runs -- a planned restart instead of pkill, so an update is never counted as crashes and sandboxed plugins come back on the new code

## 0.0.46.0  ·  2026-11-21

8 commits, 2026-11-21.

### Features (5)

- 2026-11-21  shell: feat(watchdog): restart-all -- a planned restart of the shell and every sandboxed plugin, counted as none of their failures
- 2026-11-21  core: feat(watchdog): start the shell under aequalyn-watchdog, restart it through the supervisor, and put the command on PATH at install
- 2026-11-21  shell: feat(watchdog): supervise the shell and sandbox background plugins out of process -- a crash, hang, leak or broken plugin takes down only itself
- 2026-11-21  shell: feat(store): add two left navigation columns
- 2026-11-21  shell: feat(center): show the total on the all chip

### Bug fixes (3)

- 2026-11-21  core: fix(update): make the root-owned clones readable after every sync -- sudo's umask left new files 600 and the install's tar could not read them
- 2026-11-21  shell: fix(center): apply layouts directly from the cards
- 2026-11-21  shell: fix(center): open all on its first full page

## 0.0.45.1  ·  2026-11-21

1 commit, 2026-11-21.

### Bug fixes (1)

- 2026-11-21  shell: fix(center): fit all three grid rows in the pane

## 0.0.45.0-1  ·  2026-11-21

2 commits, 2026-11-21.

### Small changes (2)

- 2026-11-21  shell: style(store): fit text in grid cards
- 2026-11-21  shell: style(center): fit text in layout cards

## 0.0.45.0  ·  2026-11-21

1 commit, 2026-11-21.

### Features (1)

- 2026-11-21  shell: feat(center): page layouts in a 5x3 grid

## 0.0.44.1  ·  2026-11-21

23 commits, 2026-11-21.

### Bug fixes (23)

- 2026-11-21  shell: fix(center): follow the bar and keep preview docks inside
- 2026-11-21  core: fix(ai): allow scripts and manage system tools
- 2026-11-21  shell: fix(store): manage system ai tools too
- 2026-11-21  core: fix(ai): remove managed tools when npm is gone
- 2026-11-21  shell: fix(store): make ai tools launchable and gridded
- 2026-11-21  shell: fix(store): show icons for installed apps
- 2026-11-21  shell: fix(store): grid categories instead of web filters
- 2026-11-21  shell: fix(store): grid web app category filters
- 2026-11-21  shell: fix(store): make popular app buttons a 2x2 grid
- 2026-11-21  shell: fix(store): keep filtered web apps in grid
- 2026-11-21  shell: fix(store): filter web apps by category
- 2026-11-21  shell: fix(store): remove counts from store menu
- 2026-11-21  shell: fix(store): show backend buttons only on popular app cards
- 2026-11-21  shell: fix(store): initialize plugin tiles and picker overlay
- 2026-11-21  shell: fix(store): order plugin grids around git install form
- 2026-11-21  shell: fix(store): show plugin grids below git install form
- 2026-11-21  shell: fix(store): list built-in plugins in store
- 2026-11-21  shell: fix(store): share filter widths and restyle section rail
- 2026-11-21  shell: fix(center): share tab width equally
- 2026-11-21  shell: fix(center): normalize settings style
- 2026-11-21  shell: fix(store): fit installed card actions and add aur button to popular apps
- 2026-11-21  shell: fix(store): show installed packages under all apps instead of your apps
- 2026-11-21  shell: fix(store): add your apps, backend filters and web app categories

## 0.0.44.0  ·  2026-11-21

3 commits, 2026-11-21.

### Features (2)

- 2026-11-21  shell: feat(store): All apps as the same card view -- five to a row, fifteen to a page, ghost slots keeping every page's shape
- 2026-11-21  shell: feat(store): web apps as cards like the AppImages (fifteen to a page, five to a row), and the popular apps grid paged the same

### Bug fixes (1)

- 2026-11-21  shell: fix(store): the popular apps grid as rows of five (three to a page), ghost slots included -- 236px cards only packed four to a row

## 0.0.43.1  ·  2026-11-21

5 commits, 2026-11-20 to 2026-11-21.

### Bug fixes (4)

- 2026-11-21  installer: fix(installer): wire the seed_webapps flag: first boot plants the default web apps (the Store's domain), with the installer's chosen browser
- 2026-11-20  shell: fix(store): the card page holds its full 5x3 stage, ghost rows included -- a short page shows its cards in place, never a shrunken view
- 2026-11-20  shell: fix(store): every card slot carries the same preferred width, so a short page sits its one card top-left -- fillWidth alone let it take the whole row
- 2026-11-20  shell: fix(store): keep every card row's five slots, so a short page sits its cards top-left instead of stretching the last one

### Small changes (1)

- 2026-11-21  shell: refactor(store): web apps and AI tools live in the Store now, with the control center's Apps pages gone -- default apps' service moved to its one consumer, the picker plugin

## 0.0.43.0  ·  2026-11-20

3 commits, 2026-11-20.

### Features (2)

- 2026-11-20  shell: feat(store): bring AppImages in -- an in-window picker, cards five to a row with pages, an icon always in the menu -- and dress the Store as the control center
- 2026-11-20  core: feat(store): import AppImages, checked with nothing inside them run -- every packaging read (squashfs, dwarfs, erofs, type-1 ISO), an icon always in the apps menu, the Store their default opener, and the Market carrying them pinned by sha256

### Bug fixes (1)

- 2026-11-20  shell: fix(appLauncher): list apps installed while the shell ran (the startup entry model never sees them), with search and refresh over IPC

## 0.0.42.0  ·  2026-11-20

19 commits, 2026-11-20.

### Features (15)

- 2026-11-20  shell: feat(store): find any app in Arch, the AUR, Flathub and Snap from the Apps page, and install it from its own backend
- 2026-11-20  core: feat(store): search apps in Arch, the AUR, Flathub and Snap at once, and browse Flathub's most installed page by page
- 2026-11-20  core: feat(migrations): give existing installs the Store's key, Super + Alt + S
- 2026-11-20  shell: feat(store): show popular apps with their icons, installable from Arch, the AUR, Flathub or Snap, and install the missing backends
- 2026-11-20  shell: feat(store): list the Market's catalog in the Store, with each item's state and its Install or Update
- 2026-11-20  core: feat(store): read the Market's catalog, checked against its sha256, and install its items at the commit they were approved at
- 2026-11-20  market: feat(market): add the guidelines, the Publish forms, the checks, the review workflow and the empty catalog
- 2026-11-20  shell: feat(store): open the Store in its own window, with plugins, themes, cursors, wallpaper packs and looks installed from git and checked first
- 2026-11-20  core: feat(store): update everything the Store installed at once, and open the Store with Super + Alt + S
- 2026-11-20  shell: feat(plugins): load plugins the Store installs from their plugin.json, with plugins rescan, reload and list over IPC
- 2026-11-20  shell: feat(docks): take a dock look over IPC, so a Store look can dress every dock
- 2026-11-20  core: feat(store): add aequalyn-store, which checks and installs plugins, themes, cursors, wallpaper packs and looks from git or a folder
- 2026-11-20  iso: feat(iso): pin Aequalyn FM on the live dock in place of Nautilus, keep the plugins' daemon scripts executable through mkarchiso's mode strip, and drop any stray webapps.lua from the assembled tree
- 2026-11-20  installer: feat(install): stamp every migration the ISO ships as done on a fresh install, and give the new user Aequalyn FM's full registration -- menu entry, folders, the open/save portal -- written by its own launcher
- 2026-11-20  core: feat(fm): pin Aequalyn FM in the default dock and register its menu entry at session start, so the app menu and the dock find it on fresh installs and the live ISO

### Bug fixes (4)

- 2026-11-20  shell: fix(store): point to the Market at Aequalyn/aequalyn-market
- 2026-11-20  core: fix(store): read the Market's catalog from Aequalyn/aequalyn-market
- 2026-11-20  shell: fix(fm): install the shipped icon along with the desktop entry, so --install on its own is everything the app menu and the dock need
- 2026-11-20  core: fix(hypr): stop shipping webapps.lua, which aequalyn-webapp generates per home; a committed one carried keybinds for apps the default set no longer has

## 0.0.41.2  ·  2026-11-20

3 commits, 2026-11-20.

### Bug fixes (3)

- 2026-11-20  core: fix(webapps): quote the dashboardicons candidates and catch HTTPException around the fetch, so a seed on python 3.14 never dies on a display name with a space, leaving web apps without launchers or icons
- 2026-11-20  core: fix(migrations): leave a shell that already has Clipscape and the new Settings app alone, so 20261117-2 cannot roll a newer tree back to its pinned revision
- 2026-11-20  core: fix(migrations): keep each user's generated webapps.lua when 20261118-1 replaces the hypr folder with the shipped defaults

## 0.0.41.1  ·  2026-11-20

1 commit, 2026-11-20.

### Bug fixes (1)

- 2026-11-20  shell: fix(bar): bring a region back to rest when it fits again, so its widgets never sit half outside it

## 0.0.41.0  ·  2026-11-20

3 commits, 2026-11-19 to 2026-11-20.

### Features (3)

- 2026-11-20  shell: feat(bar): run the window title along a side bar, and show a small live preview of the window on hover
- 2026-11-19  shell: feat(bar): let the bar sit on the left or the right too, with its regions running top to bottom and every widget stacked to fit
- 2026-11-19  shell: feat(bar): let the bar sit at the top or the bottom of the screen, with its shapes, panels, tray menus and docks following it

## 0.0.40.0  ·  2026-11-19

1 commit, 2026-11-19.

### Features (1)

- 2026-11-19  installer: Close button gated after Install is hit

## 0.0.39.1  ·  2026-11-19

5 commits, 2026-11-19.

### Bug fixes (5)

- 2026-11-19  shell: fix(fm): list the NoDisplay helpers like Disk Image Mounter in Open With, and keep Hidden entries out of it
- 2026-11-19  core: fix(install): leave the installer's desktop entry to the ISO alone, whose copy sits next to its icon, so the dock's Install Aequalyn launcher keeps its picture
- 2026-11-19  shell: fix(fm): take no window down from inside its own handler, drop daemon replies that outlive their window, guard the drag-picture grabs, and give tonal buttons a bgSelected
- 2026-11-19  iso: fix(iso): draw the installer's icon as the ae letters alone, large and centred, so they read at dock size
- 2026-11-19  installer: fix(installer): show the manual as a list of short blocks, so scrolling it no longer crashes the renderer

## 0.0.39.0  ·  2026-11-19

3 commits, 2026-11-19.

### Features (3)

- 2026-11-19  installer: feat(repair): offer four repairs, refresh the Arch Linux keyring, reinstall the kernel, reinstall the bootloader or open a shell, from the script and the installer's Repair page
- 2026-11-19  core: feat(plymouth): show only the mark when shutting down or restarting, with no loader ring or progress bar
- 2026-11-19  core: feat(migrations): bring installed systems the newer splash script, keeping their calibrated timing, and rebuild the initramfs

## 0.0.38.1  ·  2026-11-19

4 commits, 2026-11-19.

### Bug fixes (4)

- 2026-11-19  shell: fix(media,plume): drop their bar widgets' scroll actions and the settings for them
- 2026-11-19  shell: fix(bar): slide a full region with the mouse wheel anywhere over it, and let no widget take the wheel, so volume, brightness, workspaces and plume never change on scroll
- 2026-11-19  iso: fix(iso): check for free space before building, hard-link the offline repository, move the ISO instead of copying it and free mkarchiso's tree afterwards
- 2026-11-19  installer: fix(installer): keep the wallpaper the install set when first boot recolours the desktop

## 0.0.38.0  ·  2026-11-19

11 commits, 2026-11-19.

### Features (7)

- 2026-11-19  installer: feat(installer): open on a choice of install, repair or manual, turn light under a light theme, tick finished steps in the log and start on the ISO's bar
- 2026-11-19  shell: feat(menus): list command-line programs after the apps, in every view and every search
- 2026-11-19  pkgs: feat(pkgbuilds): add DDWriter, with its window named for its launcher and no password prompt when sudo needs none, and nudu from its GitHub release
- 2026-11-19  pkgs: feat(packages): ship mpvpaper, DDWriter and nudu prebuilt for the live ISO and every install made from it
- 2026-11-19  iso: feat(iso): name the boot entries Aequalyn and add a safe graphics entry that leaves the screen to the integrated GPU
- 2026-11-19  iso: feat(iso): install mpvpaper, DDWriter and nudu on the live system from a local repository
- 2026-11-19  installer: feat(installer): install mpvpaper, DDWriter and nudu from the ISO's offline repository on every install

### Bug fixes (4)

- 2026-11-19  shell: fix(menus): draw the selected app in its own row so the selection never goes stale after a search
- 2026-11-19  shell: fix(bar): keep widgets still under the mouse wheel, sliding a region only over the space between them
- 2026-11-19  core: fix(plymouth): lay the splash out again when the screen changes resolution during boot, so the mark stays centred
- 2026-11-19  installer: fix(installer): name the installer's window aequalyn-install so the dock shows its icon

## 0.0.37.0  ·  2026-11-19

3 commits, 2026-11-19.

### Features (3)

- 2026-11-19  iso: feat(iso): ship only the Aequalyn themes and start on the Islands bar and docks with the night wallpaper
- 2026-11-19  installer: feat(installer): start installs on the Aequalyn theme and its night wallpaper when the tree ships it
- 2026-11-19  themes: feat(themes): give Aequalyn and Aequalyn Day a teal outline gradient

## 0.0.36.1  ·  2026-11-19

1 commit, 2026-11-19.

### Bug fixes (1)

- 2026-11-19  shell: fix(settings): draw the Lock and sleep timeline sharp, its names never overlapping

## 0.0.36.0-1  ·  2026-11-19

1 commit, 2026-11-19.

### Small changes (1)

- 2026-11-19  installer: docs(readme): show the redesigned installer, screen by screen

## 0.0.36.0  ·  2026-11-19

1 commit, 2026-11-19.

### Features (1)

- 2026-11-19  installer: feat(installer): redesign it in the control center's style, every step in one panel that fits and scales with the screen

## 0.0.35.1  ·  2026-11-18

1 commit, 2026-11-18.

### Bug fixes (1)

- 2026-11-18  installer: fix(installer): remember the window size, scroll the finish page

## 0.0.35.0-1  ·  2026-11-18

1 commit, 2026-11-18.

### Small changes (1)

- 2026-11-18  installer: docs(readme): the flow, screen by screen

## 0.0.35.0  ·  2026-11-18

5 commits, 2026-11-18.

### Features (4)

- 2026-11-18  iso: feat(iso): give root the live password
- 2026-11-18  installer: feat(installer): staged finish flow, AI debug session and bigger buttons
- 2026-11-18  themes: feat(themes): add live loops of the Aequalyn name to Aequalyn and Aequalyn Day
- 2026-11-18  shell: feat(keybinds): add and delete keybinds, with a way back when Hyprland refuses

### Bug fixes (1)

- 2026-11-18  shell: fix(keybinds): put a swapped name/command right, and say what runs, first

## 0.0.34.1  ·  2026-11-18

1 commit, 2026-11-18.

### Bug fixes (1)

- 2026-11-18  shell: fix(fm): load the pdf preview on its own, so the file manager works without qt6-webengine

## 0.0.34.0-1  ·  2026-11-18

1 commit, 2026-11-18.

### Small changes (1)

- 2026-11-18  installer: docs(readme): the qt5 dialog hook the installer plants, and why

## 0.0.34.0  ·  2026-11-18

4 commits, 2026-11-18.

### Features (4)

- 2026-11-18  themes: feat(themes): add Aequalyn and Aequalyn Day, the mark or the name in the project's teal, with 4K stills and live loops
- 2026-11-18  themes: feat(artgen): add a brand scene, the Aequalyn mark or its name over soft light, ripples and ribbons
- 2026-11-18  installer: feat(install): plant the qt5 dialog hook on fresh installs
- 2026-11-18  core: feat(qt5): keep vlc's dialogs on the fm portal whenever it is installed; migration 20261118-3

## 0.0.33.1  ·  2026-11-18

7 commits, 2026-11-18.

### Bug fixes (6)

- 2026-11-18  shell: fix(fm): type an empty file by its name in a dialog's filters too
- 2026-11-18  shell: fix(fm): let a dialog's file-type filters match by any name a type answers to
- 2026-11-18  shell: fix(atelier): keep the picked theme's colours on the bar and docks, with no stray preview left behind
- 2026-11-18  iso: fix(iso): keep generated lockscreen configs out of the image; ship the migrations
- 2026-11-18  pkgs: fix(packages): install python-gobject for Aequalyn FM's file daemon
- 2026-11-18  core: fix(fm): make Aequalyn FM work on systems updated in place; migration 20261118-2

### Small changes (1)

- 2026-11-18  core: chore: ignore the lock-screen configs generated from the running wallpaper

## 0.0.33.0  ·  2026-11-18

13 commits, 2026-11-18.

### Features (11)

- 2026-11-18  shell: feat(keybinds): change every shortcut by pressing your own keys
- 2026-11-18  core: feat(hypr): split the config into sections and ship the split as the default
- 2026-11-18  core: feat(update): replace the hypr folder outright when installing it; migration 20261118-1 switches existing installs
- 2026-11-18  core: feat(fm): enable the Aequalyn FM plugin by default
- 2026-11-18  shell: feat(bar): let the widgets take the theme's colours in a pattern along the bar
- 2026-11-18  shell: feat(settings): choose the bar widgets' colours and their pattern on the Bar page
- 2026-11-18  shell: feat(calculator): add an engine that reads every sum into a tree and works it out, with its tests
- 2026-11-18  shell: feat(calculator): make it a graphing calculator with its keys, graphs, tables and lists
- 2026-11-18  shell: feat(fm): add Aequalyn FM file manager plugin
- 2026-11-18  themes: feat(themes): add Spectral by qempexe, the neon spectrum on near-black, with six 4K stills and two live loops
- 2026-11-18  shell: feat(theme): let a theme bring its own gradient, for window borders and the bar's and docks' theme colours

### Bug fixes (2)

- 2026-11-18  shell: fix(keyHints): read the keybinds from the split keybinds.lua too
- 2026-11-18  shell: perf(settings): switch pages at full frame rate, with no page laid out again or drawn while hidden

## 0.0.32.1  ·  2026-11-18

3 commits, 2026-11-18.

### Bug fixes (3)

- 2026-11-18  shell: fix(bar): take the mouse wheel in the media panel and quick panel chip rows with a MouseArea, which hears it
- 2026-11-18  shell: fix(atelier): move the picker's selection with the mouse wheel in the Carousel, Radial and Showcase layouts
- 2026-11-18  shell: fix(bar): slide a full bar region with the mouse wheel, except over widgets that use the wheel themselves

## 0.0.32.0  ·  2026-11-18

1 commit, 2026-11-18.

### Features (1)

- 2026-11-18  shell: feat(settings): group a section's rows in one box with hairlines between them

## 0.0.31.0-1  ·  2026-11-18

4 commits, 2026-11-18.

### Small changes (4)

- 2026-11-18  shell: style(settings): give chips, buttons, fields, notes and cards one look
- 2026-11-18  shell: style(settings): show sub page tabs as chips
- 2026-11-18  shell: refactor(settings): group loose rows on pages into sections
- 2026-11-18  shell: docs(keys): list the screenshot and recording shortcuts on Keyboard and mouse

## 0.0.31.0  ·  2026-11-18

1 commit, 2026-11-18.

### Features (1)

- 2026-11-18  core: feat(keys): bind screenshots to Print and Super + Ctrl + S, and recording to Super + Ctrl + R

## 0.0.30.1  ·  2026-11-18

2 commits, 2026-11-18.

### Bug fixes (2)

- 2026-11-18  core: fix(webapps): save every web app icon as PNG (or SVG), so the docks and the launcher find it
- 2026-11-18  core: fix(lock): show the wallpaper on the screen now and the theme's colours, redrawn on every wallpaper change, Classic included

## 0.0.30.0  ·  2026-11-18

6 commits, 2026-11-18.

### Features (5)

- 2026-11-18  shell: feat(emoji): list every emoji, 1906 from Unicode's list in its categories, made by tools/emoji-list.py
- 2026-11-18  shell: feat(pack): let the pack's panel show a row of chips to pick a part of its items by
- 2026-11-18  shell: feat(emoji): pick emoji by category, with Recent first; typing searches them all
- 2026-11-18  shell: feat(pack): let the pack's panel show its items as a grid of tiles, moved through with the arrows
- 2026-11-18  shell: feat(emoji): show the emoji as a grid, the one you are on named under it

### Bug fixes (1)

- 2026-11-18  shell: fix(emoji): show most of the emoji at once, fourteen across, with a scroll bar when more wait below

## 0.0.29.0-1  ·  2026-11-18

4 commits, 2026-11-18.

### Small changes (4)

- 2026-11-18  shell: refactor(control center): keep the clock under System
- 2026-11-18  shell: refactor(control center): call the SDDM page the Login screen, apart from the lock you see while signed in
- 2026-11-18  shell: refactor(control center): group the pages by what they change: a Devices category, the clock with the bar, plugins under System
- 2026-11-18  shell: docs(plugins): put a plugin's page in a category and rebuild the search index after changing it

## 0.0.29.0  ·  2026-11-18

4 commits, 2026-11-18.

### Features (4)

- 2026-11-18  shell: feat(control center): index every titled setting on the pages, with tools/cc-index.py, for the search
- 2026-11-18  shell: feat(control center): group the pages into six categories, and search the indexed settings first
- 2026-11-18  shell: feat(control center): let a page scroll to a setting and outline it, opening the fold it is in
- 2026-11-18  shell: feat(control center): two-level navigation and a command-first search that changes settings in place

## 0.0.28.1  ·  2026-11-18

1 commit, 2026-11-18.

### Bug fixes (1)

- 2026-11-18  shell: fix(docks): give the docks the shell's theme, so they wear its colours and follow every theme change

## 0.0.28.0  ·  2026-11-18

37 commits, 2026-11-17 to 2026-11-18.

### Features (28)

- 2026-11-18  themes: feat(wallpapers): add ten wallpapers of their own, eight 4K stills and two live loops
- 2026-11-18  themes: feat(themes): add Metro, a city skyline in two colours, dark and light, with 4K stills and a live loop
- 2026-11-18  themes: feat(themes): add Flux, flowing ribbons in four colours, dark and light, with 4K stills and a live loop
- 2026-11-18  themes: feat(themes): add Cosmos, deep space in four colours, dark and light, with 4K stills and a live loop
- 2026-11-18  themes: feat(themes): add Canopy, a misty pine forest in two colours, dark and light, with 4K stills and a live loop
- 2026-11-18  themes: feat(themes): add Abyss, the open sea in two colours, dark and light, with 4K stills and a live loop
- 2026-11-18  themes: feat(themes): add Summit, mountain ridges in one colour, dark and light, with 4K stills and a live loop
- 2026-11-18  themes: feat(themes): add Dune, desert dunes in three colours, dark and light, with 4K stills and a live loop
- 2026-11-18  themes: feat(themes): add Polar, the northern lights in three colours, dark and light, with 4K stills and a live loop
- 2026-11-18  themes: feat(tools): add artgen, which draws themes and wallpapers from one to four colours
- 2026-11-18  core: feat(wallpaper): install and list the wallpapers that come on their own, apart from any theme
- 2026-11-18  shell: feat(media): add ten visualizers: ridges, lissajous, VU needles, strings, bounce, barcode, sonar, tunnel, spiral and polar
- 2026-11-18  shell: feat(media): add six colour modes: sunset, ocean, aurora, chromatic, fire and synthwave
- 2026-11-18  shell: feat(media): show each visualizer and colour in Media's quick panel as a moving preview of itself
- 2026-11-18  shell: feat(bar): add chips to the quick panel parts, drawn like the Applications menu's categories
- 2026-11-18  shell: feat(media): choose the visualizer, its colours and the cover's place, shape and turning in Media's quick panel, its cover drawn live
- 2026-11-17  shell: feat(clipscape): add a quick panel to its bar button, with the last clips, pausing and clearing
- 2026-11-17  shell: feat(lock): offer eight more lock screen designs on Lock and sleep
- 2026-11-17  core: feat(lock): add eight more lock screen designs: binary, words, day, calendar, weather, quote, avatar and battery
- 2026-11-17  shell: feat(bar): draw the calendar as a quick panel, for the clock and the calendar widgets
- 2026-11-17  shell: feat(bar): replace the Wi-Fi and Bluetooth popups with quick panels, a Wi-Fi password asked for right there
- 2026-11-17  shell: feat(bar): give the battery, volume and brightness widgets quick panels
- 2026-11-17  shell: feat(bar): give the CPU and temperature widgets a System quick panel with what uses the most
- 2026-11-17  shell: feat(bar): give the screenshot and recording widgets a Capture quick panel
- 2026-11-17  shell: feat(media): show the player's logo when a song has no cover, and cut round covers with a mask so it turns too
- 2026-11-17  shell: feat(bar): put a plugin's widget on the bar when the plugin is turned on
- 2026-11-17  shell: feat(lock): offer ten more lock screen designs on Lock and sleep
- 2026-11-17  core: feat(lock): add ten more lock screen designs: terminal, neon, poster, orbit, dashboard, zen, vertical, duo, card and now playing

### Bug fixes (6)

- 2026-11-18  core: fix(wallpaper): show a live wallpaper's still frame when mpvpaper isn't installed, instead of failing
- 2026-11-18  shell: fix(media): make Spiral an endless spiral that turns without ever jumping
- 2026-11-17  shell: fix(media): hide the seek bar for live streams, whose length is endless
- 2026-11-17  shell: fix(media): make covers with ImageMagick where libvips isn't installed
- 2026-11-17  core: fix(lock): show the song's cover, title and artist on Now playing and Dashboard, escaped so any title shows
- 2026-11-17  shell: fix(bar): open quick panels from a key or a command too, without taking the keyboard

### Small changes (3)

- 2026-11-18  themes: docs: show the drawn themes and the wallpapers of their own, and how artgen makes them
- 2026-11-18  shell: style(clipscape): draw the Super + Ctrl + V picker like the Applications menu: its backdrop, frame, rows, count and key chips
- 2026-11-17  shell: style(clipscape): give the picker the Applications menu's heading, search line, chips and chosen row

## 0.0.27.1-1  ·  2026-11-17

4 commits, 2026-11-17.

### Small changes (4)

- 2026-11-17  shell: refactor(plugins): remove the AI helpers from the built-in pack
- 2026-11-17  shell: style(pack): draw the pack's panels like the Applications menu
- 2026-11-17  shell: style(bar): draw the quick panels like the Applications menu
- 2026-11-17  shell: style(panels): give Default apps and the power menu the Applications menu's frame and heading

## 0.0.27.1  ·  2026-11-17

1 commit, 2026-11-17.

### Bug fixes (1)

- 2026-11-17  shell: fix(scroll): follow the way the wheel or touchpad moved, sideways included, one step per swipe

## 0.0.27.0  ·  2026-11-17

2 commits, 2026-11-17.

### Features (2)

- 2026-11-17  shell: feat(lock): choose how the screen looks while locked, from ten designs in your theme's colours
- 2026-11-17  core: feat(lock): add ten minimal lock screen designs and aequalyn-lockscreen to draw them in the theme's colours

## 0.0.26.0-1  ·  2026-11-17

1 commit, 2026-11-17.

### Small changes (1)

- 2026-11-17  core: chore(keys): remove the AI helpers' key bindings

## 0.0.26.0  ·  2026-11-17

36 commits, 2026-11-17.

### Features (31)

- 2026-11-17  shell: feat(power): add a quick panel to the power button, with sleep, restart and shut down asking twice, and the power profile
- 2026-11-17  shell: feat(atelier): add a quick panel to the Themes and Layouts buttons, on the right click unless you choose another
- 2026-11-17  shell: feat(bar): leave a plugin's widget off the bar while the plugin is off
- 2026-11-17  shell: feat(bar): let you choose which click opens each widget's quick panel, on the Bar page
- 2026-11-17  shell: feat(plume): add a quick panel to the cursor button, with effects, finding the pointer and looks
- 2026-11-17  shell: feat(altscape): add a quick panel to the window switcher button, with its twelve layouts
- 2026-11-17  shell: feat(keep awake): add a quick panel to its button, with keeping awake for a while and locking
- 2026-11-17  shell: feat(apps): add a quick panel to the apps button, with every way to find and open an app
- 2026-11-17  shell: feat(media): open a quick panel on the media widget's right click, with the song, seek, buttons, volume, players and looks
- 2026-11-17  shell: feat(timer): add a quick panel on the timer widget's right click, with pause, more minutes and new timers
- 2026-11-17  shell: feat(focus): add a quick panel on the focus widget's right click, with the time left, more time and new lengths
- 2026-11-17  shell: feat(weather): add a quick panel on the weather widget's right click, with now, the next days and a refresh
- 2026-11-17  shell: feat(network speed): add a quick panel on the widget's click, with in and out, the last minute and totals
- 2026-11-17  core: feat(keys): bind the built-in pack's plugins, each key doing something only while its plugin is on
- 2026-11-17  shell: feat(control center): add the Everyday tools page for the built-in pack's settings
- 2026-11-17  shell: feat(pack): add the AI helpers: ask, command, clipboard and tidy, each asking the AI agent you have installed
- 2026-11-17  shell: feat(pack): add Night light, Battery guard, Break reminder and Disk watch
- 2026-11-17  shell: feat(pack): add Weather and Network speed, with their bar widgets
- 2026-11-17  shell: feat(pack): add Screen text, Timer and Focus, with the timer and focus bar widgets
- 2026-11-17  shell: feat(pack): add Key hints, Command palette and System monitor
- 2026-11-17  shell: feat(pack): add Calculator, Color picker, Emoji and Quick notes
- 2026-11-17  shell: feat(plugins): add the kit the built-in pack shares: a keyboard-first panel, settings, commands and an AI agent asker
- 2026-11-17  shell: feat(plugins): load and drop each plugin at once when it is switched, and switch them with qs ipc call aequalyn plugin
- 2026-11-17  shell: feat(control center): show plugins as cards grouped by where they live, with their keys, page and switch
- 2026-11-17  shell: feat(control center): open every plugin's page with the same strip and show plugin settings at one size
- 2026-11-17  shell: feat(docks): make the first dock primary, where open apps that aren't pinned show, or nowhere if you choose
- 2026-11-17  shell: feat(media): add Media, what is playing on the bar with a live visualizer, plate and looks, set on its own control center page
- 2026-11-17  core: feat(migrations): deliver Clipscape, Settings app and clipboard.lua
- 2026-11-17  shell: feat: move Clipscape settings into the Settings app and simplify the bar button
- 2026-11-17  core: feat: browser theme policy helper and Clipscape integration
- 2026-11-17  shell: feat: port Clipscape clipboard, browser theme sync and Clipboard settings page

### Bug fixes (1)

- 2026-11-17  core: fix: remove passwordless sudo from browser theme helper

### Small changes (4)

- 2026-11-17  shell: refactor(bar): share the quick panel's parts so bar widgets can open quick panels of their own
- 2026-11-17  shell: docs(plugins): set out the quick panel a bar widget opens on its right click
- 2026-11-17  shell: refactor(plugins): keep the built-in pack in Plugins, marked built in, its settings shown when one is opened
- 2026-11-17  shell: docs(plugins): set out the standard plugins follow, from the folder to the control center page

## 0.0.25.2  ·  2026-11-17

4 commits, 2026-11-17.

### Bug fixes (4)

- 2026-11-17  iso: Fix clipboard after plugin modularity
- 2026-11-17  core: Fix clipboard after plugin modularity
- 2026-11-17  shell: Fix clipboard after plugin modularity
- 2026-11-17  shell: fix(docks): keep the add-app and context popups open

## 0.0.25.1  ·  2026-11-16

1 commit, 2026-11-16.

### Bug fixes (1)

- 2026-11-16  shell: fix(bar): remove duplicate calendar button and dismiss popups outside

## 0.0.25.0  ·  2026-11-16

1 commit, 2026-11-16.

### Features (1)

- 2026-11-16  core: feat(migrations): backfill persistent workspace slots on existing installs

## 0.0.24.2  ·  2026-11-16

4 commits, 2026-11-16.

### Bug fixes (4)

- 2026-11-16  shell: fix(workspaces): show occupied workspaces beyond the configured slot count
- 2026-11-16  core: fix(workspaces): reserve persistent per-monitor workspace slots
- 2026-11-16  shell: fix(workspaces): number bar pills by per-monitor workspace position
- 2026-11-16  shell: fix(launcher): handle escape and deduplicate apps

## 0.0.24.1  ·  2026-11-16

23 commits, 2026-11-16.

### Bug fixes (23)

- 2026-11-16  shell: fix(picker): bind card previews to their collection
- 2026-11-16  core: fix(workspaces): focus empty numbered workspaces
- 2026-11-16  shell: fix(workspaces): open empty numbered slots
- 2026-11-16  shell: fix(picker): share preview shapes across modes
- 2026-11-16  core: fix(branding): render the Aequalyn mark in Fastfetch
- 2026-11-16  shell: fix(picker): keep shaped preview cards visible
- 2026-11-16  core: fix(install): deploy the Aequalyn Fastfetch profile
- 2026-11-16  shell: fix(picker): apply card shapes across layouts
- 2026-11-16  shell: fix(settings): use mise for Node dependent agents
- 2026-11-16  core: fix(ai): run npm agents through mise Node LTS
- 2026-11-16  shell: fix(settings): add Antigravity CLI setup
- 2026-11-16  core: fix(ai): replace Gemini CLI with Antigravity CLI
- 2026-11-16  shell: fix(launcher): navigate categories with arrow keys
- 2026-11-16  core: fix(branding): add Aequalyn fastfetch profile
- 2026-11-16  core: fix(settings): ship clock and date preferences
- 2026-11-16  shell: fix(clock): customize date and calendar actions
- 2026-11-16  core: fix(settings): enable calendar bar widget by default
- 2026-11-16  shell: fix(bar): add configurable calendar widget
- 2026-11-16  shell: fix(settings): use bar mark in control center
- 2026-11-16  shell: fix(panel): close quick panel on outside click
- 2026-11-16  core: fix(settings): ship workspace bar defaults
- 2026-11-16  shell: fix(bar): configure workspace count and labels
- 2026-11-16  core: fix(install): live launcher uses the aequalyn-install icon

## 0.0.24.0  ·  2026-11-16

4 commits, 2026-11-16.

### Features (3)

- 2026-11-16  core: feat(update): run migrations/ on update
- 2026-11-16  installer: feat(install): carry top-bar layout in install.toml [aequalyn]
- 2026-11-16  core: feat(config): ship custom top-bar layout in default settings.json

### Bug fixes (1)

- 2026-11-16  installer: fix(install): retire first-boot config after it runs

## 0.0.23.0-1  ·  2026-11-16

1 commit, 2026-11-16.

### Small changes (1)

- 2026-11-16  iso: docs(iso): document the live user password and fixed display scale

## 0.0.23.0  ·  2026-11-16

1 commit, 2026-11-16.

### Features (1)

- 2026-11-16  iso: feat(iso): set the live user password to 'live'

## 0.0.22.2  ·  2026-11-16

4 commits, 2026-11-16.

### Bug fixes (4)

- 2026-11-16  core: fix(display): use a fixed scale of 1 instead of auto-detection
- 2026-11-16  core: fix(session): serialize shell launch to prevent two QuickShell instances
- 2026-11-16  shell: Fix SDDM lockscreen theme apply flow
- 2026-11-16  installer: fix(install): honour fullwipe and never chainload another disk's Windows EFI

## 0.0.22.1  ·  2026-11-15

9 commits, 2026-11-15.

### Bug fixes (9)

- 2026-11-15  pkgs: fix(packages): ship polkit-gnome instead of hyprpolkitagent
- 2026-11-15  installer: fix(install): enable sddm in the target chroot
- 2026-11-15  shell: fix(settings): use sudo askpass for privileged SDDM actions
- 2026-11-15  core: fix(session): prefer polkit-gnome over crashing hyprpolkitagent
- 2026-11-15  installer: fix(install): start the splash bar with the splash on unencrypted installs
- 2026-11-15  iso: fix(iso): keep the bundled offline repo across the profile rebuild
- 2026-11-15  iso: fix(iso): rebuild the profile on every run
- 2026-11-15  installer: fix(install): actually install the Plymouth theme and calibrated splash
- 2026-11-15  iso: fix(iso): drop obsolete hyprland portals overlay

## 0.0.22.0  ·  2026-11-15

26 commits, 2026-11-15.

### Features (23)

- 2026-11-15  iso: feat(iso): boot the live medium with the Aequalyn Plymouth theme
- 2026-11-15  core: feat(plymouth): add a live-media switch for the boot bar
- 2026-11-15  core: feat(plymouth): install the calibration helper on migration
- 2026-11-15  core: feat(plymouth): keep the boot bar moving on slower machines
- 2026-11-15  core: feat(ai): add coding agents and default tool selection
- 2026-11-15  shell: feat(shell): add default apps chooser launcher
- 2026-11-15  core: feat(plymouth): sync progress bar to measured boot time after unlock
- 2026-11-15  core: feat(plymouth): slower spinner/progress, password field under logo, red highlight on failure
- 2026-11-15  shell: feat(launcher): add categorized programs menu
- 2026-11-15  core: feat(launcher): bind Super+Space to programs menu
- 2026-11-15  core: feat(plymouth): add Aequalyn Plymouth theme + migration 20261509-1
- 2026-11-15  shell: feat(settings): add Apply button under each lock screen thumbnail
- 2026-11-15  installer: feat(installer): enable gnome-keyring for all users
- 2026-11-15  core: feat(hypr): start gnome-keyring on session start (autologin support)
- 2026-11-15  shell: feat(settings): show Lock Screens if marker OR extra themes present
- 2026-11-15  iso: feat(iso): ship aequalyn-ai-tool
- 2026-11-15  installer: feat(installer): ship aequalyn-ai-tool in /usr/local/bin
- 2026-11-15  core: feat(migration): add 20261509.sh (updater fix, SDDM, default theme, optional lockscreens)
- 2026-11-15  shell: feat(settings): add AI tools management page
- 2026-11-15  core: feat(ai): add per-user coding agent manager
- 2026-11-15  pkgs: feat(packages): add npm and uv to developer profile
- 2026-11-15  iso: feat(iso): add preview thumbnails for all SDDM themes
- 2026-11-15  lockscreens: feat: add generated preview thumbnails for all themes

### Bug fixes (3)

- 2026-11-15  core: fix(plymouth): make the migration safe to run non-interactively
- 2026-11-15  iso: fix(portal): add gnome-keyring Secret interface for gh/browser auth
- 2026-11-15  shell: fix(settings): detach pkexec auth dialog so it isn't hidden behind Settings

## 0.0.21.1  ·  2026-11-15

3 commits, 2026-11-15.

### Bug fixes (3)

- 2026-11-15  iso: fix(iso): write non-empty lockscreens marker in updater
- 2026-11-15  core: fix(update): write non-empty lockscreens marker
- 2026-11-15  core: fix(sddm): write non-empty marker in install command

## 0.0.21.0  ·  2026-11-15

3 commits, 2026-11-15.

### Features (3)

- 2026-11-15  iso: feat(iso): ship updated aequalyn-sddm with install command
- 2026-11-15  shell: feat(settings): conditional Lock Screens page + install button in About
- 2026-11-15  core: feat(sddm): add 'install' command to download lock-screen pack

## 0.0.20.1  ·  2026-11-15

4 commits, 2026-11-15.

### Bug fixes (4)

- 2026-11-15  iso: fix(iso): update Aequalyn SDDM theme
- 2026-11-15  lockscreens: fix(aequalyn): populate username via binding + countChanged fallback
- 2026-11-15  iso: fix(iso): update Aequalyn SDDM theme
- 2026-11-15  lockscreens: fix(aequalyn): remove placeholderText, guard config/model access

## 0.0.20.0  ·  2026-11-15

14 commits, 2026-11-15.

### Features (13)

- 2026-11-15  lockscreens: feat: add default Aequalyn SDDM theme (branded)
- 2026-11-15  iso: feat(iso): ship Aequalyn as default SDDM theme
- 2026-11-15  installer: feat(installer): set Aequalyn as default SDDM theme
- 2026-11-15  iso: feat(iso): sync optional lock screens in updater
- 2026-11-15  installer: feat(installer): optional SDDM lock screens with marker
- 2026-11-15  shell: feat(settings): hide Lock Screens page unless lock screens installed
- 2026-11-15  core: feat(update): sync optional SDDM lock screens when opted in
- 2026-11-15  lockscreens: Initial commit: curated SDDM lock screen themes for Aequalyn
- 2026-11-15  iso: feat(iso): bundle SDDM themes/fonts, aequalyn-sddm, and installer fixes
- 2026-11-15  pkgs: feat(packages): add qt6-virtualkeyboard for SDDM themes
- 2026-11-15  installer: feat(installer): copy SDDM themes/fonts and aequalyn-sddm to target
- 2026-11-15  shell: feat(settings): add Lock Screens page for SDDM themes, autologin, preview
- 2026-11-15  core: feat(sddm): add aequalyn-sddm helper for theme/autologin/preview

### Small changes (1)

- 2026-11-15  lockscreens: refactor: rename theme folders to clean installed names; add credits README

## 0.0.19.1  ·  2026-11-15

2 commits, 2026-11-15.

### Bug fixes (2)

- 2026-11-15  core: fix(shell): add a command to restart QuickShell
- 2026-11-15  shell: fix(bar): use the active theme accent for the launcher mark

## 0.0.19.0-1  ·  2026-11-15

1 commit, 2026-11-15.

### Small changes (1)

- 2026-11-15  shell: docs(launcher): mention Super + Space next to Super + D

## 0.0.19.0  ·  2026-11-15

11 commits, 2026-11-15.

### Features (9)

- 2026-11-15  shell: feat(webapps): pick a category when adding a web app, filter by category and manage categories in the control center
- 2026-11-15  core: feat(keys): open Applications with Super + Space, as Super + D
- 2026-11-15  core: feat(webapp): put web apps in categories of your own, which can be added, renamed and removed
- 2026-11-15  shell: feat(altscape): add the Alt + Tab window switcher with twelve layouts, as a plugin with a native Window switcher page and a bar button
- 2026-11-15  shell: feat(plume): add Plume, your own cursor with trails and halos, as a plugin with a Cursor page and a bar button
- 2026-11-15  core: feat(themes): add set --no-background to apply a theme's colours and keep the wallpaper
- 2026-11-15  shell: feat(theme): bring back wallpaper colours, and let you choose whether colours follow the wallpaper and whether a theme brings its wallpapers
- 2026-11-15  shell: feat(atelier): bring back the picker types and the Theme picker page, with Slices first and its own shape, place and size for each picker
- 2026-11-15  shell: feat(shell): blur the desktop behind full-screen panels in eight styles, with strength, darkness and a theme or neutral colour

### Bug fixes (1)

- 2026-11-15  core: fix(hypr): let the full-screen panels open and close without Hyprland's fade, which showed the desktop sharp under them

### Small changes (1)

- 2026-11-15  shell: refactor(plume): drop the About tab and logo from the Cursor page

## 0.0.18.1  ·  2026-11-15

1 commit, 2026-11-15.

### Bug fixes (1)

- 2026-11-15  shell: fix(atelier): show the slices only once their pictures have loaded, so they no longer flash empty or slide in

## 0.0.18.0  ·  2026-11-15

5 commits, 2026-11-15.

### Features (4)

- 2026-11-15  core: feat(theme): start fresh installs on the Basalt theme, not on wallpaper colours
- 2026-11-15  shell: feat(atelier): pick themes and wallpapers from slanted slices, the chosen one large in the middle
- 2026-11-15  shell: feat(atelier): themes bring their own wallpapers, and a wallpaper keeps the theme's colours
- 2026-11-15  shell: feat(theme): colours come only from themes; remove wallpaper colours and the themes without wallpapers

### Small changes (1)

- 2026-11-15  shell: refactor(atelier): remove the other picker types and the Theme picker page

## 0.0.17.1  ·  2026-11-15

2 commits, 2026-11-15.

### Bug fixes (2)

- 2026-11-15  shell: fix(bar): draw a picture of the bar when it is shown, also one made while hidden
- 2026-11-15  shell: perf(settings): make each tab when first opened and keep pages with pictures, so they open at once

## 0.0.17.0-1  ·  2026-11-14

1 commit, 2026-11-14.

### Small changes (1)

- 2026-11-14  shell: style(atelier): set the look panes in the control center's style

## 0.0.17.0  ·  2026-11-14

8 commits, 2026-11-14.

### Features (8)

- 2026-11-14  shell: feat(settings): pin a live picture under a page's title while its choices scroll
- 2026-11-14  shell: feat(settings): split the Bar and Dock pages into tabs under a live picture of the desktop
- 2026-11-14  shell: feat(settings): pin the live pictures on the Wallpaper, Theme and Window look pages
- 2026-11-14  shell: feat(atelier): show the real theme picker on its page, and pick its type, shape and place from pictures
- 2026-11-14  shell: feat(settings): show when the screen turns off, locks and sleeps on a timeline
- 2026-11-14  core: feat(keys): open Arranging windows and wallpaper rotation in the control center
- 2026-11-14  shell: feat(settings): open a control center page on a given sub page, and by Atelier's tab names
- 2026-11-14  shell: feat(atelier): choose the picker's type on the Theme picker page, and switch it with Ctrl+1..7

## 0.0.16.1-1  ·  2026-11-14

3 commits, 2026-11-14.

### Small changes (3)

- 2026-11-14  shell: refactor(atelier): open control center pages instead of Atelier's own window
- 2026-11-14  shell: refactor(settings): remove the old settings panel, the control center replaced it
- 2026-11-14  shell: chore(atelier): call it Themes and wallpapers where people see it

## 0.0.16.1  ·  2026-11-14

8 commits, 2026-11-14.

### Bug fixes (8)

- 2026-11-14  iso: fix(update): read the whole updater before running it, and swap commands in as new files
- 2026-11-14  installer: fix(update): read the whole updater before running it, and swap commands in as new files
- 2026-11-14  core: fix(session): add ~/.local/bin to PATH once, not again on every shell restart
- 2026-11-14  core: fix(update): read the whole updater before running it, and swap commands in as new files
- 2026-11-14  core: fix(install): keep the browser picked for web apps across updates
- 2026-11-14  installer: Make shell updates robust against local changes
- 2026-11-14  installer: Fix agent skill provisioning during install and update
- 2026-11-14  core: Fix agent skill provisioning into user home

## 0.0.16.0  ·  2026-11-14

4 commits, 2026-11-14.

### Features (3)

- 2026-11-14  core: Add package install commands and sudo askpass helper
- 2026-11-14  shell: Add GUI package store page
- 2026-11-14  core: Add aequalyn-provision-user to push agent skills

### Small changes (1)

- 2026-11-14  shell: Add references to skill

## 0.0.15.1  ·  2026-11-14

3 commits, 2026-11-14.

### Bug fixes (1)

- 2026-11-14  shell: Fix workspace number display (use delegate index)

### Small changes (2)

- 2026-11-14  shell: Add agents/skills for Aequalyn shell
- 2026-11-14  shell: Clean up debug; per-monitor workspaces

## 0.0.15.0  ·  2026-11-14

37 commits, 2026-11-14.

### Features (24)

- 2026-11-14  shell: Show per-monitor workspace index in bar
- 2026-11-14  core: Per-monitor workspaces via m~ selectors and bar indexing
- 2026-11-14  shell: Show per-monitor workspace numbers in bar
- 2026-11-14  core: Per-monitor workspace blocks (omarchy-style)
- 2026-11-14  core: Move and follow workspace on same monitor
- 2026-11-14  core: Move windows to same-monitor workspace without following
- 2026-11-14  core: Use directional per-monitor swipe gestures
- 2026-11-14  core: Per-monitor workspaces and swipe navigation
- 2026-11-14  shell: Per-monitor active workspace indicators
- 2026-11-14  shell: Per-monitor workspace indicators
- 2026-11-14  shell: Show only active/non-empty workspaces
- 2026-11-14  core: Move windows to workspace without following; dynamic workspaces
- 2026-11-14  shell: Show all 10 workspace indicators per bar
- 2026-11-14  shell: Add toggle to show web apps in dock
- 2026-11-14  shell: Webapps: install missing browsers, dashboardicons note, launcher/dock icons for webapps
- 2026-11-14  pkgs: Add brave-origin-bin, microsoft-edge-stable-bin and vivaldi to package lists
- 2026-11-14  core: Add GitHub to default web apps; support brave-origin/edge/vivaldi/zen; dashboardicons; per-browser WM classes
- 2026-11-14  core: Add YouTube, WhatsApp and Gmail to default web apps
- 2026-11-14  installer: Wire Web apps into installer: seed toggle and browser default
- 2026-11-14  shell: Add Web apps page to Settings and document it in README
- 2026-11-14  core: Add Webapps support: aequalyn-webapp CLI, hyprland include, installer seeding
- 2026-11-14  pkgs: Add gnome-disk-utility and opencode to the desktop set
- 2026-11-14  shell: Settings: screenshot shortcuts also save a file
- 2026-11-14  core: Screenshots: save every capture to ~/Pictures/Screenshots

### Bug fixes (7)

- 2026-11-14  core: Use closure-captured per-monitor workspace for move
- 2026-11-14  core: Fix swipe dispatch via hyprctl eval
- 2026-11-14  core: Fix per-monitor swipe via live gesture
- 2026-11-14  shell: Use toplevels for workspace activity
- 2026-11-14  shell: Dock: resolve webapp icons from the user's local icon dirs
- 2026-11-14  iso: airootfs: populate the pacman keyring in the live image
- 2026-11-14  installer: Online installs: build the pacman keyring before pacstrap

### Small changes (6)

- 2026-11-14  core: Revert per-monitor workspace move experiments
- 2026-11-14  core: Revert swipe/workspace experiments to original behavior
- 2026-11-14  core: Tune 3-finger workspace swipe responsiveness
- 2026-11-14  installer: Mention GitHub in seeded web apps list
- 2026-11-14  installer: Update seeded web apps list in installer
- 2026-11-14  shell: Update web apps docs for new default apps

## 0.0.14.1  ·  2026-11-14

3 commits, 2026-11-14.

### Bug fixes (3)

- 2026-11-14  core: Fix kitty-open hijacking the default file manager
- 2026-11-14  installer: Installer: 2 GiB ESP, scrollable log, working reboot, less UI jank
- 2026-11-14  installer: Move Finish page inside StackLayout so it displays as step 6

## 0.0.14.0  ·  2026-11-14

4 commits, 2026-11-14.

### Features (3)

- 2026-11-14  iso: Launch GUI installer directly instead of inside kitty
- 2026-11-14  core: Launch GUI installer directly instead of inside kitty
- 2026-11-14  installer: Add --simulate mode for safe install testing

### Bug fixes (1)

- 2026-11-14  installer: Fix QML installer: close stdin to tee so apply runs; stream progress to Finish page

## 0.0.13.1  ·  2026-11-14

6 commits, 2026-11-14.

### Bug fixes (6)

- 2026-11-14  iso: fix(update): use the updater that keeps settings, updates itself and says where it stopped
- 2026-11-14  installer: fix(update): use the updater that keeps settings, updates itself and says where it stopped
- 2026-11-14  core: fix(update): ship the updater with Aequalyn so it updates itself, and stop with a clear message when a step fails
- 2026-11-14  core: fix(install): keep every setting you changed across updates, and save a copy of them first
- 2026-11-14  core: fix(install): bring the sample wallpaper only on a first install
- 2026-11-14  installer: Recover display env when run under plain sudo

## 0.0.13.0-1  ·  2026-11-14

1 commit, 2026-11-14.

### Small changes (1)

- 2026-11-14  iso: Update installer desktop entry for QML installer

## 0.0.13.0  ·  2026-11-14

13 commits, 2026-11-14.

### Features (13)

- 2026-11-14  installer: Convert installer to QML with interactive timezone globe
- 2026-11-14  shell: feat(bar): add a quick panel with tiles, brightness, volume and what is playing
- 2026-11-14  shell: feat(bar): open the quick panel from the gear, the control center on right click
- 2026-11-14  shell: feat(settings): add the control center window with a page for every setting
- 2026-11-14  shell: feat(settings): open the control center instead of the old settings panel
- 2026-11-14  shell: feat(settings): add the control center's shared controls and services
- 2026-11-14  shell: feat(atelier): switch for the theme and wallpaper switcher on the Panel tab
- 2026-11-14  shell: feat(atelier): open themes and wallpapers in a switcher over the blurred desktop
- 2026-11-14  shell: feat(atelier): make Showcase the default picker for themes and wallpapers
- 2026-11-14  shell: feat(atelier): Showcase settings on the Panel tab: position, size, shape and parts
- 2026-11-14  shell: feat(atelier): Showcase, a carousel picker with cards cut in the bar's end shapes
- 2026-11-14  shell: feat(atelier): let a queued wallpaper command run a step once it finishes
- 2026-11-14  shell: feat(atelier): favourites and recently used filters for themes and wallpapers

## 0.0.12.1  ·  2026-11-13

5 commits, 2026-11-13.

### Bug fixes (5)

- 2026-11-13  core: fix(install): copy the shell without its .git and swap it in only once the copy is complete
- 2026-11-13  core: fix(install): keep the colours generated from the wallpaper across updates
- 2026-11-13  shell: fix(settings): check both clones for updates and run the update in a terminal
- 2026-11-13  shell: Make Bluetooth connect robust: auto-pair/connect and recover stuck pairings
- 2026-11-13  shell: fix(bluetooth): connect a newly paired device once pairing finishes, and list remembered and nearby devices

## 0.0.12.0  ·  2026-11-13

11 commits, 2026-11-13.

### Features (8)

- 2026-11-13  shell: feat(bar): Bluetooth popup with remembered and nearby devices, like the Wi-Fi one
- 2026-11-13  shell: feat(bar): open the Bluetooth popup with qs ipc call bar bluetooth
- 2026-11-13  shell: Send notification when a default app is changed
- 2026-11-13  pkgs: Ship xdg-terminal-exec, xdg-utils and gtk3 for default apps
- 2026-11-13  shell: Add file manager to Default apps settings
- 2026-11-13  core: Add file manager support to default apps helper
- 2026-11-13  shell: Add Default apps section to Settings
- 2026-11-13  core: Add aequalyn-default-apps helper for Default apps settings

### Bug fixes (2)

- 2026-11-13  shell: Reload Hyprland when default terminal/browser/file manager changes
- 2026-11-13  core: Resolve default terminal/browser/file manager from XDG defaults in Hyprland keybinds

### Small changes (1)

- 2026-11-13  shell: Clean up debug logging in Default apps

## 0.0.11.0-1  ·  2026-11-13

6 commits, 2026-11-13.

### Small changes (6)

- 2026-11-13  pkgs: Replacing placeholders
- 2026-11-13  themes: Remove Omarchy reference from README
- 2026-11-13  iso: Remove Omarchy reference from iso make script
- 2026-11-13  shell: Remove Omarchy references from code and comments
- 2026-11-13  core: Remove Omarchy references from code and docs
- 2026-11-13  shell: Add license section to README

## 0.0.11.0  ·  2026-11-13

2 commits, 2026-11-13.

### Features (2)

- 2026-11-13  core: Switch default file manager to Nautilus; make install.sh preserve user Hyprland/wallpaper/theme by default
- 2026-11-13  core: Switch default file manager to nautilus; remove doannc2212 credit; add license section

## 0.0.10.0-1  ·  2026-11-13

6 commits, 2026-11-13.

### Small changes (6)

- 2026-11-13  themes: Add GPL-3.0 license
- 2026-11-13  iso: Add GPL-3.0 license
- 2026-11-13  installer: Add GPL-3.0 license
- 2026-11-13  pkgs: Add GPL-3.0 license
- 2026-11-13  shell: Add GPL-3.0 license
- 2026-11-13  core: Add GPL-3.0 license

## 0.0.10.0  ·  2026-11-13

17 commits, 2026-11-13.

### Features (13)

- 2026-11-13  core: feat(layouts): a click on a small window of a Focus layout makes it the main one
- 2026-11-13  shell: feat(atelier): swap flash switch on the Layouts tab
- 2026-11-13  core: feat(layouts): light up both windows of a swap, as in Tableau
- 2026-11-13  shell: feat(atelier): outline and other-windows choices on the Layouts tab
- 2026-11-13  core: feat(layouts): outline settings for windows on Aequalyn's layouts, as in Tableau
- 2026-11-13  shell: feat(atelier): resize step and layout notification switch on the Layouts tab
- 2026-11-13  core: feat(layouts): set the resize keys' step, and let the layout notification be turned off
- 2026-11-13  core: feat(layouts): add Tableau's layout keys: picker, swap and focus by position, Alt+Tab, resize steps
- 2026-11-13  shell: feat(monitors): add a brightness slider for built-in screens to the display manager
- 2026-11-13  shell: feat(monitors): open the display manager on the screen you're on
- 2026-11-13  shell: feat(bar): set region limits as a share of the bar so they match on every screen
- 2026-11-13  shell: feat(bar): give each region a fixed 600px before it scrolls by default
- 2026-11-13  shell: feat(bar): size each region by its widgets and scroll only past a width you can set

### Bug fixes (3)

- 2026-11-13  core: fix(update): keep Aequalyn's own layout modules current on update
- 2026-11-13  shell: fix(bar): start a full right region at its end after the bar loads
- 2026-11-13  shell: fix(bar): scroll full regions with the mouse wheel and keep where you scrolled to

### Small changes (1)

- 2026-11-13  shell: docs(settings): list the layout keys in the shortcuts

## 0.0.9.1  ·  2026-11-13

19 commits, 2026-11-13.

### Bug fixes (18)

- 2026-11-13  shell: fix(bar): draw no shapes for widgets scrolled out of their region
- 2026-11-13  shell: fix(bar): read the wifi network from the device state so it never shows disconnected while connected
- 2026-11-13  shell: fix(bar): never leave a widget drag stuck when its slot goes away or a popup takes the pointer
- 2026-11-13  shell: fix(bar): keep right and center widgets against their side instead of leaving a gap
- 2026-11-13  shell: fix(docks): stop the icon binding loop logged for every dock app at startup
- 2026-11-13  shell: fix(bar): hide an empty system tray and unknown widgets instead of leaving blank shapes
- 2026-11-13  shell: fix(bar): open the wifi and power profile popups only on the screen they were clicked on
- 2026-11-13  shell: fix(bar): show the bluetooth tooltip instead of clipping it at the bar's edge
- 2026-11-13  shell: fix(bar): show the window title right after the shell starts
- 2026-11-13  shell: fix(bar): keep island widgets clear of notched and slanted ends
- 2026-11-13  shell: fix(bar): give missing look settings their defaults instead of turning them off
- 2026-11-13  shell: fix(settings): write settings.json atomically so the watcher never reads it half-written
- 2026-11-13  shell: fix(bar): finish widget drags cleanly and drop them where the pointer is
- 2026-11-13  shell: fix(bar): hide the slot and shape of widgets with nothing to show
- 2026-11-13  shell: fix(bar): draw isles and pebbles again by letting the decor measure each widget slot
- 2026-11-13  shell: fix(docks): stop blurring the area around the dock
- 2026-11-13  shell: fix(docks): show app icons in the dock and app picker after installing new apps
- 2026-11-13  iso: fix(iso): disable PC-speaker beep in boot loaders

### Small changes (1)

- 2026-11-13  shell: refactor(bar): split the bar's widgets into one file each with shared regions and slots

## 0.0.9.0  ·  2026-11-13

2 commits, 2026-11-13.

### Features (2)

- 2026-11-13  installer: feat(install): add offline pacman keyring/db sync unit for offline installs
- 2026-11-13  shell: Add CPU power profile selector to battery icon

## 0.0.8.1  ·  2026-11-13

1 commit, 2026-11-13.

### Bug fixes (1)

- 2026-11-13  shell: Fix Atelier inheriting the shared theme as a plugin

## 0.0.8.0-1  ·  2026-11-13

1 commit, 2026-11-13.

### Small changes (1)

- 2026-11-13  shell: Use shared plugin registry and clean up settings

## 0.0.8.0  ·  2026-11-13

4 commits, 2026-11-13.

### Features (3)

- 2026-11-13  shell: Modularize shell into plugins and add settings updates section
- 2026-11-13  shell: Remove bar widget when dragged off the bar
- 2026-11-13  shell: Drag bar widgets between sections on the bar

### Bug fixes (1)

- 2026-11-13  shell: Add padding/spacing between bar widgets to avoid overlap

## 0.0.7.1  ·  2026-11-13

2 commits, 2026-11-13.

### Bug fixes (2)

- 2026-11-13  iso: Update aequalyn-update: preserve wallpaper/theme and live shell clone
- 2026-11-13  core: Preserve wallpaper and theme selection across updates

## 0.0.7.0-1  ·  2026-11-13

1 commit, 2026-11-13.

### Small changes (1)

- 2026-11-13  core: Ignore shell/ (own repository)

## 0.0.7.0  ·  2026-11-13

3 commits, 2026-11-13.

### Features (3)

- 2026-11-13  installer: Treat shell/ as a live git clone during update
- 2026-11-13  installer: Fetch latest aequalyn-shell during update
- 2026-11-13  installer: Restart the shell after update

## 0.0.6.1  ·  2026-11-13

5 commits, 2026-11-13.

### Bug fixes (5)

- 2026-11-13  shell: Ensure Bluetooth devices are remembered (trust/pair on connect)
- 2026-11-13  shell: Fix Top Bar plugin section overflow in settings arranger
- 2026-11-13  shell: Run screenshot via execDetached
- 2026-11-13  shell: Make screenshot button retriggerable
- 2026-11-13  shell: Fix Wi-Fi popup window reference and positioning

## 0.0.6.0  ·  2026-11-13

12 commits, 2026-11-13.

### Features (8)

- 2026-11-13  shell: Add Escape to dismiss Wi-Fi popup
- 2026-11-13  shell: Add Wi-Fi selector popup and settings tab
- 2026-11-13  installer: feat(aequalyn-update): skip .config/hypr when re-applying dotfiles
- 2026-11-13  core: feat(install): add --skip-hypr to preserve user's hyprland config on updates
- 2026-11-13  iso: feat(iso): include git in live ISO package set
- 2026-11-13  installer: feat(installer): make aequalyn-update work out of the box
- 2026-11-13  iso: feat(iso): ship aequalyn-update in /usr/local/bin
- 2026-11-13  installer: feat(installer): add aequalyn-update to pull + re-apply dotfiles

### Bug fixes (3)

- 2026-11-13  shell: Sync Wi-Fi popup visibility across screens
- 2026-11-13  shell: Fix Wi-Fi popup anchoring and dismiss
- 2026-11-13  installer: fix(aequalyn-update): force-reset untracked tree + sudo git on root-owned AQ_ROOT

### Small changes (1)

- 2026-11-13  core: docs: add Security.md with security concerns

## 0.0.5.1  ·  2026-11-13

3 commits, 2026-11-13.

### Bug fixes (3)

- 2026-11-13  installer: fix(install): 2 GB EFI/boot partition, editor choice, NextCloud hidden, SDDM autologin
- 2026-11-13  core: fix(install): do not leave aequalyn-install.desktop on installed targets (issue 1)
- 2026-11-13  installer: fix(apply): source aequalyn-detect --shell instead of parsing %q output

## 0.0.5.0  ·  2026-11-13

6 commits, 2026-11-13.

### Features (5)

- 2026-11-13  iso: feat(build): add sudo password wrapper for running the ISO build
- 2026-11-13  pkgs: feat: use nvidia-open-dkms for NVIDIA machines
- 2026-11-13  iso: feat(live): install NetworkManager on the ISO and start it at boot
- 2026-11-13  iso: feat(live): give the dock real app icons and an Install Aequalyn launcher
- 2026-11-13  iso: feat(live): boot through SDDM with one guarded Hyprland session

### Small changes (1)

- 2026-11-13  core: docs: describe the SDDM live boot flow

## 0.0.4.1  ·  2026-11-13

5 commits, 2026-11-13.

### Bug fixes (5)

- 2026-11-13  iso: fix(live): start the Aequalyn desktop once Hyprland is ready
- 2026-11-13  core: fix(session): make the QuickShell config start reliably
- 2026-11-13  installer: fix(limine): publish snapshots during install
- 2026-11-13  installer: fix(limine): let limine-entry-tool own the boot menu
- 2026-11-13  iso: fix: stop the yes pipe from failing the offline download

## 0.0.4.0  ·  2026-11-13

2 commits, 2026-11-13.

### Features (2)

- 2026-11-13  iso: feat: fall back to software rendering when the live desktop cannot start
- 2026-11-13  iso: feat: add aequalyn-live-update to refresh a live session from github

## 0.0.3.1  ·  2026-11-13

3 commits, 2026-11-13.

### Bug fixes (3)

- 2026-11-13  installer: fix: draw installer prompts on the terminal so gum cannot crash
- 2026-11-13  installer: fix: write os-release without the symlink loop that stopped setup
- 2026-11-13  installer: fix: always give limine a boot entry for the installed kernel

## 0.0.3.0  ·  2026-11-13

2 commits, 2026-11-13.

### Features (2)

- 2026-11-13  installer: feat: start the desktop on tty1 after login
- 2026-11-13  installer: feat: support legacy bios on full disk installs

## 0.0.2.2  ·  2026-11-13

1 commit, 2026-11-13.

### Bug fixes (1)

- 2026-11-13  installer: fix: report the failing line when an install breaks

## 0.0.2.1  ·  2026-11-12

4 commits, 2026-11-12.

### Bug fixes (4)

- 2026-11-12  iso: fix: make offline package download non-interactive
- 2026-11-12  installer: fix: improve installer robustness and unattended flow
- 2026-11-12  installer: fix: release the disk before wiping it for a full install
- 2026-11-12  iso: fix: leave DKMS modules out of the live ISO

## 0.0.2.0  ·  2026-11-12

36 commits, 2026-11-12.

### Features (28)

- 2026-11-12  pkgs: feat: add install profiles
- 2026-11-12  pkgs: feat: add prebuilt limine packages
- 2026-11-12  pkgs: feat: add desktop and AUR package lists
- 2026-11-12  pkgs: feat: add PKGBUILDs for core, shell and themes
- 2026-11-12  themes: feat: add Lumen, Basalt, Ember, Tidal, Meadow and Nocturne
- 2026-11-12  pkgs: feat: add base, hardware and offline package lists
- 2026-11-12  iso: feat: add live system configuration
- 2026-11-12  iso: feat: add live login, installer and repair launchers
- 2026-11-12  iso: feat: assemble the source tree from the Aequalyn repositories
- 2026-11-12  installer: feat: detect hardware
- 2026-11-12  installer: feat: add install.toml and the apply library
- 2026-11-12  installer: feat: add guided installer
- 2026-11-12  installer: feat: add repair tool
- 2026-11-12  shell: feat(style): add Aequalyn looks in five families and ensembles
- 2026-11-12  shell: feat(settings): add wallpaper, palette, atelier and bar look sections
- 2026-11-12  shell: feat(theme): add folder themes, live preview palette and theme IPC
- 2026-11-12  shell: feat(atelier): add controls, cards and palette mock
- 2026-11-12  shell: feat(atelier): add grid, carousel, filmstrip, radial, list and spotlight layouts
- 2026-11-12  shell: feat(atelier): add wallpaper service with tick and workspace follow
- 2026-11-12  shell: feat(atelier): add rotation and palette panes
- 2026-11-12  shell: feat(atelier): add layouts pane with per-workspace picker and Super+L cycle
- 2026-11-12  shell: feat(atelier): open as docked panel, pop-out window or full screen
- 2026-11-12  shell: feat(bar): paint shaped bars behind the widgets
- 2026-11-12  shell: feat(docks): add up to 16 docks styled with the bar or on their own
- 2026-11-12  shell: feat(atelier): add style tiles, stage and shared part editor
- 2026-11-12  shell: feat(atelier): add bar tab with shapes, looks and ensembles
- 2026-11-12  shell: feat(atelier): add docks tab
- 2026-11-12  shell: feat(atelier): add Atelier for themes, wallpapers, layouts, bar and docks

### Small changes (8)

- 2026-11-12  pkgs: docs: add README
- 2026-11-12  themes: docs: add README with theme format
- 2026-11-12  pkgs: chore: add gitignore
- 2026-11-12  iso: chore: add gitignore
- 2026-11-12  iso: docs: add README
- 2026-11-12  installer: chore: add gitignore
- 2026-11-12  installer: docs: add README
- 2026-11-12  shell: test(style): check every look, ensemble and bar shape

## 0.0.1.0-1  ·  2026-11-12

3 commits, 2026-11-12.

### Small changes (3)

- 2026-11-12  shell: docs: add README with Atelier, bar and docks screenshots
- 2026-11-12  github: docs: add organisation profile
- 2026-11-12  shell: chore: add gitignore

## 0.0.1.0  ·  2026-11-12

35 commits, 2026-11-12.

### Features (32)

- 2026-11-12  shell: feat(theme): add curated palettes and wallpaper colour generation
- 2026-11-12  shell: feat(bar): add clock and system info
- 2026-11-12  shell: feat(launcher): add app launcher
- 2026-11-12  shell: feat(notifications): add notification popups
- 2026-11-12  shell: feat(osd): add volume and brightness OSD
- 2026-11-12  shell: feat(clipboard): add clipboard history
- 2026-11-12  shell: feat(idle): add caffeine idle inhibitor
- 2026-11-12  shell: feat(bluetooth): add bluetooth service
- 2026-11-12  shell: feat(monitors): add display manager
- 2026-11-12  shell: feat(power): add power menu
- 2026-11-12  shell: feat(style): add the painter shared by the bar and docks
- 2026-11-12  core: feat(palette): generate colours for every app with matugen
- 2026-11-12  core: feat(config): add terminal, launcher, toolkit and btop configs
- 2026-11-12  core: feat(palette): apply and repaint the palette across apps
- 2026-11-12  core: feat(hypr): add look, colours, clipboard, idle and lock configs
- 2026-11-12  core: feat(hypr): apply settings, idle and screen power to Hyprland
- 2026-11-12  core: feat: add screenshot, screen recording and snapshot commands
- 2026-11-12  core: feat: add hardware detection, temperature and bluetooth audio
- 2026-11-12  core: feat(settings): export and import settings
- 2026-11-12  core: feat: add default wallpaper
- 2026-11-12  core: feat: add aequalyn-settings for jq access to settings.json
- 2026-11-12  core: feat: add aequalyn dispatcher command
- 2026-11-12  core: feat(themes): add folder themes with Omarchy colors.toml support
- 2026-11-12  core: feat(wallpaper): add rotation modes, transitions, live and painted wallpapers
- 2026-11-12  core: feat(theme): add scheme, contrast and auto light/dark to aequalyn-theme
- 2026-11-12  core: feat(session): restore wallpaper mode at login
- 2026-11-12  core: feat(config): add wallpaper, palette, atelier, layout and bar look settings and keybinds
- 2026-11-12  core: feat(layouts): add geometry for 33 window layouts
- 2026-11-12  core: feat(layouts): register layouts in Hyprland with promote, swap and resize
- 2026-11-12  core: feat(layouts): add layout catalogue for the picker
- 2026-11-12  core: feat(layouts): add aequalyn-layout for per-workspace layouts
- 2026-11-12  core: feat(install): resolve shell and themes from sibling repos or GitHub

### Small changes (3)

- 2026-11-12  core: chore: add gitignore and version
- 2026-11-12  core: docs: add notes on the Quickshell base
- 2026-11-12  core: test(layouts): check every layout for 1 to 12 windows

## 0.0.0.0-1  ·  2026-11-12

1 commit, 2026-11-12.

### Small changes (1)

- 2026-11-12  core: docs: document repositories, Atelier, wallpapers and layouts
