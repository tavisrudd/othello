#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for task in charts good-reduction rank residue; do
    sage -python "$task.py" | cmp - "$task.json"
    echo "$task verified"
done
