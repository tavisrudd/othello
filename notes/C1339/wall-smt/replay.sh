#!/usr/bin/env bash
# From the Othello root:
# nix develop "path:$(realpath ../ergodis/nix)" -c bash notes/C1339/wall-smt/replay.sh
set -euo pipefail
cd "$(dirname "$0")"
core=$(realpath ../../../../ergodis)
paper=../../../papers/sym5-fano-heights/verification
(cd "$core" && sha256sum --strict --quiet -c "$OLDPWD/CORE.sha256")
sha256sum --strict --quiet -c SHA256SUMS
target="$HOME/.cache/ergodis/target/othello-c1339"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cargo build --release --locked --manifest-path frontend/Cargo.toml --target-dir "$target" --quiet
frontend="$target/release/wall-smt-frontend"
"${CXX:-c++}" -std=c++20 -O3 -Wall -Wextra -Werror atlas.cpp -o "$work/atlas"
input="$paper/wall/marked-incidences.txt"
python3 direct.py "$frontend" > "$work/direct.json"
cmp "$work/direct.json" direct.json
"$work/atlas" "$input" /dev/null denominators > "$work/d"
python3 gates.py "$frontend" "$work/d" --summary "$work/summary.json" > "$work/gates"
cmp "$work/summary.json" summary.json
choom -n 1000 -- "$work/atlas" "$input" "$work/gates" full > "$work/table" 2> "$work/coverage.txt"
cmp "$work/coverage.txt" coverage.txt
xz -dc "$paper/data/full-anchors.txt.xz" | cmp - "$work/table"
(cd "$work" && sha256sum --strict -c "$OLDPWD/TABLE.sha256")
test "$(wc -l < "$work/table")" -eq 11520
cat "$work/coverage.txt"
echo "All 11,520 rows and 357,120 support values match."
