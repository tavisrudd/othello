#!/usr/bin/env bash
# New-kernel internal baseline only. The binary must be a retained host build.
set -euo pipefail
bin=${1:?pass retained ergodis-tools}
core=${2:-4}
root=${ERGODIS_CACHE_ROOT:-$HOME/.cache/ergodis}
out="$root/perf-c1737/$(date +%s)"
mkdir -p "$out"
(cd "$(dirname "$bin")"; sha256sum -c "$(basename "$bin").sha256")
choom -n 1000 -- uv run --no-project --with python-flint==0.9.0 python -B simultaneous.py >"$out/query"
cmd=(choom -n 1000 -- taskset -c "$core" "$bin" residue-join)
echo "$out"
cat /proc/loadavg >"$out/load"
for round in 1 2 3; do
  runs=(2000 4000)
  if ((round == 2)); then runs=(4000 2000); fi
  for n in "${runs[@]}"; do
    perf stat -x, -o "$out/$round-$n" -e instructions:u,cycles:u,branches:u,branch-misses:u,task-clock \
      "${cmd[@]}" --repeat "$n" <"$out/query" >"$out/answer-$round-$n"
    cmp "$out/answer-1-2000" "$out/answer-$round-$n"
  done
done
perf stat -x, -o "$out/cache" -e cache-references:u,cache-misses:u \
  "${cmd[@]}" --repeat 4000 <"$out/query" >"$out/answer-cache"
perf record -q -o "$out/perf.data" -e instructions:u -F 4000 \
  "${cmd[@]}" --repeat 40000 <"$out/query" >"$out/answer-profile"
perf report -i "$out/perf.data" --stdio --no-children --percent-limit 0.1 --sort symbol >"$out/symbols"
cmp "$out/answer-1-2000" "$out/answer-profile"
cmp "$out/answer-1-2000" "$out/answer-cache"
cat /proc/loadavg >>"$out/load"
