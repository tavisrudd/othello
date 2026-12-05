#!/usr/bin/env bash
set -euo pipefail

root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
frames="$root/../../../papers/sym5-fano-heights/verification/frames"
default_target="$HOME/.cache/ergodis/target/ergodis-private/debug"
library=${ERGODIS_RLIB:-"$default_target/deps/libergodis-9c2c036edc8169f1.rlib"}
runner=${EVOLVE_RUNNER:-"$default_target/hadamard"}

verify_digest() {
    local path=$1 expected=$2 actual
    if [[ ! -r "$path" ]]; then
        printf 'Missing replay input %s\n' "$path" >&2
        return 1
    fi
    actual=$(sha256sum < "$path")
    if [[ ${actual%% *} != "$expected" ]]; then
        printf 'SHA-256 mismatch for replay input %s\n' "$path" >&2
        return 1
    fi
}

verify_digest "$frames/target-smoothness.txt" 46180bb9fef6b2e5a101c896c736e302a4d38308607ae08f4d7abacbe85949ea
verify_digest "$frames/check-target-smoothness.py" 120ef7612d8beb452af2d867a751c7326c65fcfaafa4d7f1378795afba414d00
verify_digest "$library" 7621f6eade8a63206b18fd955977d549ccd8a754b183ac42c902ec38082ee066
verify_digest "$runner" 0242c6dc70799ac70f67892cd0a850b1f174b54492a571881ac6a7e7bf05aae6

work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
rustc --edition=2024 -O "$root/native.rs" --extern "ergodis=$library" \
    -L "dependency=$(dirname -- "$library")" -o "$work/native"
"$work/native" > "$work/native.txt"
cmp "$root/native.txt" "$work/native.txt"

python3 "$root/evolve.py" "$work/native.txt" "$runner" "$work" > "$work/evolve.json"
cmp "$root/evolve.json" "$work/evolve.json"

python3 "$root/check.py" "$frames/target-smoothness.txt" "$work/native.txt" > "$work/check.txt"
cmp "$root/check.txt" "$work/check.txt"

rustc --edition=2024 -O "$root/seven.rs" --extern "ergodis=$library" \
    -L "dependency=$(dirname -- "$library")" -o "$work/seven"
"$work/seven" > "$work/seven.txt"
cmp "$root/seven.txt" "$work/seven.txt"

mkdir "$work/seven-holdout"
python3 "$root/evolve.py" --seven "$work/seven.txt" "$runner" "$work/seven-holdout" \
    > "$work/seven-evolve.json"
cmp "$root/seven-evolve.json" "$work/seven-evolve.json"

uv run --no-project --with sympy==1.14.0 python "$root/seven-check.py" "$work/seven.txt" \
    > "$work/seven-check.txt"
cmp "$root/seven-check.txt" "$work/seven-check.txt"

cd -- "$root"
sha256sum --strict --check SHA256SUMS
