#!/usr/bin/env bash
# From repository root, in the supervised heavy window for the 100-digit step.
set -euo pipefail
dir=notes/C1370/t2
out=${1:?output directory for this run}
mkdir -p "$out"
gp_bin=$(nix shell nixpkgs#pari --command sh -c 'command -v gp')
ulimit -v 8388608
STACK_BYTES=7500000000 /run/current-system/sw/bin/time -f 'wall_s=%e peak_KiB=%M exit=%x' \
    -o "$out/pari.stats" timeout 25m nice -n 10 choom -n 600 -- "$gp_bin" -fq "$dir/pari-check.gp" > "$out/pari.out" 2>&1
python3 -I "$dir/period.py" --check --pari "$out/pari.out"
uv run --offline -q --with python-flint==0.9.0 python notes/C1370/round2-compare.py "$dir" --pari "$out/pari.out" > "$out/comparison-pari.json"
