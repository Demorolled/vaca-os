# Vaca OS Thin Client (small shell) — plan

Date: 2026-12-30. Goal: a small, light Vaca OS install for small computers
that use the Vaca LLM on the server.

## What it is

- Same Vaca OS desktop and apps, but no local LLM, no GPU stack and no big
  dev tools. `vaca-chat` talks to the server (`llm.json` server profile), so
  the LLM page on the installer picks **On the Vaca server** by default for
  this install type.
- A third **Install type** on the Boot page: **Vaca OS Thin Client**, next
  to Vaca OS Desktop and Vaca OS Server.
- Default apps: Vaca Control Panel, Vaca Chat, Vaca Dictation, Vaca
  Passwords, Vaca Repair + OS backup, Vaca mini apps, Firefox. Optional:
  LibreOffice, VLC, GIMP (small ones). No Docker, no Whaler, no VS Code,
  no OBS unless ticked.

## What gets smaller

The 2026-12-31 rootfs archive is 8.8 GB compressed (about 17 GiB on disk).
A thin rootfs archive is built from a running Vaca OS with an exclusion
list, to stay under about 2.5 GB compressed:

- No local model files or vault mount units; `vassist-modelhost.service`,
  `vassist-modelhost-14b/35b`, draft/vision units disabled.
- CUDA / cuDNN / NVIDIA userspace libraries and the model kernel modules
  (the thin client has no local GPU workload).
- Dev toolchains: build-essential, golang, kotlin, java / default-jdk,
  cmake, bison, flex, linux headers and `/usr/src`.
- ComfyUI, Open WebUI, Python ML packages not needed for the desktop apps.
- Dpkg/apt caches, logs, temp files, `/var/lib/apt/lists/*`, snap old
  revisions, user browser caches.
- Keep: XFCE desktop, Vaca apps, Vaca Repair + backup, dictation and voice
  runtime (small whisper base / TTS), network, sound, display.

## Steps

1. **Draft the exclusion list** in `tools/export-vaca-os-thin.sh` (mirror of
   `tools/export-vaca-os-20261231.sh`) and measure the archive size.
2. **Build** `vaca-os-thin-rootfs-<date>.tar.zst` and
   `vaca-os-thin-home-<date>.tar.zst`; add SHA256SUMS.
3. **Test** the archive: unpack in a container, check the desktop apps start
   and `vaca-chat` answers with `llm.json` server profile. Check no service
   fails to start (`systemctl --failed`).
4. **Installer v0.8**: add role `thin` to `ROLE_NAMES`, download
   `OS_FILES["thin_rootfs"]` / `["thin_home"]` instead of the full archives,
   default LLM mode `server`, app defaults per the list above, selftest.
5. **Upload** to Hugging Face `StevenWoods/vaca-os` and update `OS_FILES`
   checksums; `vaca-updater` baseline for the thin image.
6. **Docs**: README section + this plan updated; add to `VACA-OS-TODO.md`.

## Open questions

- Is the Vaca voice (TTS) local on the thin client or uses the server?
- Should the thin client still carry the light Vaca mini apps? (Plan: yes.)
- Backup copy size on a thin client: `/var/lib/vaca/repair-total` uses the
  local disk; a smaller backup set (no dev files) is fine.
- Target hardware: 4 GB RAM / 32 GB disk minimum.
