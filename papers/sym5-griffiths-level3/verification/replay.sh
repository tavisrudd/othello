#!/usr/bin/env bash
# Replay of every computation cited in sym5_griffiths_level3.tex.  Checks the hashes of all inputs, regenerates
# every output into a temporary directory and compares it byte for byte with the shipped file.
# Nothing is written into this directory.  Runs from this directory alone.
# Usage:  nix shell nixpkgs#gap nixpkgs#pari nixpkgs#python3 --command bash replay.sh
# Tools: GAP, PARI/GP, python3 (standard library), sha256sum, cmp.  Runtime about four minutes
# (lettersearch.gp about two, ysearch.gp about one).
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
for c in gap gp python3 sha256sum cmp; do
  command -v "$c" >/dev/null || { echo "replay.sh: '$c' not on PATH" >&2; exit 1; }
done
(cd rszb-data && sha256sum --quiet -c SHA256SUMS)
(cd level3-inputs && sha256sum --quiet -c SHA256SUMS)
sha256sum --quiet -c SHA256SUMS
tmp=$(mktemp -d); trap 'rm -rf -- "$tmp"' EXIT
python3 -I extract.py "$tmp/inputs.g"; cmp "$tmp/inputs.g" inputs.g
gap -q --quitonbreak rszb3.g < /dev/null 2>/dev/null | grep -v '^#I' > "$tmp/rszb3.txt"; cmp "$tmp/rszb3.txt" rszb3.txt
gap -q --quitonbreak row2.g < /dev/null 2>/dev/null | grep -v '^#I' > "$tmp/row2.txt"; cmp "$tmp/row2.txt" row2.txt
gp -q row2.gp < /dev/null > "$tmp/row2-gp.txt"; cmp "$tmp/row2-gp.txt" row2-gp.txt
gp -q lettermodel.gp < /dev/null > "$tmp/lettermodel.txt"; cmp "$tmp/lettermodel.txt" lettermodel.txt
gp -q jtest.gp < /dev/null > "$tmp/jtest.txt"; cmp "$tmp/jtest.txt" jtest.txt
gp -q -D parisizemax=2G ysearch.gp < /dev/null > "$tmp/ysearch.txt"; cmp "$tmp/ysearch.txt" ysearch.txt
gp -q lettersearch.gp < /dev/null > "$tmp/lettersearch.txt"; cmp "$tmp/lettersearch.txt" lettersearch.txt
echo "replay: all outputs reproduced"
