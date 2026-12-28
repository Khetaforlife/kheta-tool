#!/bin/bash
# Builds kheta-tool_<version>_all.deb (Debian, Ubuntu, Linux Mint, Pop!_OS ...). Needs: dpkg-deb (dpkg-dev).
# Usage: packaging/linux/build_deb.sh [output-dir]      (run from anywhere; uses the repository it lives in)
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
OUT="${1:-$ROOT/dist-linux}"
VERSION="$(sed -n 's/.*__version__ *= *"\(.*\)".*/\1/p' "$ROOT/kheta_tool.py" | head -1)"
[ -n "$VERSION" ] || { echo "version not found"; exit 1; }
PKG="kheta-tool"
STAGE="$(mktemp -d)"; trap 'rm -rf "$STAGE"' EXIT
D="$STAGE/${PKG}_${VERSION}_all"

install -d "$D/DEBIAN" "$D/usr/lib/kheta-tool" "$D/usr/bin" "$D/usr/share/applications" \
  "$D/usr/lib/udev/rules.d" "$D/usr/share/doc/$PKG"
# program: everything except Windows-only modules and caches
( cd "$ROOT" && tar --exclude='__pycache__' --exclude='*.pyc' -cf - kheta_tool.py ) | tar -xf - -C "$D/usr/lib/kheta-tool"
install -m 0644 "$ROOT/data/gamecontrollerdb.txt" "$D/usr/lib/kheta-tool/gamecontrollerdb.txt"
install -m 0755 "$HERE/kheta-tool" "$D/usr/bin/kheta-tool"
install -m 0644 "$HERE/kheta-tool.desktop" "$D/usr/share/applications/kheta-tool.desktop"
install -m 0644 "$HERE/70-kheta-tool.rules" "$D/usr/lib/udev/rules.d/70-kheta-tool.rules"
for s in 48 128 256; do
  install -Dm 0644 "$HERE/icons/kheta-tool-$s.png" "$D/usr/share/icons/hicolor/${s}x${s}/apps/kheta-tool.png"
done
install -m 0644 "$ROOT/README.md" "$ROOT/THIRD_PARTY_NOTICES.md" "$D/usr/share/doc/$PKG/"
install -m 0644 "$ROOT/LICENSE" "$D/usr/share/doc/$PKG/copyright"
install -m 0644 "$ROOT/installer/licenses/SDL3-and-GameControllerDB.txt" "$ROOT/installer/licenses/RetroArch-joypad-autoconfig.txt" "$D/usr/share/doc/$PKG/"
find "$D" -type d -exec chmod 0755 {} +
find "$D/usr/lib/kheta-tool" -type f -exec chmod 0644 {} +
chmod 0755 "$D/usr/lib/kheta-tool/kheta_tool.py"

SIZE="$(du -sk "$D" | cut -f1)"
cat > "$D/DEBIAN/control" <<CTRL
Package: $PKG
Version: $VERSION
Section: utils
Priority: optional
Architecture: all
Maintainer: Khetaforlife <353056575+Khetaforlife@users.noreply.github.com>
Installed-Size: $SIZE
Depends: python3 (>= 3.10), python3-pyside6.qtcore, python3-pyside6.qtgui, python3-pyside6.qtwidgets, python3-hid, python3-psutil, pulseaudio-utils
Recommends: libsdl3-0, playerctl, steam-devices, openrgb, x11-xserver-utils, python3-evdev, python3-bleak, pipewire-bin, wireplumber, lm-sensors, pciutils, usbutils, xdotool | wtype, pkexec | policykit-1
Homepage: https://github.com/Khetaforlife/kheta-tool
Description: Peripheral controller: lighting, sound, macros and system monitor
 Kheta Tool controls the lighting and settings of supported keyboards, mice and
 headsets, shows the PC's hardware, temperatures and power use (also as an
 on-screen display above games), records macros and button remaps for any
 keyboard and mouse, and provides a 10-band system equalizer (PipeWire).
 .
 Hungarian interface. Written by Khetaforlife, MIT licensed.
 .
 Kheta Tool egy periféria-vezérlő: világítás, hang, makrók, rendszerfigyelő és
 fogyasztásmérő, magyar felülettel.
CTRL

cat > "$D/DEBIAN/postinst" <<'POST'
#!/bin/sh
set -e
if [ "$1" = configure ]; then
  python3 -m compileall -q /usr/lib/kheta-tool >/dev/null 2>&1 || true
  if command -v udevadm >/dev/null 2>&1; then
    udevadm control --reload-rules >/dev/null 2>&1 || true
    udevadm trigger --subsystem-match=hidraw >/dev/null 2>&1 || true
  fi
  command -v gtk-update-icon-cache >/dev/null 2>&1 && gtk-update-icon-cache -q -t -f /usr/share/icons/hicolor >/dev/null 2>&1 || true
  command -v update-desktop-database >/dev/null 2>&1 && update-desktop-database -q /usr/share/applications >/dev/null 2>&1 || true
fi
exit 0
POST
cat > "$D/DEBIAN/postrm" <<'POSTRM'
#!/bin/sh
set -e
case "$1" in
  remove|purge)
    rm -rf /usr/lib/kheta-tool/__pycache__ 2>/dev/null || true
    command -v udevadm >/dev/null 2>&1 && udevadm control --reload-rules >/dev/null 2>&1 || true
    ;;
esac
exit 0
POSTRM
chmod 0755 "$D/DEBIAN/postinst" "$D/DEBIAN/postrm"

mkdir -p "$OUT"
dpkg-deb --build --root-owner-group "$D" "$OUT/${PKG}_${VERSION}_all.deb" >/dev/null
echo "$OUT/${PKG}_${VERSION}_all.deb"
