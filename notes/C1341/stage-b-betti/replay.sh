#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet --strict -c SHA256SUMS
export PYTHONDONTWRITEBYTECODE=1
uv run --with python-flint==0.9.0 --with mpmath==1.3.0 python cocycle.py | cmp - certificate.txt
