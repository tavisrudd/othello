#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/../../.."
d=notes/C1555/graph
tmp=$(mktemp -d)
trap 'rm -f "$tmp/enum" "$tmp/rows"; rmdir "$tmp"' EXIT
cc -O3 notes/C1322/computational-audit/fixed-lines/enumlines.c -o "$tmp/enum"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
timeout 12m choom -n 1000 -- sage -python "$d/measure.py" "$tmp/enum" "${ERGODIS_RPC:-$HOME/.cache/ergodis/target/ergodis/release/ergodis-rpc}" > "$tmp/rows"
case "${1:-check}" in
 generate) cp "$tmp/rows" "$d/rows.json";;
 check) cmp "$tmp/rows" "$d/rows.json";;
 *) exit 2;;
esac
