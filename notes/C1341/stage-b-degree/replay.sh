#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet --strict -c SHA256SUMS
export PYTHONDONTWRITEBYTECODE=1
uv run --with sympy==1.14.0 python degree.py | cmp - certificate.txt
"${ERGODIS_SMT:-$HOME/.cache/ergodis/target/ergodis-private/debug/ergodis}" smt --input extract.smt2 | cmp - solver.txt
