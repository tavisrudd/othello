#!/usr/bin/env bash
# From the Othello root: nix develop ~/src/ergodis/nix -c bash notes/C1342/verification/replay.sh
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet --strict -c SHA256SUMS
driver=../../C1339/inertia-at-11/native.rs
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
work=$(mktemp -d)
trap 'rm -r -- "$work"' EXIT
rustc --edition=2024 -C panic=abort -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" "$driver" -o "$work/rank"
python3 check.py "$work/rank" > "$work/output"
nix shell nixpkgs#pari -c gp -fq twist.gp >> "$work/output"
diff -u certificate.txt "$work/output"
cat "$work/output"
