#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lib="$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"
if [[ -n "$(printenv ERGODIS_RLIB)" ]]; then
    lib="$ERGODIS_RLIB"
fi
work=$(mktemp -d)
trap 'rm -r -- "$work"' EXIT
rustc --edition=2024 -C panic=abort -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" native.rs -o "$work/rank"
sha256sum --quiet --strict -c SHA256SUMS
python3 check.py "$work/rank" > "$work/observed"
cmp certificate.txt "$work/observed"
cat "$work/observed"
