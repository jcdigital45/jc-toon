#!/usr/bin/env bash
# Fabrique le paquet « JC Toon pour Gemini » : SKILL.md + jc-toon-kit.zip + GUIDE_GEMINI.md, réunis dans jc-toon-gemini.zip
set -euo pipefail
ICI="$(cd "$(dirname "$0")" && pwd)"; SORTIE="${1:-$ICI/out/paquet}"
rm -rf "$SORTIE" && mkdir -p "$SORTIE/tmp/jc-toon"
cd "$ICI" && git ls-files | grep -v -e '^out/' | while read -r f; do mkdir -p "$SORTIE/tmp/jc-toon/$(dirname "$f")"; cp "$f" "$SORTIE/tmp/jc-toon/$f"; done
(cd "$SORTIE/tmp" && zip -qr ../jc-toon-kit.zip jc-toon)
cp SKILL.md GUIDE_GEMINI.md "$SORTIE/" && rm -rf "$SORTIE/tmp"
(cd "$SORTIE" && zip -q jc-toon-gemini.zip SKILL.md GUIDE_GEMINI.md jc-toon-kit.zip)
ls -lh "$SORTIE"
