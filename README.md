# Vaca OS

Vaca OS is a Linux desktop with the Vaca tools built in: Vaca Chat (with the
local LLM), Vaca Dictation, Vaca Passwords, Vaca Control Panel, Vaca Repair,
the Vaca mini apps, and the Vaca desktop look. Base: Ubuntu 26.10 (stonking,
upgraded from 26.04 on 2027-01-01), kernel 7.3.3-vaca1, XFCE and LightDM.

GNOME 51 is installed beside XFCE: the login screen lists "Vaca OS GNOME
(Desktop / Game / Work)" (Wayland) next to the XFCE doors. XFCE stays the
default because app recipes, x11vnc and xdotool need X11. See
`docs/GNOME-51.md`. Installer v0.11 (and the 2027-01-01 rootfs) include
GNOME 51 and the Vaca GNOME changes; installer v0.10 and older do not.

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

- OS files (rootfs 9.1 GB, home template 41 MB, Windows apps 1.3 GB):
  https://huggingface.co/datasets/StevenWoods/vaca-os
- LLM (chat model 4.4 GB, next11 LoRA adapter, draft model, vision model):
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
   - **Bare metal** — downloads the chat model, the next11 adapter, the
     Qwen2.5-0.5B draft model and the vision model into
     `/var/lib/vassist/models` and enables `vassist-modelhost.service`.
   - **Server** — does not download the model; writes
     `~/.config/vaca/llm.json` for the server address and disables the local
     model host.
6. Apps: Vaca apps are in the rootfs. LibreOffice, GIMP, VLC, OBS Studio and
   VS Code install with `apt` during the install. Firefox installs with `snap`
   at first boot (`vaca-firstboot.service`). Docker Engine (docker.io,
   docker-compose-v2, the Docker service, the user `vaca` in the `docker`
   group) and Whaler (the Docker control app, `flatpak` from Flathub) also
   install at first boot. A first boot item that fails stays on the list and
   is tried again at the next boot. Notepad++ and 7-Zip come from the
   Windows apps archive. ComfyUI and Open WebUI are server apps and are
   skipped on a client.
7. Installs GRUB (UEFI `x86_64-efi` or BIOS `i386-pc`) and writes the three
   Vaca doors in `/boot/grub/grub.cfg`: Desktop, Game, Work.

The default password for the `vaca` user is `gemini101`. Change it after the
first login.

Installer v0.8 moves the **Install type** choice to its own page (Boot and
disk -> Install type -> Applications -> Vaca LLM -> Summary), so the
Applications page comes after the computer-or-server choice. The
Applications page now asks **Where should the apps run?**:
- **On this computer** - the chosen apps are installed on the desktop.
- **On the server, streamed to this computer** - the chosen apps are
  installed on the Vaca server and load from it over the network when you
  start them (network boot). The desktop gets `/etc/vaca/stream-apps.json`
  with the server address and the app list instead of local installs. The
  Vaca apps built into the OS stay on the computer. A server address is
  needed. This choice is for a desktop install only (on a server install all
  apps run on that machine). CLI: `--app-place local|stream`,
  `--app-server URL`.

Installer v0.9 adds an **Updates** box on the Summary page (on by default):
"Check for and install updates after the install (Vaca OS, Vaca apps, and
the preinstalled apps)". At first boot the system checks for updates and
installs them, in this order: the OS and the preinstalled apt apps
(`apt-get full-upgrade`), the snap apps (`snap refresh`), the flatpak apps
for user `vaca` (`flatpak update --user -y`), and the signed Vaca OS
updates (`vaca-updater install --yes`) which bring the Vaca OS files and
the Vaca apps. The install copies `vaca-updater` (shipped next to the
installer) into `/usr/local/bin/vaca-updater` when the rootfs does not
have it. A check that fails stays on the first boot list and runs again at
the next boot. CLI: `--no-updates` turns the check off.

Installer v0.10 downloads the 2026-12-31 OS archives and the next11 LoRA
adapter (live on Vaca OS). The archives add the App Function Bible, the
list and file tools, the Vaca Chat fixes and the server stream option.

