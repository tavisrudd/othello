#!/usr/bin/env bash
set -eu
cd -- "$(dirname -- "$0")"
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis-private/debug/deps/libergodis-9c2c036edc8169f1.rlib"}
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
rustc --edition=2024 -O -L "dependency=$(dirname -- "$lib")" --extern "ergodis=$lib" ../inertia-at-11/native.rs -o "$scratch/rank"
uv run --with sympy==1.14.0 python center.py "$scratch/rank" > "$scratch/res"
if [ "${1:-}" = --generate ]; then cat "$scratch/res"; else sha256sum --check --quiet SHA256SUMS && diff -u certificate.txt "$scratch/res"; fi
