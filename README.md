# Vaca OS

Vaca OS is a Linux desktop with the Vaca tools built in: Vaca Chat (with the
local LLM), Vaca Dictation, Vaca Passwords, Vaca Control Panel, Vaca Repair,
the Vaca mini apps, and the Vaca desktop look. Base: Ubuntu 26.04 (resolute),
kernel 7.3.3-vaca1, XFCE and LightDM.

The installer copies the page order of the Ubuntu desktop installer:

1. **Boot and disk** — target disk, boot mode (UEFI or Legacy BIOS), EFI
   System Partition size (default 1024 MiB, minimum 538 MiB), optional GPT on
   Legacy BIOS (adds a 1 MiB BIOS boot partition), optional separate `/boot`,
   swap size, root label (`VACAOS`). It shows the partition list and the real
   `sfdisk` script before anything is written.
2. **Applications** — tick the apps to install. Vaca Control Panel is listed
   first. Default: Vaca Control Panel, Vaca Chat, Vaca Dictation, Vaca
   Passwords, Vaca Repair, the 32 Vaca mini apps, Firefox. Optional:
   LibreOffice, GIMP, VLC, OBS Studio, VS Code, Notepad++ (Wine), 7-Zip (Wine),
   ComfyUI (server), Open WebUI (server).
3. **Vaca LLM** — run the LLM on this machine (bare metal, faster) or on the
   Vaca server (frees local resources; give the server address).
4. **Summary** — Save plan, or Install now.

## Downloads (Hugging Face)

- OS files (rootfs 7.9 GB, home template 41 MB, Windows apps 1.3 GB):
  https://huggingface.co/datasets/StevenWoods/vaca-os
- LLM (chat model 4.4 GB, next9 LoRA adapter, draft model, vision model):
  https://huggingface.co/StevenWoods/vaca-llm

The installer checks the SHA256 of every file it downloads.

## Run

On a Linux computer with these tools: `sfdisk`, `mkfs.ext4`, `mkfs.vfat`,
`mkswap`, `tar`, `zstd`, `curl`, `chroot`, `grub-install`
(`grub-pc-bin` for Legacy BIOS, `grub-efi-amd64-bin` for UEFI).

```bash
curl -LO https://raw.githubusercontent.com/Demorolled/vaca-os/main/vaca-os-installer
chmod +x vaca-os-installer
sudo ./vaca-os-installer gui
```

Or from the command line:

```bash
./vaca-os-installer scan
./vaca-os-installer apps
sudo ./vaca-os-installer plan --disk /dev/sdX --save
sudo ./vaca-os-installer apply --yes
```

`apply` erases the target disk in the plan. Options: `--rootfs FILE` (use a
local rootfs archive instead of the download), `--skip-llm`, `--skip-apps`,
`--dry-run`, `--password`.

Checks with no disk touched:

```bash
./vaca-os-installer selftest
```

## What the install does

1. Writes the partition table (`sfdisk`), makes the filesystems.
2. Downloads the root filesystem from Hugging Face and unpacks it.
3. Writes `/etc/fstab`, `/etc/hostname` (`vaca-os`), `/etc/hosts` and a new
   `/etc/machine-id`.
4. Makes the user `vaca` and unpacks the home template (desktop settings,
   launchers, wallpapers, mini apps).
5. Vaca LLM:
   - **Bare metal** — downloads the chat model, the next9 adapter, the
     Qwen2.5-0.5B draft model and the vision model into
     `/var/lib/vassist/models` and enables `vassist-modelhost.service`.
   - **Server** — does not download the model; writes
     `~/.config/vaca/llm.json` for the server address and disables the local
     model host.
6. Apps: Vaca apps are in the rootfs. LibreOffice, GIMP, VLC, OBS Studio and
   VS Code install with `apt` during the install. Firefox installs with `snap`
   at first boot (`vaca-firstboot.service`). Notepad++ and 7-Zip come from the
   Windows apps archive. ComfyUI and Open WebUI are server apps and are skipped
   on a client.
