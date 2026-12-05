#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --strict --quiet -c SHA256SUMS
library=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
rustc --edition=2024 -C panic=abort -L "dependency=$(dirname "$library")" --extern "ergodis=$library" ../../C1339/inertia-at-11/native.rs -o "$work/rank"
python3 check.py "$work/rank" | cmp - certificate.txt
