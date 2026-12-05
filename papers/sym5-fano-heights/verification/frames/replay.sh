#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
for pair in 'seven-secant seven-secant' 'branch-trace branch-trace' 'chordal-secant secant' 'limits limits' \
    'cusp-incidence cusp-incidence' 'cusp-hessian cusp-hessian'; do
    read -r checker transcript <<< "$pair"
    uv run --no-project --with sympy==1.14.0 python "check-$checker.py" |
        cmp - "$transcript.txt"
done
uv run --no-project --with python-flint==0.9.0 python check-target-smoothness.py |
    cmp - target-smoothness.txt
printf '%s\n' 'Frame coefficient, secant, limit, cusp and smoothness transcripts replayed exactly.'
