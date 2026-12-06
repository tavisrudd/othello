#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
sha256sum --quiet -c SHA256SUMS
(cd ../../.. && sha256sum --quiet -c notes/C1354/stage2e/source-SHA256SUMS)
out=$(mktemp -d)
trap 'rm -rf -- "$out"' EXIT
ulimit -v 3900000
export PYTHONDONTWRITEBYTECODE=1
case "${1:---check}" in
--check)
    timeout 120 python3 -B profile.py > "$out/profile.json"
    cmp profile.json "$out/profile.json"
    python3 -B check.py
    ;;
--native)
    timeout 180 bash generate.sh "$out"
    cmp native.csv "$out/native.csv"
    cmp evolve.json "$out/evolve.json"
    ;;
--symbolic)
    timeout 120 uv run -q --with sympy==1.14.0 python -B algebra.py > "$out/algebra.json"
    cmp algebra.json "$out/algebra.json"
    ;;
*) exit 2 ;;
esac
