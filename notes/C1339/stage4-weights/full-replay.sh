#!/usr/bin/env bash
# Run from the pinned compiler shell: nix develop ~/src/ergodis/nix -c bash ...
set -euo pipefail
cd "$(dirname "$0")"
mode=${1:---check}
case "$mode" in --check|--generate) ;; *) exit 2;; esac
root="$HOME/.cache/ergodis/target/othello-c1339"
mkdir -p "$root"
scratch=$(mktemp -d "$root/full.XXXXXXXX")
trap 'rm -rf -- "$scratch"' EXIT
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
if [[ "$mode" == --check ]]; then sha256sum -c --quiet full.sha256; fi
rustc --edition=2024 -O -C panic=abort -C debuginfo=1 -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" full.rs -o "$scratch/full"
awk -f squares.awk certificate.txt > "$scratch/squares"
workers=${C1339_WORKERS:-12}
bash idle-launch.sh "$scratch/full" "$workers" < "$scratch/squares" > "$scratch/rows"
if [[ "$mode" == --generate ]]; then
    cat "$scratch/rows"
else
    cmp "$scratch/rows" <(xz -dc full-anchors.txt.xz)
    python3 -B full_check.py "$scratch/rows" > "$scratch/totals"
    cmp "$scratch/totals" full-results.txt
    cat "$scratch/totals"
fi
