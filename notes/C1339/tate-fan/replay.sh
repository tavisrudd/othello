#!/usr/bin/env bash
set -euo pipefail

root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
default_target="$HOME/.cache/ergodis/target/ergodis-private/debug"
library=${ERGODIS_RLIB:-"$default_target/deps/libergodis-9c2c036edc8169f1.rlib"}
runner=${EVOLVE_RUNNER:-"$default_target/hadamard"}
expected_release=1.95.0
expected_commit=59807616e1fa2540724bfbac14d7976d7e4a3860
expected_library_sha=7621f6eade8a63206b18fd955977d549ccd8a754b183ac42c902ec38082ee066

if ! compiler_version=$(rustc --version --verbose); then
    printf 'Cannot query rustc. Run the pinned Nix command in README.md.\n' >&2
    exit 1
fi
if [[ "$compiler_version" != *$'\n'"release: $expected_release"$'\n'* ||
      "$compiler_version" != *$'\n'"commit-hash: $expected_commit"$'\n'* ]]; then
    printf 'Expected rustc %s (commit %s), found %s.\nRun the pinned Nix command in README.md.\n' \
        "$expected_release" "$expected_commit" "${compiler_version%%$'\n'*}" >&2
    exit 1
fi
if [[ ! -f "$library" || ! -r "$library" ]]; then
    printf 'Ergodis rlib missing or unreadable at %s. Set ERGODIS_RLIB to the pinned artifact.\n' \
        "$library" >&2
    exit 1
fi
library_checksum=$(sha256sum < "$library")
library_sha=${library_checksum%% *}
if [[ "$library_sha" != "$expected_library_sha" ]]; then
    printf 'Ergodis rlib SHA-256 mismatch for %s.\nExpected %s, found %s.\nSet ERGODIS_RLIB to the pinned artifact.\n' \
        "$library" "$expected_library_sha" "$library_sha" >&2
    exit 1
fi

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
