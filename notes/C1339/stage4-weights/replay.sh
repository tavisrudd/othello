#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
root="$HOME/.cache/ergodis/target/othello-c1339"
mkdir -p "$root"
tmp=$(mktemp -d "$root/replay.XXXXXXXX")
trap 'rm -rf -- "$tmp"' EXIT
build=(rustc --edition=2024 -O -C panic=abort -C debuginfo=1 -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib")
"${build[@]}" solve.rs -o "$tmp/solve"
"${build[@]}" check.rs -o "$tmp/check"
"${build[@]}" geometry.rs -o "$tmp/geometry"
"${build[@]}" node_check.rs -o "$tmp/node"
"${build[@]}" hensel_ramified.rs -o "$tmp/ramified"
"${build[@]}" intersect.rs -o "$tmp/intersect"
"${build[@]}" origin_check.rs -o "$tmp/grid"
"${build[@]}" anchor_cost.rs -o "$tmp/anchors"
case ${1:---check} in
  --run) "$tmp/solve" --trace; exit ;;
  --bench|--bench-minor) "$tmp/solve" "$1" "$2" "$3"; exit ;;
  --check|--generate) ;;
  *) exit 2 ;;
esac
{
  for control in elliptic carry zero; do
    "$tmp/solve" --trace <"$control.in" >"$tmp/claim" 2>"$tmp/rank"
    cmp "$tmp/claim" "$control.cert"
    cat "$tmp/rank" "$tmp/claim"
    "$tmp/check" "$control.in" "$tmp/claim"
  done
  sed 's/coefficient=-1/coefficient=-2/' elliptic.cert > "$tmp/false"
  if "$tmp/check" elliptic.in "$tmp/false" >/dev/null 2>&1; then exit 1; fi
  printf 'altered elliptic certificate rejected\n'
  # Exercise both allocation-count regressions; elapsed time is host-dependent.
  "$tmp/solve" --bench 3 1024 | sed -E 's/ ns=[0-9]+//'
  "$tmp/solve" --bench-minor 3 1024 | sed -E 's/ ns=[0-9]+//'
  "$tmp/geometry"
  "$tmp/node"
  "$tmp/ramified"
  "$tmp/ramified" --segre-offsets > "$tmp/offsets"
  cat "$tmp/offsets"
  awk '/^component \[[1-9]/{gsub(/[][,:]/,""); print $5,$6,$7,$8,$9}' "$tmp/offsets" > "$tmp/planes"
  cmp planes.in "$tmp/planes"
  awk -f squares.awk "$tmp/offsets" > "$tmp/squares"
  "$tmp/intersect" < "$tmp/squares" > "$tmp/local"
  "$tmp/intersect" --full < "$tmp/squares" > "$tmp/full"
  "$tmp/grid" < "$tmp/planes" > "$tmp/grid-result"
  grep -qx 'stable_origin=172800 z_weight=36 allocations=0' "$tmp/local"
  grep -qx 'full_period=691200 z_weight=36 allocations=0' "$tmp/full"
  grep -Eq ' I0=172800 twice_m=518400 m=259200$' "$tmp/grid-result"
  cat "$tmp/local" "$tmp/full" "$tmp/grid-result"
  "$tmp/anchors" < "$tmp/squares" | sed -E 's/ elapsed_ns=[0-9]+.*$//' > "$tmp/anchor-check"
  grep -qx 'calls=14880 translation_candidates=314207 hits=2261 checksum=6998144' "$tmp/anchor-check"
  cat "$tmp/anchor-check"
  printf 'one_marking_relative_weight=162/625 simultaneous_conjugate_norm_relative_weight=324/625\n'
  # A degree-bound slice represents an input-size control only.
  awk 'BEGIN{n=142849; print 1,1,1000000,n; print 1; for(i=0;i<n;i++) print 0,0,(i==n-1?1:11),i}' >"$tmp/slice"
  "$tmp/solve" <"$tmp/slice" >"$tmp/claim"
  "$tmp/check" "$tmp/slice" "$tmp/claim"
  cat "$tmp/claim"
} >"$tmp/evidence"
case ${1:---check} in
  --generate) cat "$tmp/evidence" ;;
  --check) sha256sum --quiet --strict -c SHA256SUMS; cmp certificate.txt "$tmp/evidence" ;;
esac
