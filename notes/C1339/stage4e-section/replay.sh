#!/usr/bin/env bash
set -euo pipefail

caller_dir=$PWD
cd -- "$(dirname -- "$0")"
library=$(realpath -- "${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis-private/debug/deps/libergodis-9c2c036edc8169f1.rlib"}")
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT

rustc --edition=2024 -O -L "dependency=$(dirname -- "$library")" \
  --extern "ergodis=$library" orbit.rs -o "$scratch/orbit"

case "${1:---check}" in
  --check)
    sha256sum --check --quiet SHA256SUMS
    "$scratch/orbit" > "$scratch/certificate"
    cmp certificate.txt "$scratch/certificate"
    ;;
  --generate)
    "$scratch/orbit"
    ;;
  --samples|--generic)
    "$scratch/orbit" "$1"
    ;;
  --rank)
    case "$2" in
      /*) matrix=$2 ;;
      *) matrix=$caller_dir/$2 ;;
    esac
    "$scratch/orbit" --rank "$matrix"
    ;;
  --descent-check)
    sha256sum --check --quiet SHA256SUMS
    for mode in generic samples; do
      "$scratch/orbit" "--$mode" | awk '
        $1 == "sample" && $2 == "orbits:" { print; next }
        $1 == "sample" && ++counts[$2] <= 20 { print; next }
        $1 == "lift" && $3 < 20 { print }
      ' > "$scratch/$mode-samples.txt"
      fixture=$mode
      if [[ "$mode" == samples ]]; then fixture=reference; fi
      cmp "$fixture-samples.txt" "$scratch/$mode-samples.txt"
    done
    uv run --with sympy==1.14.0 --with python-flint==0.9.0 python descent.py \
      --samples generic-samples.txt --sheet 2 --limit 20 --rows "$scratch/section-rows.txt" \
      > "$scratch/section-samples.txt"
    cmp section-rows.txt "$scratch/section-rows.txt"
    cmp section-samples.txt "$scratch/section-samples.txt"
    "$scratch/orbit" --rank "$scratch/section-rows.txt" > "$scratch/section-minors.txt"
    cmp section-minors.txt "$scratch/section-minors.txt"
    uv run --with sympy==1.14.0 --with python-flint==0.9.0 python descent.py \
      --samples reference-samples.txt --sheet 1 --limit 20 --ambient 0 \
      --rows "$scratch/other-sheet-rows.txt" > /dev/null
    "$scratch/orbit" --rank "$scratch/other-sheet-rows.txt" > "$scratch/other-sheet-minors.txt"
    cmp other-sheet-rows.txt "$scratch/other-sheet-rows.txt"
    cmp other-sheet-minors.txt "$scratch/other-sheet-minors.txt"
    ;;
  *)
    printf 'Usage: %s [--check|--generate|--samples|--generic|--rank FILE|--descent-check]\n' "$0" >&2
    exit 2
    ;;
esac
