#!/bin/bash
# Export the live Vaca OS as installable archives for Hugging Face (2027-01-01).
# Ubuntu 26.10 (GNOME 51 installed, XFCE default door) + Ask this machine Close button.
set -euo pipefail
OUT=/mnt/4tb/vaca-os/export
# Stage in RAM (/dev/shm): extracting ~18 GB of small files onto the NTFS
# /mnt/4tb drive took minutes per GB; tmpfs is fast and holds ~32 GB here.
STAGE=/dev/shm/vaca-rootfs-stage-20270101
VUID=$(id -u vaca); VGID=$(id -g vaca)
mkdir -p "$OUT"
rm -rf "$STAGE"; mkdir -p "$STAGE"

if [ "${SKIP_ROOTFS:-0}" = "1" ]; then
  echo "== 1-2. rootfs skipped (archive already made) =="
else

echo "== 1. rootfs stage from live system =="
tar --numeric-owner --acls --xattrs -cf - -C / \
  --exclude=./proc --exclude=./sys --exclude=./dev --exclude=./run --exclude=./tmp \
  --exclude=./mnt --exclude=./media --exclude=./lost+found --exclude=./snap --exclude=./home --exclude=./root \
  --exclude=./var/lib/vassist --exclude=./var/lib/snapd --exclude=./var/lib/flatpak --exclude=./var/lib/dkms --exclude=./var/lib/plocate \
  --exclude=./var/lib/vaca/phone-photos --exclude=./var/lib/vaca/phone-history.json \
  --exclude=./var/cache --exclude=./var/log --exclude=./var/tmp --exclude=./var/backups --exclude=./var/lib/apt/lists \
  --exclude=./var/lib/bluetooth \
  --exclude=./var/lib/blink-liveview-proxy --exclude=./etc/blink-liveview-proxy \
  --exclude=./var/lib/tailscale --exclude=./var/lib/NetworkManager \
  --exclude=./etc/vassist/vault.key \
  --exclude=./var/lib/lightdm --exclude=./var/lib/lightdm-data \
  --exclude=./usr/src \
  --exclude=./boot/grub/grub.cfg --exclude=./boot/grub/grubenv \
  --exclude=./etc/fstab --exclude=./etc/machine-id --exclude=./etc/netplan \
  --exclude=./etc/NetworkManager/system-connections \
  --exclude='./etc/ssh/ssh_host_*' \
  --exclude='./usr/local/bin/*.bak-*' \
  --exclude='./usr/local/sbin/*.bak-*' \
  --exclude='./etc/vassist/*.bak-*' \
  --exclude='./etc/lightdm/lightdm.conf.d/*.bak-*' \
  --exclude='./etc/systemd/system/*.bak-*' \
  --exclude='./etc/systemd/system/*/*.bak-*' \
  --exclude=./swapfile --exclude=./swap.img \
  . | tar --numeric-owner --acls --xattrs -C "$STAGE" -xf -
rm -f "$STAGE/etc/machine-id" "$STAGE/etc/fstab"
rm -rf "$STAGE/var/lib/lightdm" "$STAGE/var/lib/lightdm-data" "$STAGE/etc/blink-liveview-proxy" \
       "$STAGE/var/lib/blink-liveview-proxy" "$STAGE/var/lib/tailscale" "$STAGE/var/lib/NetworkManager"
if [ -f "$STAGE/etc/vassist/vault.key" ]; then rm -f "$STAGE/etc/vassist/vault.key"; fi
# password hashes off
sed -i -E 's/^([^:]+):[^:]*:/\1:!:/' "$STAGE/etc/shadow" "$STAGE/etc/gshadow"

echo "== 2. rootfs tar (zstd) =="
rm -f "$OUT/vaca-os-rootfs-20270101.tar.zst"
tar --numeric-owner --acls --xattrs -I 'zstd -T0 -3' -cf "$OUT/vaca-os-rootfs-20270101.tar.zst" -C "$STAGE" .
rm -rf "$STAGE"

fi

echo "== 3. home template =="
S=/tmp/vaca-home-stage
rm -rf "$S"; mkdir -p "$S/Desktop" "$S/.local/share/applications" "$S/.local/share/vassist" "$S/.local/bin" "$S/.config/xfce4" "$S/.config/vaca"
H=/home/vaca
cp -a $H/Desktop/*.desktop "$S/Desktop/"
cp -a $H/Desktop/stuff "$S/Desktop/"
cp -a $H/.local/share/applications/*.desktop "$S/.local/share/applications/"
cp -a $H/.config/autostart "$S/.config/"
cp -a $H/.config/xfce4/. "$S/.config/xfce4/"
cp -a $H/.config/vaca/. "$S/.config/vaca/"
rm -rf "$S/.config/vaca/mail.json" "$S/.config/vaca/mail.secret" "$S/.config/vaca/private-names.txt" "$S/.config/vaca"/llm.json* 2>/dev/null || true
find "$S" \( -name '*.bak-*' -o -name '*.bak' \) -prune -exec rm -rf {} + 2>/dev/null || true
cp -a $H/.local/share/vassist/wallpapers "$S/.local/share/vassist/"
cp -a $H/.local/share/icons "$S/.local/share/"
cp -a $H/.local/share/vaca-apps "$S/.local/share/"
for f in $H/.local/bin/vaca-*; do case "$f" in *.bak-*) ;; *) cp -a "$f" "$S/.local/bin/" ;; esac; done
find "$S" -name '__pycache__' -type d -prune -exec rm -rf {} + 2>/dev/null || true
chown -R "$VUID:$VGID" "$S"
rm -f "$OUT/vaca-os-home-20270101.tar.zst"
tar --numeric-owner -I 'zstd -T0 -3' -cf "$OUT/vaca-os-home-20270101.tar.zst" -C "$S" .
rm -rf "$S"

echo "== 4. checksums =="
cd "$OUT"
sha256sum vaca-os-rootfs-20270101.tar.zst vaca-os-home-20270101.tar.zst vaca-os-winapp-20261221.tar.zst > SHA256SUMS
cat SHA256SUMS
ls -la "$OUT"
echo "== done =="
