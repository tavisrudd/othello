#!/usr/bin/env bash
# usage: runall.sh OUTDIR   (gp on PATH); runs every (P T NEG) of runs.txt for the three odd classes
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
out=$1; mkdir -p "$out"
while read -r P T NEG; do
  for rep in 014532 104523 123450; do
    echo "$P $T $rep $NEG $out/fixed-$P-$T-$NEG-$rep.json"
  done
done < "$here/runs.txt" | xargs -P "${JOBS:-8}" -L 1 bash "$here/run_class.sh"
