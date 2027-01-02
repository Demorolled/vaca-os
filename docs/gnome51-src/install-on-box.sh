#!/bin/bash
# install-on-box.sh — put the GNOME 51 Vaca changes on the box (run as root
# from /home/vaca/gnome51 on the box). Every replaced file keeps a backup
# named .bak-20270101-gnome51.
set -e
SRC=${SRC:-/home/vaca/gnome51}
STAMP=bak-20270101-gnome51

backup() {
  [ -e "$1" ] || return 0
  [ -e "$1.$STAMP" ] || cp -a "$1" "$1.$STAMP"
}

for f in vaca-session vaca-session-page vaca-wall vaca-theme vassist-phone; do
  backup /usr/local/bin/$f
done
for f in vaca-session-page.new vaca-wall.new vaca-theme.new vassist-phone.new; do
  src=$f; dst=${f%.new}
  install -m 755 -o root -g root "$SRC/$src" "/usr/local/bin/$dst"
done
install -m 755 -o root -g root "$SRC/vaca-session" /usr/local/bin/vaca-session
install -m 755 -o root -g root "$SRC/vaca-gnome-setup" /usr/local/bin/vaca-gnome-setup

install -m 644 -o root -g root "$SRC"/sessions/vaca-gnome-*.desktop /usr/share/wayland-sessions/
install -m 644 -o root -g root "$SRC/applications/vaca-os-apps.desktop" /usr/share/applications/

for f in vaca-picom vaca-wm-keep vaca-display-2k; do
  backup /home/vaca/.config/autostart/$f.desktop
  install -m 644 -o vaca -g vaca "$SRC/autostart/$f.desktop" /home/vaca/.config/autostart/$f.desktop
done
install -m 644 -o vaca -g vaca "$SRC/applications/vaca-os-apps.desktop" /home/vaca/.local/share/applications/vaca-os-apps.desktop

systemctl restart vassist-phone.service 2>/dev/null || true
echo "installed"
