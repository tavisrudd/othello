#!/usr/bin/env bash
# Replay from any working directory; never inherit a partial-selection setting.
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
case "${1:-}" in
  --fast|--full) mode=$1 ;;
  *) echo "Usage: $0 --fast|--full" >&2; exit 2 ;;
esac
if (( $# != 1 )); then echo 'Specify exactly one mode.' >&2; exit 2; fi
unset CM_DIVISOR_LIBRARY CM_DIVISOR_ONLY CM_DIVISOR_SMALL CM_DIVISOR_FOUR_FACTOR CM_SURFACE_BINARY
sha256sum -c SHA256SUMS
command -v gp >/dev/null || { echo 'PARI/GP (gp) is required' >&2; exit 1; }
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
run() {
  local stack=$1 script=$2 expected=$3
  shift 3
  echo "Replaying $script against $expected"
  env "$@" gp -fq -s "$stack" "$script" </dev/null >"$tmp/out" 2>"$tmp/err"
  if [[ -s "$tmp/err" ]]; then cat "$tmp/err" >&2; return 1; fi
  cmp "$tmp/out" "$expected"
}
python3 check_results.py
python3 seventh_cyclotomic.py >"$tmp/seventh"
cmp "$tmp/seventh" seventh_cyclotomic.jsonl
python3 jacobian_cube.py >"$tmp/cube"
cmp "$tmp/cube" jacobian_cube.json
python3 residue_products.py --blocks "$tmp/residue-blocks" >"$tmp/residue"
cmp "$tmp/residue" residue_products.jsonl
cmp "$tmp/residue-blocks" residue_blocks.jsonl
"${CXX:-c++}" -O2 -std=c++17 jacobian_cube_pfaffian.cpp -o "$tmp/cube-pfaffian"
"$tmp/cube-pfaffian" >"$tmp/pfaffian"
cmp "$tmp/pfaffian" jacobian_cube_pfaffian.txt
run 1G content-smoke.gp content-smoke.txt CM_DIVISOR_LIBRARY=1
run 1G conjugation-smoke.gp conjugation-smoke.txt CM_DIVISOR_LIBRARY=1
run 900M cyclotomic-surface.gp cyclotomic-surface.json
run 1G rm-fourfold.gp rm-fourfold.json CM_DIVISOR_LIBRARY=1
if [[ $mode == --full ]]; then
  run 3G trace-ideal.gp trace-ideal-four-factor.json CM_DIVISOR_FOUR_FACTOR=1
  run 4G closeout.gp closeout.json CM_DIVISOR_LIBRARY=1
  run 3G modular-ranks.gp modular-ranks.json CM_DIVISOR_LIBRARY=1
  run 4G trace-ideal.gp trace-ideal.json
fi
echo "Verification passed ($mode)."
