#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet --strict -c SHA256SUMS
export PYTHONDONTWRITEBYTECODE=1
uv run --with python-flint==0.9.0 python check.py | cmp - certificate.txt
solver="$HOME/.cache/ergodis/target/ergodis-private/debug/ergodis"
"$solver" smt --input frame-orders.smt2 | cmp - solver.txt
