#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -r -- "$work"' EXIT
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
rustc --edition=2024 -C panic=abort -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" pivots.rs -o "$work/native"
uv run --with python-flint==0.9.0 python check.py "$work/native" > "$work/out"
if [[ "${1:-}" == --record ]]; then cp "$work/out" certificate.txt; else sha256sum --quiet -c SHA256SUMS; cmp "$work/out" certificate.txt; fi
cat "$work/out"
