# Virtual machines

Aequalyn runs in a virtual machine as well as on a PC, so you can try the live session or a
full install without touching your own disks. Start from the ISO
([one file, the newest release](https://aequalyn.com/iso/latest)), then create the machine in GNOME Boxes, Oracle VirtualBox
or VMware Workstation.

> **For testing, not for daily use.** While we offer VM support for testing purposes, we don't
> encourage running Aequalyn for daily use in a VM. For the best experience, install and use it
> on the disk using the **Install Aequalyn** wizard.

## How well it runs

| | Live ISO | Install | Installed system |
| --- | --- | --- | --- |
| GNOME Boxes | works | works | works, changes persist |
| Oracle VirtualBox | works | works | works, changes persist |
| VMware Workstation | functional | functional | functional, with a few small issues |

## What to give the machine

- **Memory**: 4 GB at least, 8 GB for a smooth desktop.
- **Processors**: 2 at least, 4 or more if you can spare them.
- **Disk**: 40 GB or more. Snapshots of the system are kept on the same disk.
- **Firmware**: UEFI when the program offers it. In legacy BIOS mode the installer only
  offers a full-disk install, which is what a virtual disk is for anyway, and adds the small
  BIOS boot partition the boot loader starts from.
- **Install type**: choose the whole disk. Inside a virtual machine the disk is a file, so
  nothing on your own PC is erased.

The live ISO carries the guest tools of VirtualBox and VMware (clipboard, shared folders, the
screen following the window's size), and the installer sets them up on a system installed
inside either one. In both, the live desktop, the installer and the installed desktop draw in
software (Hyprland, niri and labwc alike), since a virtual graphics card is not usable for
rendering. Systems installed before this get the same through `aequalyn-update`.

A virtual graphics card is slower than a real one: blur, animations and the lock screen
designs cost more there. The **labwc** session is the lightest of the three if the desktop
feels slow.

## GNOME Boxes

Create a new machine from the ISO file and pick the memory and disk size before it starts.
Boxes starts machines in legacy BIOS mode, so install to the whole disk. Turn on **3D
acceleration** in the machine's preferences for a smoother desktop.

## Oracle VirtualBox

Create a new machine with the type **Linux** and the version **Arch Linux (64-bit)**, and
choose the ISO as its disc. Before the first start:

- **System → Motherboard**: tick **Enable EFI**.
- **Display → Screen**: graphics controller **VMSVGA**, and the video memory at its highest.

## VMware Workstation

Create a new machine from the ISO, with the guest system **Linux** and the version **Other
Linux 6.x kernel 64-bit**. Before the first start:

- **Options → Advanced**: firmware type **UEFI**.
- **Hardware → Display**: tick **Accelerate 3D graphics**.

## QEMU from a checkout

To test an ISO you built yourself, `aequalyn-iso`'s `bin/aequalyn-iso-test` boots the newest
one in QEMU with UEFI, KVM and virtio graphics (it needs `qemu-full` and `edk2-ovmf`); see
Build the ISO.
