#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bin=${BIN:-$HOME/.cache/ergodis/target/ergodis-private/release/deps/ergodis_tools-ea85a802467d449a}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
args=(--curve 0,0,0,-696,-7108 --local "$PWD/minus3.local" --cutoff 24000000 --twice-s 6 --derivative-order 2 --smoothing 1 --smoothing 1.125 --bits 3 --threads 4)
tool=(nice -n 10 choom -n 1000 -- "$bin" symmetric-power-l)
"${tool[@]}" value "${args[@]}" --certificate "$tmp/jet.cert" > "$tmp/value"
sed -E '/^seconds /d; s@^certificate=[^ ]+ @certificate= @' "$tmp/value" > "$tmp/jet.txt"
"${tool[@]}" check "${args[@]}" --certificate "$tmp/jet.cert" --verify-traces
case "${1:---check}" in
 --write) cp "$tmp"/{jet.txt,jet.cert} ./;;
 --check) for f in jet.txt jet.cert; do cmp "$f" "$tmp/$f"; done
          sha256sum --quiet -c jet.sha256;;
 *) exit 2;;
esac
