#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
library=$(realpath "${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis-private/debug/deps/libergodis-9c2c036edc8169f1.rlib"}")
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
rustc --edition=2024 -O -L "dependency=$(dirname "$library")" --extern "ergodis=$library" ranks.rs -o "$scratch/ranks"
"$scratch/ranks"
PYTHONWARNINGS=ignore uv run --with sympy==1.14.0 python probe.py
