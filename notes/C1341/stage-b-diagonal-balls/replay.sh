#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet --strict -c SHA256SUMS
scratch=$(mktemp)
trap 'rm -f -- "$scratch"' EXIT
export PYTHONDONTWRITEBYTECODE=1
uv run --with python-flint==0.9.0 --with mpmath==1.3.0 python infinity.py --digits 140 --order 300 --step-order 150 > "$scratch"
cmp certificate.txt "$scratch"
cat "$scratch"
