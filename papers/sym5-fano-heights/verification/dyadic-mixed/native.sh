#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
work=$1
lib=${ERGODIS_RLIB:?set ERGODIS_RLIB to the compiler-matched Ergodis rlib}
compiler=$(rustc -vV)
[[ "$compiler" == *"release: 1.95.0"* && "$compiler" == *"commit-hash: 59807616e1fa2540724bfbac14d7976d7e4a3860"* ]] || { echo "Use pinned Rust 1.95.0; got ${compiler%%$'\n'*}" >&2; exit 1; }
test -f "$lib" && [[ $(sha256sum < "$lib") == '7621f6eade8a63206b18fd955977d549ccd8a754b183ac42c902ec38082ee066  -' ]] || { echo 'Missing Ergodis rlib or SHA-256 mismatch.' >&2; exit 1; }
rustc --edition=2024 -O -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" ../geometry/rank.rs -o "$work/rank"
python3 ranks.py --driver "$work/rank" --rows "$work/rows"
