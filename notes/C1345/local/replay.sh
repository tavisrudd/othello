#!/usr/bin/env bash
# From the Othello root: nix develop ~/src/ergodis/nix -c bash notes/C1345/local/replay.sh
set -euo pipefail
cd "$(dirname "$0")"
source_file=../../C1339/inertia-at-11/native.rs
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
rustc --edition=2024 -C panic=abort -L "dependency=$(dirname "$lib")" --extern "ergodis=$lib" "$source_file" -o "$tmp/rank"
python3 ranks.py "$tmp/rank" > "$tmp/result"
diff -u certificate.txt "$tmp/result"
cat "$tmp/result"
sha256sum -c SHA256SUMS
