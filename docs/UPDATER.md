# Vaca OS system updater (`vaca-updater`)

`vaca-updater` installs signed Vaca OS updates that are published on GitHub
Releases in `Demorolled/vaca-os`. On each box it checks for a newer release,
shows what changed, asks for a yes, backs up the old files, then installs. An
undo puts the old files back.

## On a Vaca OS box

```bash
vaca-updater status            # installed version, last update, release page
vaca-updater check             # look for a newer signed update on GitHub
sudo vaca-updater install      # download, verify, ask, back up, install
sudo vaca-updater install --yes   # same, no question (for Vaca Chat or a script)
sudo vaca-updater undo         # put back the files changed by the last update
vaca-updater history           # list installed updates
vaca-updater verify FILE.json  # check a manifest's signature only
vaca-updater selftest          # tests in a temp dir (no root, no network)
```

`check` and `status` work as the normal user. `install` and `undo` need root.

State lives in `/var/lib/vaca-updater/`:

- `state.json` — installed version and history.
- `backups/` — root-only (0700). One folder per installed update with
  `files.tar.gz` (the replaced files) and `undo.json`.

The baseline version is `2026.12.25` (the 2026-12-25 OS archive). A box with
no `state.json` yet reports that version.

## What a release holds

Each release has the tag `vaca-update-<version>` and two assets:

- `manifest.json` — version, title, notes, `created`, the pack name, the pack
  SHA256 and size, the file list (path, SHA256, mode), `reload_systemd`, and a
  `signature`.
- `vaca-update-<version>.tar.zst` — a zstd tar of the files, named by their
  box path (`usr/local/bin/vaca-updater`, `home/vaca/...`).

The signature is Ed25519 over the manifest JSON with `signature` removed and
keys sorted (compact separators, UTF-8). `vaca-updater` carries the public key
and refuses a manifest that does not verify, a pack whose size or SHA256 does
not match, a pack with files not listed in the manifest, or a file whose hash
does not match.

Only plain files are packed, and only in `usr/`, `etc/`, `opt/` and `home/`.
Links, devices, absolute paths and `..` paths are refused.

## Making and publishing an update

The private signing key stays with Mr Woods at
`~/.config/vaca-updater/signing-key.pem` (0600). It is not in the repo and is
not on any other box. `make-vaca-update pubkey` prints the matching public key
(already inside `vaca-updater`). `make-vaca-update keygen` makes a new key once;
it refuses to overwrite an existing one.

```bash
# 1. Build and sign (from the repo checkout)
./tools/make-vaca-update build \
  --version 2026.12.28.1 \
  --title "Short title" \
  --note "First change line." \
  --note "Second change line." \
  --add ./vaca-updater:/usr/local/bin/vaca-updater \
  --add /path/to/local/script:/usr/local/bin/other-tool \
  --out /tmp/vaca-update-2026.12.28.1

# 2. Check the signature before publishing
./vaca-updater verify /tmp/vaca-update-2026.12.28.1/manifest.json

# 3. Publish to GitHub Releases (uses the gh CLI as Demorolled)
./tools/make-vaca-update publish /tmp/vaca-update-2026.12.28.1
```

Use a version that is higher than the last one (numbers separated by dots).
When a pack holds a unit under `etc/systemd/system/`, `reload_systemd` is set
and the box runs `systemctl daemon-reload` after the files are written. The
updater does not restart services or reboot by itself.

## First releases (2026-12-27)

- `2026.12.27.1` — adds `vaca-updater` at `/usr/local/bin/vaca-updater`.
- `2026.12.27.2` — fixes `vaca-updater status` for normal users (the backups
  folder is root-only, so listing it must not fail).

## Limits

- This updates Vaca OS's own files. Ubuntu package updates still use the
  existing Update Manager (`vassist-update`).
- Command-line only for now. A Control Panel or Vaca Chat button can call
  `vaca-updater check` and `sudo vaca-updater install` later.
- A check uses GitHub's public API without a token; an offline box says it
  could not reach GitHub and changes nothing.
- After install the update stays on the box, so an undo restores the old files
  from the local backup even if the box is offline.
