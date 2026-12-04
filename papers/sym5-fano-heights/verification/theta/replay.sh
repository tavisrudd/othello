#!/usr/bin/env bash
# Regenerate the two evaluation sheets from the retained Grassmann samples.
set -euo pipefail
cd "$(dirname "$0")"
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
if [[ ${1:-} == --line-inputs ]]; then
    lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
    rustc --edition=2024 -O -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" orbit.rs -o "$scratch/orbit"
    for mode in generic samples; do
        "$scratch/orbit" "--$mode" | awk '
          $1 == "sample" && $2 == "orbits:" { print; next }
          $1 == "sample" && ++counts[$2] <= 20 { print; next }
          $1 == "lift" && $3 < 20 { print }
        ' > "$scratch/chosen"
        name=generic
        if [[ $mode == samples ]]; then name=reference; fi
        cmp "$name-samples.txt" "$scratch/chosen"
    done
    for kind in section other-sheet; do
        "$scratch/orbit" --rank "../data/$kind-rows.txt" > "$scratch/minors"
        cmp "$kind-minors.txt" "$scratch/minors"
    done
    echo 'Regenerated sampled lines and all printed minor witnesses.'
    exit
fi
for sheet in 2 1; do
    if [[ $sheet == 2 ]]; then
        fixture=generic-samples.txt
        rows=section-rows.txt
        flags=()
    else
        fixture=reference-samples.txt
        rows=other-sheet-rows.txt
        flags=(--ambient 0)
    fi
    uv run --with sympy==1.14.0 --with python-flint==0.9.0 python descent.py \
        --samples "$fixture" --sheet "$sheet" --limit 20 "${flags[@]}" \
        --rows "$scratch/$rows" > "$scratch/accepted"
    cmp "$scratch/$rows" "../data/$rows"
    if [[ $sheet == 2 ]]; then cmp section-samples.txt "$scratch/accepted"; fi
done
echo 'Reconstructed both evaluation sheets from the sampled lines.'
