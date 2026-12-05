#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --strict --quiet -c SHA256SUMS
export PYTHONDONTWRITEBYTECODE=1
uv run --no-project --with sympy==1.14.0 python bound.py | cmp - certificate.txt
