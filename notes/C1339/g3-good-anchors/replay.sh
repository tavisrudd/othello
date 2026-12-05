#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
mode=${1:---check}
[[ "$mode" == --check ]] || { echo "Expected --check" >&2; exit 2; }
scratch=$(mktemp -d .replay.XXXXXX)
trap 'rm -rf -- "$scratch"' EXIT
target="$HOME/.cache/ergodis/target/ergodis-private/debug"
library=${ERGODIS_RLIB:-"$target/deps/libergodis-9c2c036edc8169f1.rlib"}
runner=${EVOLVE_RUNNER:-"$target/hadamard"}
release=$(rustc -vV)
if [[ "$release" != *$'\nrelease: 1.95.0\n'* || "$release" != *$'\ncommit-hash: 59807616e1fa2540724bfbac14d7976d7e4a3860\n'* ]]; then
    echo 'Use the pinned Ergodis Nix shell in README.md for Rust 1.95.0 (59807616e1fa).' >&2
    exit 1
fi
printf '%s  %s\n' 7621f6eade8a63206b18fd955977d549ccd8a754b183ac42c902ec38082ee066 "$library" \
    0242c6dc70799ac70f67892cd0a850b1f174b54492a571881ac6a7e7bf05aae6 "$runner" | sha256sum --strict -c - >/dev/null
rustc --edition=2024 -O chordal.rs --extern "ergodis=$library" -L "dependency=$(dirname -- "$library")" -o "$scratch/native"
"$scratch/native" > "$scratch/chordal-native.txt"
mkdir "$scratch/evolve"
python3 -B chordal-evolve.py "$scratch/chordal-native.txt" "$runner" "$scratch/evolve" > "$scratch/chordal-evolve.json"
bash pairs/replay.sh --check
uv run --no-project --with sympy==1.14.0 python -B chordal-identities.py > "$scratch/chordal-identities.txt"
for name in chordal-native.txt chordal-evolve.json chordal-identities.txt; do
    cmp -- "$name" "$scratch/$name"
done
sha256sum --strict -c SHA256SUMS
