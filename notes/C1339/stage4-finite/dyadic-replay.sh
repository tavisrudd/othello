#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
lib="$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"
rustc --edition=2024 -O -C debuginfo=1 -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" dyadic.rs -o "$tmp/dyadic"
python3 check_dyadic.py "$tmp/dyadic" > "$tmp/output"
cmp dyadic-output.txt "$tmp/output"
sha256sum -c dyadic.sha256
