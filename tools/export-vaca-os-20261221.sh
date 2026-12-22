#!/bin/bash
# Export the live Vaca OS as installable archives for Hugging Face.
set -euo pipefail
OUT=/mnt/4tb/vaca-os/export
mkdir -p "$OUT"
VUID=$(id -u vaca); VGID=$(id -g vaca)

echo "== 1. rootfs tar (zstd) =="
rm -f "$OUT/vaca-os-rootfs-20261221.tar.zst"
tar --numeric-owner --acls --xattrs -I 'zstd -T0 -3' \
  -cf "$OUT/vaca-os-rootfs-20261221.tar.zst" \
  -C / \
  --exclude=./proc --exclude=./sys --exclude=./dev --exclude=./run --exclude=./tmp \
  --exclude=./mnt --exclude=./media --exclude=./lost+found --exclude=./snap --exclude=./home --exclude=./root \
  --exclude=./var/lib/vassist --exclude=./var/lib/snapd --exclude=./var/lib/flatpak --exclude=./var/lib/dkms --exclude=./var/lib/plocate \
  --exclude=./var/lib/vaca/phone-photos --exclude=./var/lib/vaca/phone-history.json \
  --exclude=./var/cache --exclude=./var/log --exclude=./var/tmp --exclude=./var/backups --exclude=./var/lib/apt/lists \
  --exclude=./var/lib/bluetooth \
  --exclude=./usr/src \
  --exclude=./boot/grub/grub.cfg --exclude=./boot/grub/grubenv \
  --exclude=./etc/fstab --exclude=./etc/machine-id --exclude=./etc/netplan \
  --exclude=./etc/NetworkManager/system-connections \
  --exclude='./etc/ssh/ssh_host_*' \
  --exclude='./usr/local/bin/*.bak-*' \
  --exclude=./swapfile --exclude=./swap.img \
  .

echo "== 2. home template =="
S=/tmp/vaca-home-stage
rm -rf "$S"; mkdir -p "$S/Desktop" "$S/.local/share/applications" "$S/.local/share/vassist" "$S/.local/bin" "$S/.config/xfce4" "$S/.config/vaca"
H=/home/vaca
cp -a $H/Desktop/*.desktop "$S/Desktop/"
cp -a $H/Desktop/stuff "$S/Desktop/"
cp -a $H/.local/share/applications/*.desktop "$S/.local/share/applications/"
cp -a $H/.config/autostart "$S/.config/"
cp -a $H/.config/xfce4/. "$S/.config/xfce4/"
cp -a $H/.config/vaca/. "$S/.config/vaca/"
rm -f "$S/.config/vaca/mail.json" "$S/.config/vaca/mail.secret" "$S/.config/vaca/private-names.txt" "$S/.config/vaca"/llm.json* "$S/.config/vaca"/*.bak-*
cp -a $H/.local/share/vassist/wallpapers "$S/.local/share/vassist/"
cp -a $H/.local/share/icons "$S/.local/share/"
cp -a $H/.local/share/vaca-apps "$S/.local/share/"
for f in $H/.local/bin/vaca-*; do case "$f" in *.bak-*) ;; *) cp -a "$f" "$S/.local/bin/" ;; esac; done
chown -R "$VUID:$VGID" "$S"
rm -f "$OUT/vaca-os-home-20261221.tar.zst"
tar --numeric-owner -I 'zstd -T0 -3' -cf "$OUT/vaca-os-home-20261221.tar.zst" -C "$S" .

echo "== 3. wine apps (winapp) =="
rm -f "$OUT/vaca-os-winapp-20261221.tar.zst"
tar --numeric-owner -I 'zstd -T0 -3' -cf "$OUT/vaca-os-winapp-20261221.tar.zst" \
  -C /home/vaca/.local/share/vaca winapp

echo "== 4. checksums =="
cd "$OUT"
sha256sum vaca-os-rootfs-20261221.tar.zst vaca-os-home-20261221.tar.zst vaca-os-winapp-20261221.tar.zst > SHA256SUMS
ls -la "$OUT"
echo "== done =="
