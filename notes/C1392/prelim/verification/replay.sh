#!/usr/bin/env bash
# C1392 replay: checks hashes, regenerates every output into a temporary directory and compares it
# byte for byte with the tracked file.  Nothing is written into the tree.
# Usage (from the repository root):
#   nix shell nixpkgs#gap nixpkgs#pari nixpkgs#python3 --command bash notes/C1392/bundle/replay.sh
# Runtime: about four minutes (lettersearch.gp about two, ysearch.gp about one).
set -euo pipefail
cd -- "$(git rev-parse --show-toplevel)"
B=notes/C1392/bundle
for c in gap gp python3 sha256sum cmp; do
  command -v "$c" >/dev/null || { echo "replay.sh: '$c' not on PATH" >&2; exit 1; }
done
(cd notes/C1392/rszb-data && sha256sum --quiet -c SHA256SUMS)
(cd "$B" && sha256sum --quiet -c SHA256SUMS)
(cd papers/sym5-griffiths-exceptional/verification/level3 && sha256sum --quiet -c SHA256SUMS)
tmp=$(mktemp -d); trap 'rm -rf -- "$tmp"' EXIT
python3 -I "$B/extract.py" "$tmp/inputs.g"; cmp "$tmp/inputs.g" "$B/inputs.g"
gap -q "$B/rszb3.g" 2>/dev/null | grep -v '^#I' > "$tmp/rszb3.txt"; cmp "$tmp/rszb3.txt" "$B/rszb3.txt"
gp -q "$B/jtest.gp" > "$tmp/jtest.txt"; cmp "$tmp/jtest.txt" "$B/jtest.txt"
gp -q -D parisizemax=2G "$B/ysearch.gp" > "$tmp/ysearch.txt"; cmp "$tmp/ysearch.txt" "$B/ysearch.txt"
gp -q "$B/lettersearch.gp" > "$tmp/lettersearch.txt"; cmp "$tmp/lettersearch.txt" "$B/lettersearch.txt"
echo "C1392 replay: all outputs reproduced"
