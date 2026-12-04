#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
build=(rustc --edition=2024 -O -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib")
"${build[@]}" check.rs -o "$tmp/check"
"${build[@]}" ../stage4-tate/mean.rs -o "$tmp/mean"
"${build[@]}" ../stage4-finite/dyadic.rs -o "$tmp/dyadic"
{
    "$tmp/check"
    "$tmp/check" --rows | "$tmp/mean"
    # Input h=(x_1-3)^3+8 versus denominator 1. The approved scalar is +1/8.
    awk 'function row(side,deg,c) {printf "%s %d 0 0 0 0 %d",side,deg,c; for(i=1;i<32;i++) printf " 0"; print ""} BEGIN{row("N",0,8);row("N",3,1);row("D",0,1)}' | "$tmp/dyadic"
} >"$tmp/results"
case ${1:---check} in
  --generate) cat "$tmp/results" ;;
  --check) sha256sum --quiet --strict -c SHA256SUMS; cmp "$tmp/results" certificate.txt ;;
  *) exit 2 ;;
esac
