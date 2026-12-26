# Login screens

Aequalyn comes with ten login screens for SDDM, all its own and all in your theme's colours:

| Login screen | | |
| --- | --- | --- |
| **Aequalyn Main** | ![](https://raw.githubusercontent.com/Aequalyn/aequalyn/main/assets/sddm/aequalyn/screenshot.png) | The Aequalyn login screen: the name over rings that spread out, the horizon below. |
| **Aequalyn Aurora** | ![](https://raw.githubusercontent.com/Aequalyn/aequalyn/main/assets/sddm/aequalyn-aurora/screenshot.png) | Soft bands of colour drifting across the night; the name rises in letter by letter. |
| **Aequalyn Basalt** | ![](https://raw.githubusercontent.com/Aequalyn/aequalyn/main/assets/sddm/aequalyn-basalt/screenshot.png) | Quiet and flat: a large clock, the name in a corner, nothing moving. |
| **Aequalyn Dawn** | ![](https://raw.githubusercontent.com/Aequalyn/aequalyn/main/assets/sddm/aequalyn-dawn/screenshot.png) | Before sunrise: the name in one column on the left, rings and the horizon in the blue of early morning. |
| **Aequalyn Equinox** | ![](https://raw.githubusercontent.com/Aequalyn/aequalyn/main/assets/sddm/aequalyn-equinox/screenshot.png) | Night and day side by side: the time on one, the ae mark drawing itself in on the other. |
| **Aequalyn Lumen** | ![](https://raw.githubusercontent.com/Aequalyn/aequalyn/main/assets/sddm/aequalyn-lumen/screenshot.png) | Beams of light sweeping slowly; a halo spreading out from the ae mark. |
| **Aequalyn Mosaic** | ![](https://raw.githubusercontent.com/Aequalyn/aequalyn/main/assets/sddm/aequalyn-mosaic/screenshot.png) | A field of tiles with a wave of light running through it; the name rises in. |
| **Aequalyn Nocturne** | ![](https://raw.githubusercontent.com/Aequalyn/aequalyn/main/assets/sddm/aequalyn-nocturne/screenshot.png) | A night of stars that twinkle and drift; the ae mark draws itself in and breathes. |
| **Aequalyn Orbit** | ![](https://raw.githubusercontent.com/Aequalyn/aequalyn/main/assets/sddm/aequalyn-orbit/screenshot.png) | Dots circling the ae mark on tilted paths while it draws itself in. |
| **Aequalyn Tide** | ![](https://raw.githubusercontent.com/Aequalyn/aequalyn/main/assets/sddm/aequalyn-tide/screenshot.png) | Deep teal: the ae mark draws itself in over rings, the horizon's waves drift. |

Choose one in the Control Center, Look → Login screen: a click on one shows it for ten seconds,
**Apply** makes it yours. `Super + Ctrl + G` is the quick way, and `aequalyn-sddm` the one for a
terminal:

```sh
aequalyn-sddm list                     # what is installed
aequalyn-sddm preview aequalyn-orbit   # in a window, without logging out
aequalyn-sddm apply aequalyn-orbit
aequalyn-sddm palette off              # their own colours instead of your theme's
```

**SDDM autologin**, on the same page, skips the login screen and starts your session at once.

They are in `assets/sddm`, drawn by one `Main.qml` with a `theme.conf` each, and every update
brings them up to date. One of your own goes into `/usr/share/sddm/themes/<name>`: the page lists
it too, and updates leave it alone. A look from the Market can bring one as well.

Before 0.1.0.0 Aequalyn also installed some fifty login screens made by others. An update takes
them away, except the one in use. They live on with their authors:
[qylock](https://github.com/Darkkal44/qylock), [Echo, Glyph and Pixie](https://github.com/xCaptaiN09),
[Hypr](https://github.com/adior_enigmac), [ZenMatrix](https://github.com/OminduD/sddm-themes),
[Slice](https://github.com/RadRussianRus/sddm-slice) and
[Abstract Dark](https://github.com/3ximus/abstract-dark-sddm-theme).