7. Installs GRUB (UEFI `x86_64-efi` or BIOS `i386-pc`) and writes the three
   Vaca doors in `/boot/grub/grub.cfg`: Desktop, Game, Work.

The default password for the `vaca` user is `gemini101`. Change it after the
first login.

## Dual boot (installer v0.3 and later)

Tick **Dual boot** on the Boot page, or run
`./vaca-os-installer plan --dual-boot`:

- The other systems on the disk are kept. Nothing is erased.
- Vaca OS goes into the free (unused) space on the disk. Shrink the other
  system first if there is no free space.
- On UEFI it reuses the existing EFI System Partition and does not format it.
- GRUB keeps the three Vaca doors and adds the other systems (Windows Boot
  Manager and any system `os-prober` finds) to the same menu.
- `apply` uses `sfdisk --append`, so the old partition table is kept.

Not tested live yet: an install beside a real other system.

## Files

- `vaca-os-installer` — the installer (Python 3; GTK3 window and CLI).
- `tools/export-vaca-os-20261225.sh` — makes the rootfs, home and Windows-app
  archives from a running Vaca OS, for upload to Hugging Face.
- `tools/export-vaca-os-20261222.sh` — the older 2026-12-22 export script.
- `docs/APPS.md` — app list and the bare-metal / server split.
- `docs/APP-LIST.md` — complete list of all apps added to Vaca OS.
- `apps/` — source of the 28 corrected Vaca mini apps (GTK3, Python 3).
  The copy on the box is at `~/.local/share/vaca-apps/<id>/<id>.py`.
  Launchers for them live in `~/Desktop/stuff`; fixed 2026-12-22
  (dead and duplicate launchers removed).

## Changes (2026-12-25)

- **This push makes the LLM answer faster.** Two main changes:
  - **Small helper LLM (speculative decoding).** A second, small LLM
    (Qwen2.5-0.5B-Instruct) guesses the next words while the main 7B model
    checks them. This is called speculative decoding. It raises the answer
    speed from about 52 to about 75-84 tokens/s (about +45%). The draft
    model is in the Hugging Face LLM download (`draft/`).
  - **Faster Vaca Chat.** A shorter system prompt sends fewer tokens before
    the question, so the first word comes sooner. Clock replies read the
    local clock directly, so `good afternoon` takes about 1 s instead of
    about 4.9 s.
- **OS archives 2026-12-25**: new rootfs and home template saved from the
  running Vaca OS. Checksums are in `SHA256SUMS` on Hugging Face.
- **Installer v0.4**: downloads the 2026-12-25 archives, the next9 LoRA
  adapter and the Qwen2.5-0.5B-Instruct draft model.
- **LLM on the box**: next9 adapter is live (replaced next5). The small
  helper LLM runs with `--spec-draft-n-max 3` (median ~75 tokens/s, up from
  ~52 tokens/s).
- **Vaca Chat**:
  - Speed line shows the server's real prompt and answer speed, not a
    wall-clock estimate.
  - Clock replies read the local clock directly (`good afternoon` now
    about 1 s, down from about 4.9 s).
  - Size questions read real sizes from disk.
  - App install confirm works with shorter names (`steam gaming`).
- **Auto-repair**: apps that fail to start or die within 20 s open Vaca
  Repair and write a log note. Launchers run through `vaca-run`.
- **Resources widget**: new LLM speed row (tokens/s, test every 180 s).
- **Avatar fix**: `vaca-face` and `vaca-speak` symlinks are now in the
  rootfs.
- **Exports**: backup config files (`*.bak-*`) are now left out.
- **Dory2.0-4B** (optional extra LLM) is off by default. Its model file is
  not in the public archive.

## Notes

- The archives on Hugging Face hold no user data, no mail settings and no SSH
  keys.
- The rootfs is a copy of the running Vaca OS system, made 2026-12-25.
  Includes the Jennifer chat call name, the fixed mini apps, the avatar
  symlinks, and the new chat, repair and LLM setup.
- Server setup pages (server role, model volume) and the thin client are not
  in this version.
