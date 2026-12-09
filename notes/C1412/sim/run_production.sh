#!/usr/bin/env bash
# Production runs for the illustrative switching figure (C1412). Deterministic given the seeds.
set -euo pipefail
B=${B:-/home/tavis/.cache/othello-c1412-sim-target/release/noise-six-sim}
OUT=${OUT:-$(dirname "$0")/production}
mkdir -p "$OUT"
export RAYON_NUM_THREADS=12
for eps in 0.01 0.005 0.0025 0.00125 0.000625 0.0003125; do
  choom -n 1000 -- "$B" --eps "$eps" --h 0.005 --replicas 12 --u-len 600 --u-burn 5 --seed 20261210 > "$OUT/eps-$eps.json"
done
echo done
