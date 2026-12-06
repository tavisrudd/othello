#!/usr/bin/env bash
# C1375 detector-23 replay.  Usage (from any directory):
#   bash notes/C1375/detector-23/replay.sh          # regenerate in a temp dir and compare (no writes)
#   bash notes/C1375/detector-23/replay.sh --write  # regenerate the tracked outputs in place
# Runtime: about 4 minutes, single core, < 1 GiB.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export PYTHONDONTWRITEBYTECODE=1
PYENV='let p = import <nixpkgs> {}; in p.python3.withPackages (ps: [ps.numpy ps.sympy])'
py() { nix shell --impure --expr "$PYENV" --command python3 "$@" 2> >(grep -v 'Nix search path' >&2); }

cd "$HERE"
sha256sum --quiet -c SHA256SUMS
OUT="$(mktemp -d)"
trap 'rm -rf "$OUT"' EXIT
py identities.py > "$OUT/identities.json"
py smoothness.py > "$OUT/smoothness.json"
py run.py > "$OUT/results.json"
py compare.py "$OUT/results.json" > "$OUT/comparison.json"
if [[ "${1:-}" == "--write" ]]; then
  cp "$OUT"/identities.json "$OUT"/smoothness.json "$OUT"/results.json "$OUT"/comparison.json "$HERE"/
  echo "outputs rewritten; refresh SHA256SUMS"
else
  for f in identities.json smoothness.json results.json comparison.json; do
    cmp "$OUT/$f" "$HERE/$f" && echo "match: $f"
  done
fi