Installer v0.11 downloads the 2027-01-01 OS archives. The base is Ubuntu
26.10 with GNOME 51 installed (XFCE stays the default session; GNOME is a
choice at login: "Vaca OS GNOME (Desktop / Game / Work)"). The archives
also have the "Ask this machine" Close button.

Installer v0.5 adds Docker Engine and Whaler to the app list (both on by
default) and teaches the first boot script `docker` and `flatpak` items.

Installer v0.7 adds a **Backup** section on the Applications page, merged
with Vaca Repair. When Vaca Repair is selected (on by default), the install
writes `~/.config/vaca/repair.json` (backup folder
`/var/lib/vaca/repair-total`, fast zstd), enables the Vaca Repair watcher at
login, and the first boot starts the first total backup of the OS. Vaca
Repair then uses that copy to fix damaged system files
(`vaca-repair system-repair`).

Installer v0.6 adds an **Install type** box on the Boot page: **Vaca OS
Desktop** or **Vaca OS Server**. The app defaults follow the choice: Desktop
ticks the desktop apps, Server ticks ComfyUI, Open WebUI and the Vaca Control
Panel. The Vaca LLM page still has the **On the Vaca server** choice for every
install, so a small computer can use the LLM on the server. The swap size box
now starts at a value from this machine's RAM (the RAM size, from 2 GiB to
8 GiB); change it on the page or with `--swap-mib`. On a running box, the Vaca
Control Panel (**This machine**) sets the size of a Vaca swap file through
`vaca-swap` (needs root; a swap partition from the install or zram stays).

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

## System updates (`vaca-updater`)

`vaca-updater` is the signed updater for Vaca OS itself. Updates are
published as GitHub Releases in this repo (tag `vaca-update-<version>`, assets
`manifest.json` and `vaca-update-<version>.tar.zst`). A box checks for a newer
release, shows what changed, asks for a yes, backs up the old files and
installs. `undo` puts the old files back.

```bash
vaca-updater check
sudo vaca-updater install
sudo vaca-updater undo
vaca-updater status
```

Every manifest is signed with Mr Woods' key (Ed25519). `vaca-updater` carries
the public key and refuses anything it does not verify. Build and publish
with `tools/make-vaca-update`. See `docs/UPDATER.md` for the details.

## Files

- `vaca-os-installer` — the installer (Python 3; GTK3 window and CLI).
- Vaca tools in the 2027-01-01 rootfs:
  - `vaca-bible` (alias `vaca-functions`) — the App Function Bible: every
    installed app and app function in one library, a table of contents with
    line numbers (`vaca-bible toc`) and `vaca-bible route WORDS` to find the
    section for a request. Library in `~/.local/share/vaca/app-function-bible.txt`
    and `.json`; rebuilt when an app or verb table changes.
  - `vaca-list` — write a list of installed apps, Control Panel pages or app
    functions to `.txt`, `.docx` or `.odt` (`vaca-list apps|panel|functions|all`).
  - `vaca-file` — make a simple `.txt` (or `.docx`/`.odt`) file, with text if
    asked; bare names go to `~/Desktop`; existing names get `-2` unless
    `--force`.
  - `vaca-chat` — uses the pointed bible section at the end of its prompt,
    opens the right app from words like `open a spreadsheet` / `open libre
    office` / `open the control panel`, makes list and simple files, and
    handles `open X and make a .txt file` in one request.
  - Verb tables in `/usr/share/vassist/apps/vaca-list/verbs.json` and
    `vaca-file/verbs.json` (61 functions in 14 tables with the new tools).
- `tools/export-vaca-os-20270101.sh` — makes the rootfs, home and Windows-app
  archives from a running Vaca OS, for upload to Hugging Face.
- `tools/export-vaca-os-20261231.sh` — the older 2026-12-31 export script.
- `tools/export-vaca-os-20261225.sh` — the older 2026-12-25 export script.
- `tools/export-vaca-os-20261222.sh` — the older 2026-12-22 export script.
- `vaca-updater` — the signed system updater (GitHub Releases; check,
  install, undo, selftest).
- `tools/make-vaca-update` — build, sign and publish an update (holds no key;
  the private key stays in `~/.config/vaca-updater/signing-key.pem`).
