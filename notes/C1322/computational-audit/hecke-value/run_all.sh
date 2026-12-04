#!/usr/bin/env bash
# Replay of the Hecke-value audit (fresh code; PARI/GP 2.17.3 from nixpkgs, gcc with OpenMP).
# Wall time on 8 threads: about 6 minutes (character_audit 75 s, gen_codes 140 s,
# euler_nodes 15 s, value 16 s, misc_checks 70 s), plus the optional archive replay.
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd)
W=${WORK:-$(mktemp -d)}
GP="nix shell nixpkgs#pari --command gp -q"
cd "$H"
HECKE_CHAR=$W/char.txt $GP character_audit.gp < /dev/null 2>&1 | grep -v Warning > character_audit.out
$GP budget_audit.gp < /dev/null 2>&1 | grep -v Warning > budget_audit.out
$GP misc_checks.gp < /dev/null 2>&1 | grep -v Warning > misc_checks.out
nix shell nixpkgs#gcc --command gcc -O3 -fopenmp -o "$W/euler_nodes" euler_nodes.c -lm
HECKE_OUT=$W/t1e3 HECKE_XMAX=1000 $GP gen_codes.gp < /dev/null > /dev/null 2>&1
"$W/euler_nodes" "$W/t1e3.table" "$W/t1e3.codes" 1.5 25 1250 1000 2>/dev/null | awk '{print "["$1","$2","$3","$4"]"}' > "$W/t1e3.gpv"
HECKE_CHAR=$W/char.txt HECKE_NODES=$W/t1e3.gpv $GP small_check.gp < /dev/null 2>&1 | grep -v Warning > small_check.out
HECKE_OUT=$W/x4e8 HECKE_XMAX=400000000 $GP --default nbthreads=8 gen_codes.gp < /dev/null 2>&1 | grep -v Warning
OMP_NUM_THREADS=8 "$W/euler_nodes" "$W/x4e8.table" "$W/x4e8.codes" 1.5 25 1250 100000000 200000000 400000000 > nodes_x4e8.txt
awk '{print "["$1","$2","$3","$4"]"}' nodes_x4e8.txt > "$W/x4e8.gpv"
HECKE_CHAR=$W/char.txt HECKE_NODES=$W/x4e8.gpv $GP value.gp < /dev/null 2>&1 | grep -v Warning > value.out
sha256sum "$W/x4e8.codes" "$W/x4e8.table" > code_stream.sha256
# Optional: replay of the archive's prime stream and moment collector (archive code, 8 jobs),
# with the trace table rebuilt from this audit's orbit table; see replay.out.
