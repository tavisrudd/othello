#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
bin=${BIN:-$HOME/.cache/ergodis/target/ergodis-private/release/deps/ergodis_tools-ea85a802467d449a}
case "$1" in
 -8) model=0,0,0,-756,3267; n=4960922981584896; b3=1; b29=1,1; m=990000000;;
 *) exit 2;;
esac
tmp=$(mktemp -d)
trap 'rm -f "$tmp/data" "$tmp/value" "$tmp/cert"; rmdir "$tmp"' EXIT
cat > "$tmp/data" <<EOF
m 5
conductor $n
root_number 1
gamma -2,-1,-1,0,0,1
bad 2 1
bad 3 $b3
bad 29 $b29
provenance PARI/GP 2.17.3 lfunsympow and lfuneuler, C1555 twist $1
EOF
args=(--curve "$model" --local "$tmp/data" --cutoff "$m" --twice-s 6 --smoothing 1 --bits 3 --threads 6)
case "${2:-check}" in
 generate)
  nice -n 10 choom -n 1000 -- "$bin" symmetric-power-l value "${args[@]}" --certificate "$tmp/cert" > "$tmp/value"
  cp -- "$tmp/cert" "$1.cert"
  sed -E '/^seconds /d; s@^certificate=[^ ]+ @certificate= @' "$tmp/value" > "$1.txt";;
 check)
  nice -n 10 choom -n 1000 -- "$bin" symmetric-power-l check "${args[@]}" --certificate "$PWD/$1.cert" --verify-traces;;
 *) exit 2;;
esac
