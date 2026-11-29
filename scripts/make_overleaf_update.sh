#!/bin/sh
# Builds docs/overleaf_update/: the files of paper/ that differ from the last Overleaf version the user sent
# (BASE, an unzipped copy), at their Overleaf paths, to upload in place of the existing ones.
# Only files that exist in BASE are compared (plus EXTRA paths, relative to paper/, for new files).
# Usage: scripts/make_overleaf_update.sh BASE [EXTRA ...]
set -e
cd "$(dirname "$0")/.."
BASE=$1; shift
OUT=docs/overleaf_update
rm -rf "$OUT" && mkdir -p "$OUT"
(cd "$BASE" && find . -type f \( -name '*.tex' -o -name '*.bib' -o -name '*.pdf' -o -name '*.png' -o -name '*.sty' -o -name '*.cls' \) \
   ! -name 'main.pdf' | sed 's|^\./||') | while read -r f; do
  if [ -f "paper/$f" ] && ! cmp -s "paper/$f" "$BASE/$f"; then
    mkdir -p "$OUT/$(dirname "$f")" && cp "paper/$f" "$OUT/$f"
  fi
done
for f in "$@"; do mkdir -p "$OUT/$(dirname "$f")" && cp "paper/$f" "$OUT/$f"; done
rm -f docs/overleaf_update.zip
if [ -n "$(ls -A "$OUT")" ]; then (cd "$OUT" && zip -qr ../overleaf_update.zip .); else echo "(no differences: Overleaf is up to date)"; fi
find "$OUT" -type f | sort
