#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
lib=${LIB:-$HOME/.cache/ergodis/target/ergodis-private/release/deps}
for file in manifest.sh local.rs local.sh run.sh spot.py spot.txt 24.txt -8.txt -3.txt -8.cert ../twists/d{24,-8,-3}.local; do
 sha256sum -- "$file"
 wc -c -- "$file"
done
for file in "${BIN:-$lib/ergodis_tools-ea85a802467d449a}" \
  "${BALL:-$lib/libergodis_ball_setup-98b0783f3225396a.rlib}" \
  "${SYM:-$lib/libergodis_symmetric_power_l-b3f0863c1444914b.rlib}" \
  "$HOME/src/ergodis-private/crates/ball-setup/src/evaluate.rs"; do
 (cd "$(dirname "$file")"; sha256sum "$(basename "$file")"; wc -c "$(basename "$file")")
done
