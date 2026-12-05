#!/usr/bin/env bash
# Compile with the same rustc that produced ERGODIS_RLIB.
set -euo pipefail
cd "$(dirname "$0")"
: "${ERGODIS_RLIB:?Set ERGODIS_RLIB to the public Ergodis library built in its Nix shell}"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
flags=(--edition=2024 -C panic=abort -L "dependency=$(dirname "$ERGODIS_RLIB")" --extern "ergodis=$ERGODIS_RLIB")
rustc "${flags[@]}" -O dyadic.rs -o "$work/dyadic"
python3 check_dyadic.py "$work/dyadic" | cmp - ../data/dyadic.txt
rustc "${flags[@]}" rank.rs -o "$work/rank"
python3 family.py "$work/rank" | cmp - ../data/family.txt
rustc "${flags[@]}" -O ../stage4-marking/marking.rs -o "$work/marking"
"$work/marking" | cmp - ../data/marking.txt
