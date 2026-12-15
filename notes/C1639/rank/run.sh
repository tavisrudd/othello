#!/usr/bin/env bash
set -euo pipefail
dir=notes/C1639/rank
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
nix shell nixpkgs#pari --command taskset -c 0-2,4 gp -q -D breakloop=0 "$dir/fifth.gp" </dev/null > "$tmp/fifth.json" 2>"$tmp/log" || { head -5 "$tmp/log"; exit 1; }
if test -s "$tmp/log"; then head -5 "$tmp/log"; exit 1; fi
python3 -I "$dir/check.py" "$tmp/fifth.json"
case "${1:---check}" in
--write) cp "$tmp/fifth.json" "$dir/fifth.json";;
--check) cmp "$tmp/fifth.json" "$dir/fifth.json"; sha256sum --quiet -c "$dir/SHA256SUMS";;
*) exit 2;;
esac
