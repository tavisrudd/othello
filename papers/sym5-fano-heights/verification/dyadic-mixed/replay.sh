#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
sha256sum --check --strict --quiet SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
if [[ ${1:-} == --native ]]; then
    runner=${EVOLVE_RUNNER:?set EVOLVE_RUNNER to the pinned Evolve executable}
    [[ $(sha256sum < "$runner") == '0242c6dc70799ac70f67892cd0a850b1f174b54492a571881ac6a7e7bf05aae6  -' ]] || { echo 'Evolve SHA-256 mismatch' >&2; exit 1; }
    bash native.sh "$work" | cmp - native.txt
    python3 holdout.py "$work/rows" "$runner" "$work" | cmp - evolve.json
fi
python3 ranks.py | cmp - native.txt
uv run --no-project --with sympy==1.14.0 python identities.py | cmp - identities.txt
echo 'Dyadic orbit ranks, conjugate kernels, and full-disc coefficient identities reproduced.'
