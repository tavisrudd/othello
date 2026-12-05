#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../../.."
: "${GP:=gp}"
: "${ERGODIS_RLIB:?Set ERGODIS_RLIB to a public Ergodis rlib from the pinned compiler}"
: "${TIMEOUT_SECONDS:=180}"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
rustc --edition=2024 -C panic=abort -O -C lto=thin -L "dependency=$(dirname "$ERGODIS_RLIB")" \
    --extern "ergodis=$ERGODIS_RLIB" notes/C1347/census/orbits.rs -o "$work/orbits"
"$work/orbits" | cmp - notes/C1347/census/orbits.txt
python3 notes/C1347/census/check_tables.py
python3 notes/C1347/census/check_bound.py
for name in good check; do
    (ulimit -v 1800000; timeout "${TIMEOUT_SECONDS}s" "$GP" -fq -s 256M "notes/C1347/census/$name.gp") > "$work/$name.out"
    cmp "$work/$name.out" "notes/C1347/census/$name.out"
done
printf '%s\n' 'full census and degree-48 cross-check match'
