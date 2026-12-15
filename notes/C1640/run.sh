#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bin=${BIN:-$HOME/.cache/ergodis/target/ergodis-private/release/deps/ergodis_tools-ea85a802467d449a}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
nix shell nixpkgs#pari --command gp -q -D breakloop=0 check.gp </dev/null > "$tmp/params" 2>"$tmp/err"
if test -s "$tmp/err"; then head -4 "$tmp/err"; exit 1; fi
args=(--curve 0,0,0,-696,-7108 --local "$PWD/minus3.local" --cutoff 16000000 --twice-s 6 --smoothing 1 --bits 3 --threads 4)
tool=(nice -n 10 choom -n 1000 -- "$bin" symmetric-power-l)
"${tool[@]}" value "${args[@]}" --certificate "$tmp/seed.cert" > "$tmp/value"
sed -E '/^seconds /d; s@^certificate=[^ ]+ @certificate= @' "$tmp/value" > "$tmp/seed.txt"
"${tool[@]}" check "${args[@]}" --certificate "$tmp/seed.cert" --verify-traces
case "${1:---check}" in
 --write) cp "$tmp"/{params,seed.txt,seed.cert} ./;;
 --check) for f in params seed.txt seed.cert; do cmp "$f" "$tmp/$f"; done
          sha256sum --quiet -c SHA256SUMS;;
 *) exit 2;;
esac
