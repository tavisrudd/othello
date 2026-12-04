#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lib="$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
rustc --edition=2024 -O -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" fibres.rs -o "$tmp/fibres"
"$tmp/fibres" > "$tmp/output"
cmp output.txt "$tmp/output"
sha256sum -c SHA256SUMS
