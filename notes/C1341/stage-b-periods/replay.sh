#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet --strict -c SHA256SUMS
scratch=$(mktemp)
trap 'rm -f -- "$scratch"' EXIT
export PYTHONDONTWRITEBYTECODE=1
case "$*" in
    "")
        expected=certificate.txt
        args=(periods.py --digits 170 --order 360)
        ;;
    mixed)
        expected=mixed-certificate.txt
        args=(periods.py --digits 120 --order 255 --mixed)
        ;;
    chen)
        expected=chen-certified.txt
        args=(chen.py --digits 140 --order 295 --certify)
        ;;
    chen-control)
        expected=chen-midpoint.txt
        args=(chen.py --digits 105 --order 220 --midpoint --detour-control --reflect)
        ;;
    *)
        echo "Usage: bash replay.sh [mixed|chen|chen-control]" >&2
        exit 2
        ;;
esac
uv run --with python-flint==0.9.0 --with mpmath==1.3.0 python "${args[@]}" > "$scratch"
cmp "$expected" "$scratch"
cat "$scratch"
