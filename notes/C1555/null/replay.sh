#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../../.."
d=notes/C1555/null
tmp=$(mktemp -d)
trap 'rm -f "$tmp/enum" "$tmp/output"; rmdir "$tmp"' EXIT
cc -O3 notes/C1322/computational-audit/fixed-lines/enumlines.c -o "$tmp/enum"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
timeout 120 sage -python "$d/replay.py" "$tmp/enum" "${ERGODIS_RPC:-$HOME/.cache/ergodis/target/ergodis/release/ergodis-rpc}" > "$tmp/output"
case "${1:-check}" in
 generate) cp "$tmp/output" "$d/control.json";;
 check) cmp "$tmp/output" "$d/control.json"; sha256sum --quiet -c "$d/SHA256SUMS";;
 *) exit 2;;
esac
