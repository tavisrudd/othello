#!/usr/bin/env bash
# Pilot runs for the illustrative switching figure (C1412). Deterministic given the seeds.
set -euo pipefail
B=${B:-/home/tavis/.cache/othello-c1412-sim-target/release/noise-six-sim}
OUT=${OUT:-$(dirname "$0")/pilot}
mkdir -p "$OUT"
export RAYON_NUM_THREADS=12
for eps in 0.02 0.01 0.005 0.0025 0.00125 0.000625; do
  choom -n 1000 -- "$B" --eps "$eps" --h 0.005 --replicas 12 --u-len 200 --u-burn 5 > "$OUT/eps-$eps-h0.005.json"
done
# step-size check
choom -n 1000 -- "$B" --eps 0.01 --h 0.0025 --replicas 12 --u-len 200 --u-burn 5 > "$OUT/eps-0.01-h0.0025.json"
choom -n 1000 -- "$B" --eps 0.0025 --h 0.0025 --replicas 12 --u-len 200 --u-burn 5 > "$OUT/eps-0.0025-h0.0025.json"
echo done
