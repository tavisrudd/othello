#!/usr/bin/env bash
# From the Othello root: nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4d-recognition/native.sh
set -euo pipefail
cd "$(dirname "$0")"
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
target="$HOME/.cache/ergodis/target/othello-c1339"
mkdir -p "$target"
work=$(mktemp -d "$target/recognition.XXXXXXXX")
trap 'rm -r -- "$work"' EXIT
rustc --edition=2024 -C panic=abort -O -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" count.rs -o "$work/count"
"$work/count"
