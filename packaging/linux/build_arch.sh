#!/bin/bash
# Builds kheta-tool-<version>-1-any.pkg.tar.zst from the working tree (Arch, Manjaro, EndeavourOS ...).
# Needs: base-devel (makepkg). Run as a normal user (makepkg refuses root).
# Usage: packaging/linux/build_arch.sh [output-dir]
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
OUT="${1:-$ROOT/dist-linux}"
VERSION="$(sed -n 's/.*__version__ *= *"\(.*\)".*/\1/p' "$ROOT/kheta/__init__.py" | head -1)"
W="$(mktemp -d)"; trap 'rm -rf "$W"' EXIT
mkdir -p "$W/kheta-tool-$VERSION"
( cd "$ROOT" && tar --exclude='__pycache__' --exclude='.git' --exclude='dist*' --exclude='build*' -cf - . ) | tar -xf - -C "$W/kheta-tool-$VERSION"
tar -czf "$W/kheta-tool-$VERSION.tar.gz" -C "$W" "kheta-tool-$VERSION"
sed -e "s|^pkgver=.*|pkgver=$VERSION|" \
    -e "s|^source=.*|source=(\"kheta-tool-$VERSION.tar.gz\")|" \
    -e "s|^sha256sums=.*|sha256sums=('SKIP')|" "$HERE/PKGBUILD" > "$W/PKGBUILD"
( cd "$W" && PKGDEST="$W/out" makepkg -f --nodeps --noconfirm >/dev/null )
mkdir -p "$OUT"; cp "$W"/out/*.pkg.tar.* "$OUT/"; ls "$OUT"/kheta-tool-*.pkg.tar.*
