#!/usr/bin/env bash
set -euo pipefail
dir=notes/C1639/five
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
nix shell nixpkgs#pari --command taskset -c 0-1 gp -q -D breakloop=0 "$dir/special.gp" </dev/null > "$tmp/value" 2>"$tmp/log" || { head -5 "$tmp/log"; exit 1; }
if test -s "$tmp/log"; then head -5 "$tmp/log"; exit 1; fi
python3 -I - "$tmp/value" <<'PY'
import json, sys
data=json.load(open(sys.argv[1]))
old=json.load(open("notes/C1416/bundle/traces_p5_collision.json"))
assert [row[-1] for row in data["rows"]] == old["traces_m5"]
assert [[m,d,q,n,k,t] for d,q,n,k,m,t in data["rows"]] == [row for row in old["rows"] if row[0]==5]
PY
case "${1:---check}" in
--write) cp "$tmp/value" "$dir/special.json";;
--check) cmp "$tmp/value" "$dir/special.json"; sha256sum --quiet -c "$dir/SHA256SUMS";;
*) exit 2;;
esac
