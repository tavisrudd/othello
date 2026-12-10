#!/usr/bin/env bash
# Wrapper: Julia from nixpkgs with the pinned project; libgfortran/libquadmath for JLL artifacts
# (NixOS has no system copies); pinned off cores 3 and 15. Usage: ./run.sh THREADS script.jl ARGS...
set -euo pipefail
GF=$(nix build --no-link --print-out-paths nixpkgs#gfortran.cc.lib)
export LD_LIBRARY_PATH="$GF/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export JULIA_DEPOT_PATH=/tmp/persistent/tavis/julia-depot
T=$1; shift
exec nix shell nixpkgs#julia --command taskset -c 0-2,4-14,16-23 julia --project="$(dirname "$0")" -t "$T" "$@"
