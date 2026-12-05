#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
sha256sum -c SHA256SUMS
python3 check.py | cmp - certificate.txt
if [[ "$#" -eq 1 && "$1" == "--root-numbers" ]]; then
    gp -q -f < root-numbers.gp | cmp - root-numbers.txt
elif [[ "$#" -ne 0 ]]; then
    printf 'Usage: %s [--root-numbers]\n' "$0" >&2
    exit 2
fi
