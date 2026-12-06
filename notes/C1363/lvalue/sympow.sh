#!/usr/bin/env bash
# C1363: numerical (uncertified) Taylor coefficients of L(Sym^5 E, s) at s = 3 for
# E = [0,0,0,-72,-36] with Watkins' sympow, plus a normalization control: sympow prints
# L^(k)(centre)/k!, checked on 5077a (L'''(E,1)/3! = 1.7318499001193 vs PARI lfun/6).
# HOME is redirected so sympow's mesh cache stays in a temporary directory.
# Usage: SYMPOW=/path/to/sympow bash sympow.sh > sympow.txt
set -euo pipefail
export HOME=$(mktemp -d); trap 'rm -rf -- "$HOME"' EXIT
s=${SYMPOW:-sympow}
echo "control 5077a: $("$s" -sp 1p16D3 -curve "[0,0,1,-7,6]" 2>&1 | grep -E '^ 1[nw]3' | tr '\n' ' ')"
for d in 1 3; do
  echo "sym5 D$d: $("$s" -sp 5p16D$d -curve "[0,0,0,-72,-36]" 2>&1 | grep -E "^ 5[nw]$d" | tr '\n' ' ')"
done
