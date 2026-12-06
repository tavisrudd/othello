#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
root=$(cd ../../.. && pwd)
(cd "$root" && sha256sum --quiet -c notes/C1354/stage2f/source-SHA256SUMS)
sha256sum --quiet -c SHA256SUMS
ulimit -v 3900000
export PYTHONDONTWRITEBYTECODE=1
out=$(mktemp -d)
trap 'rm -rf -- "$out"' EXIT

run_ball() {
    local program=$1 transcript=$2
    shift 2
    timeout 450 uv run -q --with python-flint==0.9.0 --with sympy==1.14.0 \
        python -B "$program" "$@" > "$out/$transcript"
    cmp -- "$transcript" "$out/$transcript"
}

case "${1:---check}" in
    --check)
        python3 -B portable.py
        ;;
    --native)
        timeout 300 bash generate.sh "$out"
        cmp native.csv "$out/native.csv"
        cmp evolve.json "$out/evolve.json"
        ;;
    --transport)
        run_ball diagonal.py diagonal.json
        run_ball diagonal.py diagonal-control.json --control
        run_ball mixed_cusp.py mixed-cusp.json
        run_ball mixed_cusp.py mixed-control.json --control
        ;;
    --comparison)
        run_ball orders.py orders.json
        run_ball comparison.py comparison.json
        python3 -B portable.py
        ;;
    *)
        echo "Usage: $0 [--check|--native|--transport|--comparison]" >&2
        exit 2
        ;;
esac
echo "PASS ${1:---check}"
