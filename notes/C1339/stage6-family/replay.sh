#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
scratch="$HOME/.cache/ergodis/target/othello-c1339"
mkdir -p "$scratch"
work=$(mktemp -d "$scratch/family-probe.XXXXXXXX")
trap 'rm -r -- "$work"' EXIT
sha256sum --quiet --strict -c SHA256SUMS
rustc --edition=2024 -C panic=abort -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" ../inertia-at-11/native.rs -o "$work/rank"
python3 check.py "$work/rank" | tee "$work/observed"
cmp certificate.txt "$work/observed"
