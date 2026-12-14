#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
lib=${LIB:-$HOME/.cache/ergodis/target/ergodis-private/release/deps}
ball=${BALL:-$lib/libergodis_ball_setup-98b0783f3225396a.rlib}
sym=${SYM:-$lib/libergodis_symmetric_power_l-b3f0863c1444914b.rlib}
flint=${FLINT:-/nix/store/163bhc7ifqvqmyc6l7fgn540xv8yz53l-flint-3.6.0/lib}
tmp=$(mktemp -d)
trap 'rm -f "$tmp/local.rs" "$tmp/evaluate.rs" "$tmp/compute" "$tmp/out"; rmdir "$tmp"' EXIT
cp local.rs "$tmp"
ln -s "$HOME/src/ergodis-private/crates/ball-setup/src/evaluate.rs" "$tmp/evaluate.rs"
rustc --edition 2021 -O -C panic=abort -C lto=thin -A dead_code "$tmp/local.rs" \
 --extern ergodis_ball_setup="$ball" --extern ergodis_symmetric_power_l="$sym" \
 -L dependency="$lib" -L native="$flint" -C link-arg="-Wl,-rpath,$flint" -o "$tmp/compute"
export RAYON_NUM_THREADS=6
for d in 24 -3; do
 nice -n 10 choom -n 1000 -- "$tmp/compute" "$d" >"$tmp/out"
 case "${1:-check}" in
 generate) cp -- "$tmp/out" "$d.txt";;
 check) cmp -- "$tmp/out" "$d.txt";;
 *) exit 2;;
 esac
done
