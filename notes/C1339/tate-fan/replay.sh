#!/usr/bin/env bash
set -euo pipefail

root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
default_target="$HOME/.cache/ergodis/target/ergodis-private/debug"
library=${ERGODIS_RLIB:-"$default_target/deps/libergodis-9c2c036edc8169f1.rlib"}
runner=${EVOLVE_RUNNER:-"$default_target/hadamard"}
work=$(mktemp -d "$root/.replay.XXXXXX")
trap 'python3 -c "import shutil, sys; shutil.rmtree(sys.argv[1])" "$work"' EXIT

rustc --edition=2024 -O "$root/native.rs" --extern "ergodis=$library" \
    -L "dependency=$(dirname -- "$library")" -o "$work/native"
"$work/native" geometry > "$work/native.txt"
cmp "$root/native.txt" "$work/native.txt"
python3 -B "$root/type_b_control.py" "$work/native" > "$work/type-b-native.txt"
cmp "$root/type-b-native.txt" "$work/type-b-native.txt"

python3 "$root/evolve.py" "$work/native" "$runner" "$work" > "$work/evolve.json"
cmp "$root/evolve.json" "$work/evolve.json"
mkdir "$work/type-b"
python3 -B "$root/type_b_control.py" "$work/native" "$runner" "$work/type-b" \
    > "$work/type-b-evolve.json"
cmp "$root/type-b-evolve.json" "$work/type-b-evolve.json"

python3 "$root/check.py" > "$work/certificate.json"
cmp "$root/certificate.json" "$work/certificate.json"
python3 "$root/type_b_check.py" > "$work/type-b-certificate.json"
cmp "$root/type-b-certificate.json" "$work/type-b-certificate.json"

cd -- "$root"
sha256sum --strict --check SHA256SUMS
