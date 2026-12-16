#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -f "$work/enum" "$work/rows.json"; rmdir "$work"' EXIT
cc -O3 enumlines.c -o "$work/enum"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sage -python measure.py "$work/enum" > "$work/rows.json"
cmp "$work/rows.json" rows.json
