#!/usr/bin/env bash
# Enter nix develop ~/src/ergodis/nix. GP 2.17.3 is required separately.
set -euo pipefail
cd "$(dirname "$0")"
: "${GP:=gp}" "${ERGODIS_RLIB:?supply the matching public Ergodis rlib}"
sha256sum --strict --quiet -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
(ulimit -v 1000000; timeout 120s "$GP" -fq -s 320M action.gp) > "$work/action-log"
grep -E '^(generator|permutation) ' "$work/action-log" | cmp - action.txt
rustc --edition=2024 -C panic=abort -O -C lto=thin \
    -L "dependency=$(dirname "$ERGODIS_RLIB")" --extern "ergodis=$ERGODIS_RLIB" \
    rank.rs -o "$work/rank"
python3 matrices.py action.txt rows.txt | "$work/rank" | tee "$work/ranks.txt"
cmp ranks.txt "$work/ranks.txt"