- `docs/UPDATER.md` — how the updater works and how to make a release.
- `docs/APPS.md` — app list and the bare-metal / server split.
- `docs/APP-LIST.md` — complete list of all apps added to Vaca OS.
- `apps/` — source of the 28 corrected Vaca mini apps (GTK3, Python 3), and
  `apps/vassist-intent` — source of the "Ask this machine" window (now with
  a **Close** button).
  The copy on the box is at `~/.local/share/vaca-apps/<id>/<id>.py`.
  Launchers for them live in `~/Desktop/stuff`; fixed 2026-12-22
  (dead and duplicate launchers removed).

## Changes (2027-01-01)

- **OS archives 2027-01-01**: new rootfs and home template saved from the
  running Vaca OS. The older 2026-12-31 archives stay on Hugging Face for
  older installer copies; new installs use the 2027-01-01 files.
- **Ubuntu 26.10 and GNOME 51**: the box base is now Ubuntu 26.10 (GNOME 51
  is installed). The Vaca GNOME changes are in the rootfs: the `vaca-session`
  GNOME door, `vaca-gnome-setup`, the `vaca-session-page`, `vaca-wall`,
  `vaca-theme` and `vassist-phone` updates, the wayland session files
  `/usr/share/wayland-sessions/vaca-gnome-{desktop,game,work}.desktop`, the
  "Vaca Apps" launcher and the `NotShowIn=GNOME;` autostart lines. XFCE stays
  the default login session; GNOME is a choice at the login screen. See
  `docs/GNOME-51.md`.
- **Ask this machine Close button**: the window had no title bar and could
  only be closed with Esc. It now has a **Close** button in its top row.
- **Installer v0.11**: downloads the 2027-01-01 archives.

## Changes (2026-12-31)

- **OS archives 2026-12-31**: new rootfs and home template saved from the
  running Vaca OS. The older 2026-12-25 archives stay on Hugging Face for
  older installer copies; new installs use the 2026-12-31 files.
- **LLM**: the next11 LoRA adapter (live on Vaca OS) is on Hugging Face
  `StevenWoods/vaca-llm`. The installer now downloads `next11-lora.gguf`
  (next9 stays there for older installs).
- **App Function Bible**: one library of every installed app and every app
  function, built from the real desktop entries and verb tables by the new
  `vaca-bible` tool (alias `vaca-functions`). The library has a table of
  contents with line numbers. `vaca-bible route WORDS` points at the one
  app or function section that fits a request. The chat puts that pointed
  section at the end of its prompt, so the small model follows it: the
  prompt for `open a spreadsheet` went from 27,464 to 21,586 characters.
  Vaca Chat opens the right app from words like `open a spreadsheet`
  (LibreOffice Calc), `open libre office` (LibreOffice), `open libreoffice
  writer` and `open the control panel`.
- **Vaca Chat fixes**:
  - A request to scan the Control Panel and write a `.txt` list no longer
    opens VS Code.
  - New `vaca-list` writes lists of installed apps, Control Panel pages or
    app functions to a `.txt`, `.docx` or `.odt` file (`vaca-list.write`).
  - New `vaca-file` makes simple text files (`vaca-file.write`), with text
    if asked, and refuses code or binary file names.
  - The chat handles open-and-make requests in one sentence: `open libre
    office and make a .txt file` makes the file and opens it in LibreOffice
    Writer; the same works with Mousepad. `open libre office and make a
    .txt file with all the apps` writes the app list and opens it in Writer.
  - The app functions list now has 61 functions in 14 tables.
- **Installer v0.5–v0.10**: Docker Engine and Whaler at first boot; Vaca OS
  Desktop or Server install type; a separate Install type page with local
  or server-streamed apps; the swap default follows this machine's RAM;
  Vaca Repair + OS backup; an Updates check on by default; and downloads of
  the 2026-12-31 archives and next11 adapter (v0.10).
- **Signed system updater**: `vaca-updater`, `tools/make-vaca-update` and
  `docs/UPDATER.md` are in this repo. Releases install signed Vaca OS
  updates from GitHub Releases and can undo them.
- **Thin client plan**: `docs/THIN-CLIENT.md`.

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
