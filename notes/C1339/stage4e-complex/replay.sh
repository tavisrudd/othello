#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
sha256sum --check --quiet SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
export OPENBLAS_NUM_THREADS=1
run=(uv run --with sympy==1.14.0 --with numpy==2.5.5 --with python-flint==0.8.0 python)
for seed in z w; do
  "${run[@]}" centered.py 35 "$tmp/$seed-points.npz" "$seed" "$tmp/$seed-holdout.npz"
done
"${run[@]}" - "$tmp" <<'PY'
import sys
import numpy as np
from pathlib import Path
for source in "zw":
    for tag in ("points","holdout"):
        name=f"{source}-{tag}.npz"
        with np.load(name) as saved, np.load(Path(sys.argv[1])/name) as computed:
            for key in ("Z","points","a","b"):
                np.testing.assert_allclose(saved[key], computed[key], rtol=0, atol=1e-10)
PY
