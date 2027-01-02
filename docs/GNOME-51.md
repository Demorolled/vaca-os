# GNOME 51 on Vaca OS — 2027-01-01

Goal: add GNOME 51 to Vaca OS on the agent box (`vaca-os`, 100.94.81.24) and
change every Vaca piece that assumed XFCE / X11 so it works in GNOME, then
test it.

## Facts that shape the work

- GNOME 51 ships only in Ubuntu 26.10 (Stonking Stingray, released 2026-10-15).
  Ubuntu never backports GNOME to 26.04 LTS; the box was 26.04.1.
- GNOME 51 is Wayland only: `gnome-session` 51 dropped X11 sessions. There is
  no "GNOME on Xorg" choice. X11 apps still run through XWayland.
- Consequence for Vaca: `xdotool` (recipes, chat focus), `x11vnc` and `scrot`
  do not work under a native Wayland session. The XFCE door (X11) stays for
  those. GNOME is added beside XFCE, not as a replacement.

## What was done on the box

1. Backup before touching anything (on the 3.6 TB drive `/mnt/4tb`):
   - `/mnt/4tb/vaca-gnome51-backup-20270101/vaca-custom.tgz` — `/usr/local/bin`,
     `/usr/local/sbin`, sessions, lightdm, apt sources, vassist data.
   - `home-vaca-config.tgz` — `~/.config`, `~/.local/share/applications`.
   - `dpkg-selections.txt` — every installed package and version.
   - Vaca Repair total base 2026-12-18 + layers stay in
     `/mnt/4tb/vaca-repair-total` (restore with
     `vaca-repair total-restore ARCHIVE --to DIR [--layers]`).
2. Wrote space to `/mnt/4tb/vaca-moved-20270101/` (symlinks left in
   `/home/vaca`): `vaca-next`, `vaca-rsi`, `dory`, `vaca-stage` (~5 GB).
3. Base upgrade 26.04 -> 26.10 with `do-release-upgrade -f
   DistUpgradeViewNonInteractive` (after `apt full-upgrade` first). Logs:
   `/var/log/dist-upgrade/`.
4. Installed GNOME session (`gnome-session` 51, shell 51 via upgrade) and the
   GNOME pieces Vaca uses (see below).
5. Vaca changes (all files in this folder, installed to the box):
   - `vaca-session`: second word `gnome` starts `gnome-session` instead of
     `startxfce4`; sets `XDG_CURRENT_DESKTOP=ubuntu:GNOME`,
     `GNOME_SHELL_SESSION_MODE=ubuntu`, calls `vaca-gnome-setup`, and writes
     `~/.local/state/vaca/gnome-session` (flag the X11 helpers check). The
     XFCE path deletes the flag.
   - `vaca-gnome-setup`: pins Vaca Apps in the dock, enables the desktop-icons
     and dock extensions, light colour scheme.
   - `/usr/share/wayland-sessions/vaca-gnome-{desktop,game,work}.desktop`:
     "Vaca OS GNOME (Desktop/Game/Work)" entries in LightDM. The XFCE doors
     (`vaca-desktop`, `vaca-game`, `vaca-work`) stay the default.
   - `vaca-session-page`: detects GNOME and uses `gnome-session-quit --logout
     --no-prompt` / `systemctl reboot|suspend|poweroff`; XFCE table unchanged.
     Selftest 18/18.
   - `vaca-wall`: GNOME backend. Targets are the whole screen box, wallpaper
     and fit go through gsettings (`picture-uri`, `picture-uri-dark`,
     `picture-options zoom`), stills capture/restore works, the player loop
     paints per frame through gsettings. `VASSIST_WALL_BACKEND=gnome|xfce`
     forces the backend. Selftest ok (adds 13 GNOME checks with a fake
     gsettings).
   - `vaca-theme`: in GNOME `apply` sets wallpaper via gsettings, gtk-theme
     when the theme is installed, skips the XFCE panel colour and the picom
     compositor, writes gtk.css as before. Selftest ok.
   - `vassist-phone`: `wayland_session()`; `xdo()` refuses under Wayland and
     `run_recipe()` says plainly that typing into apps needs the XFCE session
     instead of failing silently.
   - autostart: `NotShowIn=GNOME;` on `vaca-picom`, `vaca-wm-keep`,
     `vaca-display-2k` (X11-only helpers).
   - `vaca-os-apps.desktop`: visible "Vaca Apps" launcher for the GNOME
     overview/dock (the old `vaca-apps-page.desktop` stays hidden, for the
     XFCE panel).

## In the image and installer (2027-01-01)

- `tools/export-vaca-os-20270101.sh` exported the live box (Ubuntu 26.10 +
  GNOME 51 + all Vaca changes) to `vaca-os-rootfs-20270101.tar.zst` and
  `vaca-os-home-20270101.tar.zst` on Hugging Face `StevenWoods/vaca-os`.
  The rootfs holds the installed GNOME packages, the Vaca scripts, the three
  wayland session files, the "Vaca Apps" launcher and the autostart
  `NotShowIn=GNOME;` lines. The home template holds the autostart entries and
  `~/.local/share/applications/vaca-os-apps.desktop`.
- Installer v0.11 downloads the 2027-01-01 archives. A new install boots to
  XFCE (autologin) and has "Vaca OS GNOME (Desktop / Game / Work)" in the
  LightDM session list. Older installer v0.10 and earlier stay on 26.04 and
  have no GNOME 51.
- `scrot` was removed by the 26.10 upgrade. In XFCE use
  `xfce4-screenshooter -f -s FILE` for a full-screen copy.
- "Ask this machine" (`/usr/local/bin/vassist-intent`) now has a **Close**
  button in its top row (source `Desktop/work/vaca-dictation/vassist-intent`),
  because the undecorated window could only be closed with Esc.

## Limits kept on purpose

- X11-only in GNOME (by design): app recipes, `vaca-chat-focus`, `x11vnc`,
  `scrot`/`vaca-screen` (use GNOME's own screenshot), `vassist-display-2k`.
- XFCE panel plugins (Session button, Applications button) do not exist in
  GNOME: Vaca Apps is in the dock; the Session page is started from its
  launcher (`vaca-session-page`).

## Rollback

- Vaca files: `tar xzf /mnt/4tb/vaca-gnome51-backup-20270101/vaca-custom.tgz -C /`
  (and `home-vaca-config.tgz` into `/home/vaca`), then restart LightDM.
- Default session back to XFCE: `autologin-session=vaca-desktop` in
  `/etc/lightdm/lightdm.conf.d/60-vaca.conf`.
- Base OS: no downgrade path; restore with Vaca Repair total/layers, or
  reinstall from the published rootfs archive.
