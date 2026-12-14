#!/bin/bash
# Builds kheta-server-<version>-1-any.pkg.tar.zst (Arch, Manjaro, EndeavourOS ...). Needs base-devel; run as a normal user.
# Usage: packaging/server/build_arch.sh [output-dir]
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
OUT="${1:-$ROOT/dist-linux}"
VERSION="$(sed -n 's/^__version__ *= *"\(.*\)".*/\1/p' "$ROOT/kheta_server.py" | head -1)"
W="$(mktemp -d)"; trap 'rm -rf "$W"' EXIT
cp "$ROOT/kheta_server.py" "$ROOT/LICENSE" "$HERE/kheta-server" "$HERE/kheta-server.service" "$HERE/kheta-server.sysusers" "$HERE/kheta-server.install" "$W/"
sed -e "s|^pkgver=.*|pkgver=$VERSION|" "$HERE/PKGBUILD" > "$W/PKGBUILD"
( cd "$W" && PKGDEST="$W/out" makepkg -f --nodeps --noconfirm >/dev/null )
mkdir -p "$OUT"; cp "$W"/out/*.pkg.tar.* "$OUT/"; ls "$OUT"/kheta-server-*.pkg.tar.*
