#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
sha256sum --quiet --strict -c notes/C1341/SHA256SUMS
sha256sum --quiet --strict -c notes/C1341/picard_fuchs.sha256
bash notes/C1339/stage6-family/replay.sh
bash notes/C1339/stage6b-sunrise/replay.sh
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
work=$(mktemp -d)
trap 'rm -r -- "$work"' EXIT
rustc --edition=2024 -C panic=abort -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" notes/C1339/inertia-at-11/native.rs -o "$work/rank"
python3 notes/C1341/check_anchors.py "$work/rank" | tee "$work/observed"
cmp "$work/observed" notes/C1341/anchor-certificate.txt
python3 notes/C1341/check_picard_fuchs.py | cmp - notes/C1341/picard_fuchs.txt
