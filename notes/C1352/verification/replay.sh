#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
sha256sum --quiet -c SHA256SUMS
(cd ../../.. && sha256sum --quiet -c notes/C1352/verification/source-SHA256SUMS)
python3 -B check.py
case "${1:---check}" in
--check) ;;
--native)
    dir=$(mktemp -d)
    trap 'rm -rf -- "$dir"' EXIT
    timeout 300 bash generate.sh "$dir"
    cmp native.csv "$dir/native.csv"
    cmp evolve.json "$dir/evolve.json"
    ;;
--sage)
    dir=$(mktemp -d)
    trap 'rm -rf -- "$dir"' EXIT
    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
    ulimit -v 4100000
    for task in residue twist; do
        timeout 750 "${SAGE:-sage}" -python "$task.py" > "$dir/$task.json"
        cmp "$task.json" "$dir/$task.json"
    done
    ;;
*) exit 2 ;;
esac
