#!/usr/bin/env bash
# From repository root. Full mode is the proposed heavy reference calculation.
set -euo pipefail
mode=${1:?control, probe or full}
out=${2:?directory to receive the numerical receipt}
dir=notes/C1370/t5-9
case "$mode" in
  control|probe) vm_kib=1600000; wall=12m ;;
  full) vm_kib=8388608; wall=120m ;;
  *) exit 2 ;;
esac
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mkdir -p "$out"
gp_bin=$(nix shell nixpkgs#pari --command sh -c 'command -v gp')
prefix=$(dirname "$(dirname "$gp_bin")")
cc -O2 -Wall -Wextra -Werror -fPIC -shared -I"$prefix/include" "$dir/stream-theta.c" \
    -L"$prefix/lib" -Wl,-rpath,"$prefix/lib" -lpari -o "$work/stream-theta.so"
ulimit -v "$vm_kib"
export THETA_CASE="$mode" THETA_LIB="$work/stream-theta.so"
/run/current-system/sw/bin/time -f 'wall_s=%e peak_KiB=%M exit=%x' -o "$out/$mode.stats" \
  timeout --kill-after=5s "$wall" nice -n 10 choom -n 600 -- "$gp_bin" -fq "$dir/theta-check.gp" > "$out/$mode.out" 2>&1
python3 -I "$dir/theta-verify.py" "$mode" "$out"
