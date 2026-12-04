#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
uv run --with sympy==1.14.0 python lift-search.py
uv run --with sympy==1.14.0 python closed-lifts.py
