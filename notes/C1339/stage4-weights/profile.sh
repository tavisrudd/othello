#!/usr/bin/env bash
# Run in nix develop ~/src/ergodis/nix. Retain both arms before measurement.
set -euo pipefail
cd "$(dirname "$0")"
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
export CARGO_TARGET_DIR="$HOME/.cache/ergodis/target/othello-c1339"
export RUSTFLAGS="-L dependency=$(dirname "$lib") --extern ergodis=$lib"
retain="$HOME/src/ergodis-dev/scripts/retain-bin.sh"
arm() {
  local bin_name=$1 line source digest
  shift
  case "$bin_name" in
    signed-image-weights) source=solve.rs ;;
    fano-period-count) source=intersect.rs ;;
    fano-anchor-cost) source=anchor_cost.rs ;;
  esac
  digest=$(cat Cargo.toml "$source" | sha256sum | cut -c1-10)
  line=$(bash "$retain" "$PWD" "$bin_name" --label "$bin_name-$digest" "$@") || return 1
  # The script prints the path on a new build or after the idempotence prefix.
  awk '/^retained \// || /already retained with the same hash:/ {print $NF}' <<<"$line"
}
control=$(arm signed-image-weights --feature-variant checked --features checked-control)
candidate=$(arm signed-image-weights)
test -x "$control"
test -x "$candidate"
cpu=${PILOT_CPU:-2}
run() { taskset -c "$cpu" "$@"; }
tmp=$(mktemp -d "$CARGO_TARGET_DIR/profile.XXXXXXXX")
trap 'rm -rf -- "$tmp"' EXIT
for fixture in elliptic carry zero; do
  for bin in "$control" "$candidate"; do
    "$bin" < "$fixture.in" > "$tmp/claim"
    cmp "$fixture.cert" "$tmp/claim"
  done
done
for mode in --bench --bench-minor; do
  for events in instructions,cycles,branches,branch-misses cache-references,cache-misses; do
    for round in 1 2 3; do
      for bin in "$control" "$candidate"; do
        echo "$mode round=$round arm=$(basename "$bin")"
        run perf stat -x, -e "$events" -- "$bin" "$mode" 200 142849
      done
    done
  done
  run perf record -q -e cycles:u -o "$tmp/profile.data" -- "$candidate" "$mode" 700 142849
  perf report -i "$tmp/profile.data" --stdio --no-children --percent-limit 0.2 | head -45 || :
done
objdump -Cd "$candidate" | sed -n '/^[0-9a-f]* <signed_image_weights::minimum>:/,/^$/p; /^[0-9a-f]* <signed_image_weights::shifted_product>:/,/^$/p'
awk 'BEGIN{n=142849; print 1,1,1000000,n; print 1; for(i=0;i<n;i++) print 0,0,(i==n-1?1:11),i}' > "$tmp/slice"
for i in 1 2 3; do
  for bin in "$control" "$candidate"; do
    run time -f 'elapsed_s=%e max_rss_KiB=%M' "$bin" < "$tmp/slice"
  done
done
for size in 15873 69121 142849 1285633; do
  for i in 1 2 3; do run "$candidate" --bench 30 "$size"; done
done

# The period arms count the identical 45 witnessed squares with wide and
# coordinate-bounded period ranges. Both emit the complete histogram.
wide=$(arm fano-period-count --feature-variant wide --features wide-control)
tight=$(arm fano-period-count)
awk -f squares.awk certificate.txt > "$tmp/squares"
for extent in local full; do
  flags=()
  [[ $extent == full ]] && flags=(--full)
  "$wide" "${flags[@]}" < "$tmp/squares" > "$tmp/expected"
  "$tight" "${flags[@]}" < "$tmp/squares" > "$tmp/got"
  cmp "$tmp/expected" "$tmp/got"
  for events in instructions,cycles,branches,branch-misses cache-references,cache-misses; do
    for round in 1 2 3; do
      for bin in "$wide" "$tight"; do
        echo "$extent round=$round arm=$(basename "$bin")"
        run perf stat -x, -e "$events" -- "$bin" "${flags[@]}" < "$tmp/squares"
      done
    done
  done
  run perf record -q -F 3999 -e cycles:u -o "$tmp/profile.data" -- "$tight" "${flags[@]}" < "$tmp/squares"
  perf report -i "$tmp/profile.data" --stdio --no-children --percent-limit 0.3 | head -45 || :
  run time -f 'period elapsed_s=%e max_rss_KiB=%M' "$tight" "${flags[@]}" < "$tmp/squares"
done
objdump -Cd "$tight" | sed -n '/^[0-9a-f]* <fano_period_count::period>:/,/^$/p'
# Both arms visit identical mathematical box intersections; the reference
# includes a one-period guard band in each coordinate.
padded=$(arm fano-anchor-cost --feature-variant wide --features wide-control)
bounded=$(arm fano-anchor-cost)
for bin in "$padded" "$bounded"; do
  "$bin" < "$tmp/squares" | sed -E 's/(translation_candidates|candidates|elapsed_ns|ns_per_call|ns_per_box_sign_direction)=[0-9]+//g;s/ +/ /g' > "$tmp/$(basename "$bin").check"
done
cmp "$tmp/$(basename "$padded").check" "$tmp/$(basename "$bounded").check"
for events in instructions,cycles,branches,branch-misses cache-references,cache-misses; do
  for round in 1 2 3; do
    for bin in "$padded" "$bounded"; do
      echo "anchors round=$round arm=$(basename "$bin")"
      run perf stat -x, -e "$events" "$bin" < "$tmp/squares"
    done
  done
done
run perf record -q -F 3999 -e cycles:u -o "$tmp/anchor.data" -- "$bounded" < "$tmp/squares"
perf report -i "$tmp/anchor.data" --stdio --no-children --percent-limit 0.3 | head -45 || :
objdump -Cd "$bounded" | sed -n '/^[0-9a-f]* <fano_anchor_cost::period_scan>:/,/^$/p'
run time -f 'anchor elapsed_s=%e max_rss_KiB=%M' "$bounded" < "$tmp/squares"
