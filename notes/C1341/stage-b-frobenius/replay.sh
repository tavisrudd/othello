#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lib="$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"
if [[ -n "$(printenv ERGODIS_RLIB)" ]]; then
    lib="$ERGODIS_RLIB"
fi
work=$(mktemp -d)
trap 'rm -r -- "$work"' EXIT
sha256sum --quiet --strict -c SHA256SUMS
rustc --edition=2024 -O -C panic=abort -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" count.rs -o "$work/count"
"$work/count" > "$work/counts"
cmp raw-counts.txt "$work/counts"
python3 check.py "$work/counts" > "$work/certificate"
cmp certificate.txt "$work/certificate"
cat "$work/certificate"
