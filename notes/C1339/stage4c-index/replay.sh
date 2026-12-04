#!/usr/bin/env bash
# From the Othello root: nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4c-index/replay.sh
set -euo pipefail
cd "$(dirname "$0")"
default_lib="$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"
lib=${ERGODIS_RLIB:-$default_lib}
scratch="$HOME/.cache/ergodis/target/othello-c1339"
mkdir -p "$scratch"
work=$(mktemp -d "$scratch/cycle-indices.XXXXXXXX")
trap 'rm -r -- "$work"' EXIT
export PYTHONDONTWRITEBYTECODE=1
rustc --edition=2024 -C panic=abort -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" ../inertia-at-11/native.rs -o "$work/rank"
sha256sum --quiet --strict -c SHA256SUMS
(cd ../stage4c-torsion && sha256sum --quiet --strict -c SHA256SUMS)
python3 check.py "$work/rank" | tee "$work/index"
cmp "$work/index" certificate.txt
python3 ../stage4c-torsion/replay.py --native-rank-driver "$work/rank" > "$work/torsion"
cmp "$work/torsion" ../stage4c-torsion/certificate.json
