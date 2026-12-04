#!/usr/bin/env bash
set -euo pipefail
cd -- "$(git -C "$(dirname -- "$0")" rev-parse --show-toplevel)"
bundle=notes/C1339/height-integrals
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
numeric=(uv run --offline --with numpy==2.5.4 --with scipy==1.18.1 --with sympy==1.14.0 python)
sha256sum --check --quiet "$bundle/SHA256SUMS"
python3 "$bundle/degrees.py" | diff -u "$bundle/degrees.stdout" -
"${GP:-gp}" -fq "$bundle/arch-control.gp" | diff -u "$bundle/arch-control.stdout" -
"${numeric[@]}" "$bundle/surface_check.py" | diff -u "$bundle/surface-check.json" -
"${numeric[@]}" "$bundle/ambient_green_test.py"
"${numeric[@]}" "$bundle/diagonal.py" | diff -u "$bundle/diagonal.stdout" -
"${numeric[@]}" "$bundle/diagonal.py" --seed 133904 | diff -u "$bundle/diagonal-holdout.stdout" -
