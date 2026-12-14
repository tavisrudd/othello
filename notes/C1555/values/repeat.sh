#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
case "$1" in
 traces)
 bin=${BIN:-$HOME/.cache/ergodis/target/ergodis-private/release/deps/ergodis_tools-ea85a802467d449a}
 for spec in '-336,968 2640000001' '-84,-121 330000001'; do
  read -r ab end <<<"$spec"
  echo "$ab $end"
  nice -n 10 choom -n 1000 -- "$bin" symmetric-power-l ap --curve "0,0,0,$ab" --range 2 "$end" --verify --threads 10 | sed -E 's/ +(seconds|us_per_prime_wall)=.*$//'
 done;;
 values|tails)
lib=${LIB:-$HOME/.cache/ergodis/target/ergodis-private/release/deps}
ball=${BALL:-$lib/libergodis_ball_setup-98b0783f3225396a.rlib}
sym=${SYM:-$lib/libergodis_symmetric_power_l-b3f0863c1444914b.rlib}
flint=${FLINT:-/nix/store/163bhc7ifqvqmyc6l7fgn540xv8yz53l-flint-3.6.0/lib}
tmp=$(mktemp -d)
trap 'rm -f "$tmp/local.rs" "$tmp/evaluate.rs" "$tmp/compute"; rmdir "$tmp"' EXIT
cp repeat.rs "$tmp/local.rs"
ln -s "$HOME/src/ergodis-private/crates/ball-setup/src/evaluate.rs" "$tmp/evaluate.rs"
rustc --edition 2021 -O -C panic=abort -C lto=thin -A dead_code "$tmp/local.rs" \
 --extern ergodis_ball_setup="$ball" --extern ergodis_symmetric_power_l="$sym" \
 -L dependency="$lib" -L native="$flint" -C link-arg="-Wl,-rpath,$flint" -o "$tmp/compute"
export RAYON_NUM_THREADS=9
 for d in -3 24; do
  nice -n 10 choom -n 1000 -- "$tmp/compute" "$d" "$1"
 done;;
 *) exit 2;;
esac
