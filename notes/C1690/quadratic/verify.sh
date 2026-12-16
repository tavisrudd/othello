#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
cd "$(dirname "$0")"
here=$PWD
tmp=$(mktemp -d)
echo "Replay directory $tmp"
sha256sum -c --quiet SHA256SUMS
nix shell nixpkgs#pari -c gp -q local.gp > "$tmp/local.out"
cmp local.out "$tmp/local.out"
src=$HOME/src/ergodis-private
test "$(git -C "$src" rev-parse HEAD)" = 95be994a234fdc0992538c90dc12a48a08297cf7
test "$(git -C "$HOME/src/ergodis" rev-parse HEAD)" = e1d218352eefe190d701155501e55fa79b0f7b60
(cd "$src" && cargo build --offline --locked --release -p ergodis-tools --features flint -j4)
tool=$src/target/release/ergodis-tools
(
    cd "$tmp"
    args=(--curve 0,1,0,-233933,-43877737 --local "$here/m55.local" --cutoff 200000000 --threads 6 --smoothing 1 --smoothing 1.125)
    "$tool" symmetric-power-l value "${args[@]}" --certificate m55.bin >m55.out
    sed '/^seconds /d' m55.out >m55.value
    "$tool" symmetric-power-l check "${args[@]}" --certificate m55.bin --verify-traces >m55.check
    sed -E 's/ seconds=.*//' m55.check >m55.replay
)
bash build15.sh "$tmp"
"$tool" symmetric-power-l ap --curve 0,0,0,-17400,888500 --range 0 100000001 --verify --threads 4 > "$tmp/15.verify"
sed -E 's/ seconds=.*//' "$tmp/15.verify" > "$tmp/15.replay"
for f in m55.bin m55.value m55.replay 15.value 15.replay; do cmp "$f" "$tmp/$f"; done
