#!/bin/bash
# Builds kheta-server_<version>_all.deb (Debian, Ubuntu ...). Needs dpkg-deb.  Usage: packaging/server/build_deb.sh [output-dir]
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
OUT="${1:-$ROOT/dist-linux}"
VERSION="$(sed -n 's/^__version__ *= *"\(.*\)".*/\1/p' "$ROOT/kheta_server.py" | head -1)"
[ -n "$VERSION" ] || { echo "version not found"; exit 1; }
STAGE="$(mktemp -d)"; trap 'rm -rf "$STAGE"' EXIT
D="$STAGE/kheta-server_${VERSION}_all"
install -d "$D/DEBIAN" "$D/usr/lib/kheta-server" "$D/usr/bin" "$D/lib/systemd/system" "$D/usr/share/doc/kheta-server"
install -m 0644 "$ROOT/kheta_server.py" "$D/usr/lib/kheta-server/kheta_server.py"
install -m 0755 "$HERE/kheta-server" "$D/usr/bin/kheta-server"
install -m 0644 "$HERE/kheta-server.service" "$D/lib/systemd/system/kheta-server.service"
install -m 0644 "$ROOT/LICENSE" "$D/usr/share/doc/kheta-server/copyright"
cat > "$D/DEBIAN/control" <<CTL
Package: kheta-server
Version: $VERSION
Section: admin
Priority: optional
Architecture: all
Depends: python3 (>= 3.8), python3-psutil
Recommends: pciutils
Suggests: docker.io
Maintainer: Khetaforlife <noreply@users.noreply.github.com>
Homepage: https://github.com/Khetaforlife/kheta-tool
Description: server monitoring agent with API keys and a terminal view for several machines
 Load, memory, disks, network, temperatures, services, Docker, pending updates and an
 internet speed test; a read-only HTTP API protected by API keys; "kheta-server watch" shows
 this machine and every linked machine in one terminal view.
CTL
cat > "$D/DEBIAN/postinst" <<'POST'
#!/bin/sh
set -e
if [ "$1" = configure ]; then
  getent group kheta-server >/dev/null || addgroup --system kheta-server >/dev/null
  getent passwd kheta-server >/dev/null || adduser --system --ingroup kheta-server --no-create-home --home /nonexistent --shell /usr/sbin/nologin kheta-server >/dev/null
  install -d -m 750 -o kheta-server -g kheta-server /etc/kheta-server
  if [ ! -f /etc/kheta-server/config.json ]; then
    su -s /bin/sh kheta-server -c "/usr/bin/kheta-server --config /etc/kheta-server/config.json init" >/dev/null 2>&1 || true
    /usr/bin/kheta-server --config /etc/kheta-server/config.json config set log_dir /var/log/kheta-server >/dev/null 2>&1 || true
    chown kheta-server:kheta-server /etc/kheta-server/config.json 2>/dev/null || true
    chmod 640 /etc/kheta-server/config.json 2>/dev/null || true
  fi
  python3 -m compileall -q /usr/lib/kheta-server >/dev/null 2>&1 || true
  if [ -d /run/systemd/system ]; then
    systemctl daemon-reload >/dev/null 2>&1 || true
    systemctl enable kheta-server >/dev/null 2>&1 || true
    systemctl restart kheta-server >/dev/null 2>&1 || true
  fi
  echo "Kheta Server telepitve es fut. Alapbol semmi nem erheto el kivulrol (Tailscale-lel csak a Tailscale-cimen). Mas gepek eleresehez: sudo kheta-server expose tailscale | API-kulcs: sudo kheta-server key show | elo nezet: sudo kheta-server watch"
fi
exit 0
POST
cat > "$D/DEBIAN/prerm" <<'PRE'
#!/bin/sh
set -e
if [ "$1" = remove ] && [ -d /run/systemd/system ]; then
  systemctl disable --now kheta-server >/dev/null 2>&1 || true
fi
exit 0
PRE
cat > "$D/DEBIAN/postrm" <<'POSTRM'
#!/bin/sh
set -e
if [ "$1" = purge ]; then
  rm -rf /etc/kheta-server /var/log/kheta-server
  deluser --system kheta-server >/dev/null 2>&1 || true
fi
rm -rf /usr/lib/kheta-server/__pycache__ 2>/dev/null || true
exit 0
POSTRM
chmod 0755 "$D/DEBIAN/postinst" "$D/DEBIAN/prerm" "$D/DEBIAN/postrm"
mkdir -p "$OUT"
dpkg-deb --root-owner-group --build "$D" "$OUT/kheta-server_${VERSION}_all.deb" >/dev/null
ls "$OUT"/kheta-server_*_all.deb
