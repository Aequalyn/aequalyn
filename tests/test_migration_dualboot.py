#!/usr/bin/env python3
"""python3 tests/test_migration_dualboot.py -- migration 20261212-1: dual boot on the newest Limine"""
import getpass, os, pathlib, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
MIG = ROOT / "migrations/20261212-1.sh"
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


LINUX = """\
timeout: 3
default_entry: 2

/+Aequalyn Linux
    protocol: linux
    path: boot():/vmlinuz-linux
    module_path: boot():/initramfs-linux.img
"""
CHAINLOAD = """
/Windows Boot Manager
    protocol: chainload
    path: boot():/EFI/Microsoft/Boot/bootmgfw.efi
"""
WINPART = "5c8160ca-bd00-444c-aa64-f3645c7b2bbd"  # the shape of a real PARTUUID; detected per machine


def run_mig(tmp, conf_text, winpart=WINPART, boot_part="fe03cacb-7082-4da9-bda6-d46086ff03be",
            bootmgfw=False, yay_stub=None, skip_yay=True):
    esp = pathlib.Path(tmp) / "esp"
    (esp / "EFI/limine").mkdir(parents=True, exist_ok=True)
    shutil.rmtree(esp / "EFI/Microsoft", ignore_errors=True)  # a previous case's Windows tree does not carry over
    conf = esp / "limine.conf"
    conf.write_text(conf_text)
    if bootmgfw:
        f = esp / "EFI/Microsoft/Boot/bootmgfw.efi"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text("bootmgfw")
    theme = pathlib.Path(tmp) / "plymouth"
    theme.mkdir(exist_ok=True)
    (theme / "aequalyn.script").write_text("old\nBOOT_SECONDS = 7.3;\nSTART_BAR_ON_SPLASH = 1;\n")
    (theme / "spinner.png").write_text("old")
    efi_src = pathlib.Path(tmp) / "BOOTX64.EFI"
    efi_src.write_text("new-limine")
    env = dict(os.environ,
               AEQUALYN_SKIP_ROOT_CHECK="1",
               AEQUALYN_LIMINE_CONF=str(conf),
               AEQUALYN_BOOT_DIR=str(esp),
               AEQUALYN_WIN_PARTUUID=winpart,
               AEQUALYN_BOOT_PARTUUID=boot_part,
               AEQUALYN_PLYMOUTH_THEME=str(theme),
               AEQUALYN_PENDING=str(pathlib.Path(tmp) / "pending"),
               AEQUALYN_NO_INITRAMFS="1",
               AEQUALYN_SDDM_THEMES=str(pathlib.Path(tmp) / "sddm"),
               AEQUALYN_FONTS_DIR=str(pathlib.Path(tmp) / "fonts"),
               AEQUALYN_LIMINE_EFI=str(efi_src))
    if skip_yay:
        env["AEQUALYN_SKIP_YAY"] = "1"
    if yay_stub:
        env["AEQUALYN_YAY_BIN"] = str(yay_stub)
        env["AEQUALYN_YAY_USER"] = getpass.getuser()
        env.pop("AEQUALYN_SKIP_YAY", None)
    r = subprocess.run(["bash", str(MIG)], capture_output=True, text=True, env=env)
    return r, esp, conf, theme


