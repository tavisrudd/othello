#!/usr/bin/env bash
# Regenerate the binary rank jobs of the Paper A verification generators.
# Usage (from the Othello root, PARI/GP 2.17.3 on PATH):
#   bash notes/C1318/ergodis-frobenius-bench/gen-jobs.sh OUTDIR
# Writes OUTDIR/{octet,four-type,sextets,free-row}.jsonl, one job per line, and
# OUTDIR/gen-times.tsv with the wall time of each generator run. Each generator
# is also run in its default mode and compared byte for byte with its recorded
# output where one is committed.
set -euo pipefail
out=$(realpath "$1")
root=$(git rev-parse --show-toplevel)
ver="$root/papers/elliptic-integral-hodge/verification"
gp --version-short | grep -qx '2.17.3'
: > "$out/gen-times.tsv"
run() { # family dir env script
  local fam=$1 dir=$2 envv=$3 script=$4 t0 t1
  t0=$(date +%s.%N)
  (cd "$dir" && env "$envv=1" gp -fq -s 512M "$script" </dev/null) > "$out/$fam.jsonl"
  t1=$(date +%s.%N)
  printf '%s\t%s\n' "$fam" "$(echo "$t1 - $t0" | bc)" >> "$out/gen-times.tsv"
}
run octet     "$ver/octet"  OCTET_RANKS     octet-depth.gp
run four-type "$ver/checks" FOUR_TYPE_RANKS four-type-powers.gp
run sextets   "$ver/checks" CLUSTER_RANKS   clustered-sextets.gp
run free-row  "$ver/checks" FREE_ROW_RANKS  free-row-generation.gp
# Default-mode replays against the committed outputs (the generators' own checks).
(cd "$ver/octet" && sha256sum --quiet -c SHA256SUMS && gp -fq -s 512M octet-depth.gp </dev/null | cmp - octet-depth.json)
(cd "$ver/checks" && sha256sum --quiet -c SHA256SUMS && for n in four-type-powers free-row-generation; do
  gp -fq -s 512M "$n.gp" </dev/null | cmp - "$n.json"; done)
# clustered-sextets.gp has no committed default-mode output; its default run must still pass its requires.
cs=$(cd "$ver/checks" && gp -fq -s 512M clustered-sextets.gp </dev/null)
[[ $cs == '{'* ]]
wc -l "$out"/*.jsonl
