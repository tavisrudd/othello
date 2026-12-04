#!/usr/bin/env bash
# Run in the Ergodis Nix compiler shell; ERGODIS_RLIB names a compatible build.
set -euo pipefail
cd "$(dirname "$0")"
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
flags=(--edition=2024 -O -C panic=abort -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib")
rustc "${flags[@]}" hensel_ramified.rs -o "$scratch/marked"
"$scratch/marked" --segre-offsets > "$scratch/offsets"
awk '/^component |^node-pair /' "$scratch/offsets" > "$scratch/incidences"
cmp marked-incidences.txt "$scratch/incidences"
awk -f squares.awk "$scratch/incidences" > "$scratch/squares"
test "$(wc -l < "$scratch/squares")" -eq 45
echo 'Reconstructed all marked components and 45 reciprocal squares.'
case "${1:---offsets}" in
  --offsets) ;;
  --full)
    rustc "${flags[@]}" full.rs -o "$scratch/full"
    choom -n 1000 -- "$scratch/full" "${HEIGHT_WORKERS:-1}" < "$scratch/squares" > "$scratch/rows"
    xz -dc ../data/full-anchors.txt.xz | cmp - "$scratch/rows"
    python3 full_check.py "$scratch/rows" --squares "$scratch/squares"
    ;;
  *) exit 2 ;;
esac
