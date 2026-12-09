#!/usr/bin/env bash
# replay.sh OUTDIR -- regenerate every output of the C1416 bundle into OUTDIR.
#
# Copies the GP scripts into a private work directory, runs them there (each
# script reads common.gp; reconstruct.gp reads the trace JSONs just produced),
# writes the outputs to OUTDIR, then runs the cross-check against the external
# packet in ../intake.  Nothing is written into this directory unless OUTDIR
# is this directory (`make outputs`).
#
# Requires gp (PARI/GP) and either python3 with SymPy or uv.  Normally invoked
# by `make replay` / `make check`, which provide gp via nix and pin the CPU set.
# Any GP error (a failed identity or assertion) aborts the replay.
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
out=${1:?usage: replay.sh OUTDIR}
mkdir -p -- "$out"
out=$(cd -- "$out" && pwd)
command -v gp >/dev/null || { echo "replay.sh: gp not on PATH" >&2; exit 1; }
work=$(mktemp -d); trap 'rm -rf -- "$work"' EXIT
cp -- "$here"/*.gp "$work"/
run_gp() {  # run_gp NAME OUTPUT: NAME.gp -> OUTPUT, failing on any GP error output
  (cd "$work" && gp -q -D breakloop=0 "$1.gp" < /dev/null > "$2" 2> "$1.err")
  if [ -s "$work/$1.err" ]; then cat "$work/$1.err" >&2; echo "replay.sh: $1.gp failed" >&2; exit 1; fi
  cp -- "$work/$2" "$out/$2"
  echo "regenerated $2"
}
for name in hodge identities traces_p11 correspondence_p11 traces_p7 \
            traces_p5_collision traces_p5_redesign; do
  run_gp "$name" "$name.json"
done
run_gp reconstruct reconstruction.json
if python3 -c "import sympy" 2>/dev/null; then
  py=(python3 -I -B)
else
  py=(uv run --no-project --quiet --with sympy python3 -I -B)
fi
"${py[@]}" "$here/crosscheck.py" "$out" "$here/../intake" > "$out/crosscheck.txt"
echo "regenerated crosscheck.txt"