with tempfile.TemporaryDirectory() as tmp:
    # the old ISO's entry: chainload + a copy on this ESP -> efi + this machine's Windows ESP
    r, esp, conf, theme = run_mig(tmp, LINUX + CHAINLOAD)
    got = conf.read_text()
    ok(r.returncode == 0, "the migration runs: " + r.stdout[-300:] + r.stderr[-300:])
    ok("    protocol: efi\n" in got and "chainload" not in got, "chainload becomes efi")
    ok(f"    path: uuid({WINPART}):/EFI/Microsoft/Boot/bootmgfw.efi\n" in got,
       "the path is this machine's Windows ESP, by its PARTUUID")
    ok(got.count("/Windows Boot Manager") == 1 and "protocol: linux" in got, "one Windows entry, the Linux entry kept")
    ok(list(esp.glob("limine.conf.bak-aequalyn-*")), "the menu as it was is backed up beside it")
    ok((esp / "EFI/limine/BOOTX64.EFI").read_text() == "new-limine"
       and (esp / "EFI/BOOT/BOOTX64.EFI").read_text() == "new-limine", "the newest Limine binary is on the ESP, both copies")
    script = (theme / "aequalyn.script").read_text()
    ok("Horizon" in script and "BOOT_SECONDS = 7.3;" in script and "START_BAR_ON_SPLASH = 1;" in script,
       "the new splash, this machine's timing kept")
    ok(not (theme / "spinner.png").exists(), "the old splash pictures are gone")
    sddm_main = pathlib.Path(tmp) / "sddm/aequalyn/Main.qml"
    ok(sddm_main.read_text() == (ROOT / "assets/sddm/aequalyn/Main.qml").read_text(), "the current login screens are sent")

    # a second run changes nothing at all
    before = conf.read_text()
    r, esp, conf, theme = run_mig(tmp, before)
    ok(r.returncode == 0 and conf.read_text() == before, "a second run leaves the menu as it is")

    # already efi, exactly as a hand-fixed menu looks: untouched
    fixed = LINUX + f"\n/Windows Boot Manager\n    protocol: efi\n    path: uuid({WINPART}):/EFI/Microsoft/Boot/bootmgfw.efi\n"
    r, esp, conf, _ = run_mig(tmp, fixed)
    ok(r.returncode == 0 and conf.read_text() == fixed, "an already-fixed menu is untouched")

    # no Windows entry yet (the entry tool ate it): it is added
    r, esp, conf, _ = run_mig(tmp, LINUX)
    ok(f"path: uuid({WINPART}):/EFI/Microsoft/Boot/bootmgfw.efi" in conf.read_text(), "a missing Windows entry is added")

    # shared ESP: bootmgfw.efi is on this ESP, and no other Windows ESP was found
    r, esp, conf, _ = run_mig(tmp, LINUX + CHAINLOAD, winpart="", bootmgfw=True)
    ok("uuid(fe03cacb-7082-4da9-bda6-d46086ff03be):/EFI/Microsoft/Boot/bootmgfw.efi" in conf.read_text(),
       "a shared ESP is pointed at by its own PARTUUID")

    # no Windows anywhere: only the protocol is put right, the path stays
    r, esp, conf, _ = run_mig(tmp, LINUX + CHAINLOAD, winpart="")
    got = conf.read_text()
    ok(r.returncode == 0 and "protocol: chainload" not in got and "protocol: efi" in got
       and "path: boot():/EFI/Microsoft/Boot/bootmgfw.efi" in got, "with no Windows found, chainload still becomes efi")

    # single boot: no Windows entry, nothing found -- the menu is left alone
    r, esp, conf, _ = run_mig(tmp, LINUX, winpart="")
    ok(r.returncode == 0 and conf.read_text() == LINUX, "a single-boot menu is left alone")

    # the Limine update goes through yay, as the desktop user, with the whole stack
    bindir = pathlib.Path(tmp) / "bin"
    bindir.mkdir(exist_ok=True)
    log = pathlib.Path(tmp) / "yay.log"
    stub = bindir / "yay"
    stub.write_text(f'#!/bin/sh\necho "$@" >> "{log}"\n')
    stub.chmod(0o755)
    os.chmod(tmp, 0o777)  # the stub runs as the desktop user even when this test runs as root
    r, esp, conf, _ = run_mig(tmp, LINUX + CHAINLOAD, yay_stub=stub, skip_yay=False)
    ok(r.returncode == 0, "the migration runs with yay: " + r.stdout[-300:] + r.stderr[-300:])
    yay_args = log.read_text().strip() if log.exists() else "yay never ran"
    ok(yay_args == "-S --needed --noconfirm limine limine-mkinitcpio-hook limine-snapper-sync",
       f"yay -S brings the Limine stack to the latest: {yay_args}")

print("migration dualboot:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)
