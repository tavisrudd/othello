#!/usr/bin/env bash
set -euo pipefail
here=notes/C1349/transfer
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT
rlib=${ERGODIS_RLIB:?set ERGODIS_RLIB to the compatible Ergodis release rlib}
rustc --edition 2024 -C panic=abort -L "dependency=$(dirname "$rlib")" \
  --extern "ergodis=$rlib" "$here/residues.rs" -o "$build/residues"
{
  cat "$here/ranking.gp"
  "$build/residues"
  echo 'print("oriented hits: seed ",seed_count,", negative ",odd_count,", positive nonseed ",#rows);'
  echo 'print("best two by quintic conductor: [N5,N_E,u,z,w,sign23,sign97,[torsion prime,trace,det mod 7],minimal model]");'
  echo 'v=vecsort(Vec(rows));for(i=1,min(2,#v),print(v[i]));'
} | "${GP:-gp}" -fq 2>"$build/errors"
if test -s "$build/errors"; then cat "$build/errors" >&2; exit 1; fi
