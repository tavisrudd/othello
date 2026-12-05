#!/usr/bin/env bash
# From the Othello root: nix develop ~/src/ergodis/nix -c bash notes/C1346/verification/replay.sh
set -euo pipefail
cd "$(dirname "$0")/../../.."
export PYTHONDONTWRITEBYTECODE=1
packet=notes/C1346/verification
(cd "$packet" && sha256sum --strict --quiet -c SHA256SUMS)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
driver=notes/C1339/inertia-at-11/native.rs
rustc --edition=2024 -C panic=abort -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" "$driver" -o "$work/rank"
python3 "$packet/check.py" "$work/rank" | diff -u "$packet/certificate.txt" -
python3 notes/C1339/inertia-at-11/replay.py
bash notes/C1339/stage4c-index/replay.sh
