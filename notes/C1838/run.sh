#!/usr/bin/env bash
# Regenerate results.jsonl. Deterministic for any thread count.
set -euo pipefail
cd "$(dirname "$0")"
export CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-$HOME/.cache/othello/c1838-target}"
export RAYON_NUM_THREADS="${RAYON_NUM_THREADS:-12}"
(cd kernel && cargo build --release --locked --quiet)
cap="$CARGO_TARGET_DIR/release/cap-rules"
# Four rules perfect on the C1836 parents, their shared lookahead, the best
# rule there without lookahead, one tuned on larger boards, two from order 13.
rules=(--rule "isolated,unguarded" --rule "unguarded any,-degree min"
  --rule "unguarded any,even degrees" --rule unguarded --rule "triples,isolated"
  --rule "unguarded,-triples" --rule "even degrees,conflicts"
  --rule "isolated any,degree max,-pairs")
$cap parents "${rules[@]}"
$cap search -q 23 --low 1 --high 2 --parents --terms 2
for range in "11 8 24" "17 24 48" "23 8 24" "23 24 48" "31 24 48" "43 24 48" \
  "23 48 80" "31 48 80" "43 48 80" "23 80 128" "31 80 128"; do
  read -r q low high <<<"$range"
  $cap test -q "$q" --low "$low" --high "$high" --roots 200 "${rules[@]}"
done
for range in "23 48 80" "31 48 80" "43 48 80" "31 80 128"; do
  read -r q low high <<<"$range"
  $cap search -q "$q" --low "$low" --high "$high" --roots 120 --seed train --keep 20 --hard
done
for q in 5 7 11 13 17; do $cap sweep -q "$q" --terms 3 --limit 2000000; done
