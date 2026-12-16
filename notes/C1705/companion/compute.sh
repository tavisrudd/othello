#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
cd "$(dirname "$0")"
here=$PWD
tmp=$(realpath "$1")
mkdir -p "$tmp"
echo "Replay directory $tmp"
nix shell nixpkgs#pari -c gp -q local.gp > "$tmp/local.out"
cmp local.out "$tmp/local.out"
src=$HOME/src/ergodis-private
test "$(git -C "$src" rev-parse HEAD)" = 4bcf861ebed2f772cd3d71dac10997b20f417271
test "$(git -C "$HOME/src/ergodis" rev-parse HEAD)" = e1d218352eefe190d701155501e55fa79b0f7b60
(cd "$src" && cargo build --offline --locked --release -p ergodis-tools --features flint -j4)
tool=$src/target/release/ergodis-tools
(
    cd "$tmp"
    args=(--curve 0,1,0,-1933,32263 --local "$here/5.local" --cutoff 60000000 --threads 6 --smoothing 1 --smoothing 1.125)
    "$tool" symmetric-power-l value "${args[@]}" --certificate 5.bin >5.out
    sed '/^seconds /d' 5.out >5.value
    "$tool" symmetric-power-l check "${args[@]}" --certificate 5.bin --verify-traces >5.check
    sed -E 's/ seconds=.*//' 5.check >5.replay
)
bash build.sh "$tmp"
"$tool" symmetric-power-l ap --curve 0,0,0,-2105400,-1182593500 --range 0 330000001 --verify --threads 6 > "$tmp/m165.verify"
sed -E 's/ seconds=.*//' "$tmp/m165.verify" > "$tmp/m165.replay"
