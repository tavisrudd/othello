#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
library=${ERGODIS_RLIB:?set ERGODIS_RLIB to the compiled Ergodis library}
geometry=${PENCIL_GEOMETRY:-../geometry/eleven_singular.py}
export PENCIL_GEOMETRY="$(realpath -- "$geometry")"
runner=$(mktemp "${TMPDIR:-/tmp}/pencil-native.XXXXXXXX")
trap 'rm -f -- "$runner"' EXIT
rustc --edition=2024 -O "$(dirname -- "$geometry")/eleven_rank.rs" \
    --extern "ergodis=$library" -L "dependency=$(dirname -- "$library")" -o "$runner"
uv run --no-project --with python-flint==0.9.0 python pencil.py native "$runner" | cmp - pencil-native.txt
cat pencil-native.txt
