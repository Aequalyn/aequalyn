# Starting fast

A start has four phases, and Aequalyn has a target for each:

| Phase | What happens | Target |
| --- | --- | --- |
| firmware | the computer's own BIOS or UEFI, before anything of Aequalyn | 5 s |
| loader | Limine: its menu, and reading the kernel and the boot image | 5 s |
| kernel | the kernel and the boot image, until the root disk is there | 5 s |
| userspace | services, the login screen | 5 s |
| **total** | | **20 s** |

```sh
aequalyn-boot status                    # the last starts, phase by phase, against the targets
aequalyn-boot tune --dry-run            # what would change on this computer, and why
sudo aequalyn-boot tune                 # change it
sudo aequalyn-boot tune --late-gpu      # and load the AMD or Intel driver beside the rest
sudo aequalyn-boot undo                 # put back what tune changed
```

`aequalyn-update` says so when a start took longer than its target and something can be done
about it. It never changes how an existing computer boots by itself: that is `tune`.

## What tune does

Only where it applies:

- **The boot image keeps one graphics driver**, that of the GPU the screens hang on. On a
  laptop with two GPUs, NVIDIA's firmware alone was some 200 MB that the boot loader read at
  every start; its driver now loads right after the root disk is there. nouveau stays out when
  NVIDIA's own driver is in use.
- **The boot menu waits 1 second** instead of 3 or 5, unless there is another system to choose.
  A wait you set yourself stays.
- **The login screen does not wait for the network.**
- **The library cache is not made twice**: pacman has just made it, so the first start after an
  update need not (a pacman hook, which runs `aequalyn-boot refresh`).

New installs get this from the installer. A new image is built beside the one in use and
compared with it first: if a disk, filesystem, keyboard or encryption driver is missing from
it, nothing is changed. The originals are kept in `/var/lib/aequalyn/boot`.

## --late-gpu

Loading amdgpu takes the kernel some 3 seconds, and in the boot image everything waits for it.
With `--late-gpu` it loads beside the rest of the start: the splash shows on the firmware's own
picture meanwhile, and the login screen waits for the driver, 10 seconds at most. It is a
choice, not part of a new install, and never used on an encrypted disk or with a screen on an
NVIDIA card. If the login screen does not come up: `Ctrl + Alt + F3`, log in,
`sudo aequalyn-boot undo`, or start a snapshot from the boot menu.

On one laptop with an AMD and an NVIDIA GPU, beside Windows, a start went from 20.8 to 16.1
seconds: the loader from 5.1 to 2.4, the kernel from 7.3 to 2.4.

## What it cannot do

The firmware's time belongs to the computer: look in its setup for a fast boot option.
