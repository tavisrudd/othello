#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --strict --quiet -c SHA256SUMS
export PYTHONDONTWRITEBYTECODE=1
uv run --with python-flint==0.9.0 python check.py | cmp - certificate.txt
"${ERGODIS_SMT:-$HOME/.cache/ergodis/target/ergodis-private/debug/ergodis}" smt --input residual.smt2 | cmp - solver.txt
