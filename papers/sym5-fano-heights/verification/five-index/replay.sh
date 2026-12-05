#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
mode=${1:---check}
case "$mode" in --native|--check) ;; *) echo 'Expected --native or --check' >&2; exit 2 ;; esac
ulimit -v 4194304
work=$(mktemp -d "$(pwd)/.replay.XXXXXX")
trap 'rm -rf -- "$work"' EXIT

sha256sum --quiet --strict -c SHA256SUMS
sha256sum --quiet --strict -c input-SHA256SUMS
if [[ "$mode" == --native ]]; then
    : "${ERGODIS_RLIB:?set ERGODIS_RLIB to the pinned library}"
    : "${EVOLVE_RUNNER:?set EVOLVE_RUNNER to the pinned runner}"
    python3 - "$ERGODIS_RLIB" "$EVOLVE_RUNNER" <<'PY'
import hashlib
import json
from pathlib import Path
import subprocess
import sys

pins = json.loads(Path("representation-pins.json").read_text())
for path, name in zip(map(Path, sys.argv[1:]), ("ergodis_rlib", "evolve_runner"), strict=True):
    if not path.is_file():
        sys.exit(f"Missing {name} at {path}. See README.md for the pinned artifacts.")
    with path.open("rb") as source:
        digest = hashlib.file_digest(source, "sha256").hexdigest()
    if digest != pins["artifacts"][name]:
        sys.exit(f"Incompatible {name} at {path}. See README.md for the pinned artifacts.")
compiler = subprocess.check_output(["rustc", "-vV"], text=True).splitlines()
for key, field in (("release", "release"), ("commit-hash", "commit")):
    if f"{key}: {pins['compiler'][field]}" not in compiler:
        sys.exit(f"Incompatible rustc {key}. See the pinned compiler in README.md.")
PY
    library=$(realpath -- "$ERGODIS_RLIB")
    runner=$(realpath -- "$EVOLVE_RUNNER")
    for component in representation fixed; do
        if ! timeout 120 rustc --edition=2024 -O "$component.rs" --extern "ergodis=$library" \
             -L "dependency=$(dirname -- "$library")" -o "$work/$component" > "$work/compiler.log" 2>&1; then
            head -n 20 "$work/compiler.log" >&2
            exit 1
        fi
    done
    "$work/representation" > "$work/representation-native.txt"
    "$work/fixed" > "$work/fixed.txt"
    "$work/fixed" --twist-control > "$work/twist-control.txt"
    for output in representation-native.txt fixed.txt twist-control.txt; do cmp "$output" "$work/$output"; done

    python3 -B representation-evolve.py "$work/representation" "$runner" "$work/representation-evolve" > "$work/representation-evolve.json"
    python3 -B fixed-evolve.py "$work/fixed.txt" "$runner" "$work/fixed-evolve" > "$work/fixed-evolve.json"
    for output in representation-evolve.json fixed-evolve.json; do cmp "$output" "$work/$output"; done
fi

python3 -B representation-check.py > "$work/representation-certificate.json"
cmp representation-certificate.json "$work/representation-certificate.json"
python3 -B representation-check.py --native-transcript > "$work/portable.txt"
cmp representation-native.txt "$work/portable.txt"
python3 -B fixed-check.py --check
printf 'PASS: cup lattice, Frobenius, both marked fixed loci, elliptic logs and weighted trace.\n'
