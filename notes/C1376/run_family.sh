#!/usr/bin/env bash
# C1376 replay: bash notes/C1376/run_family.sh P   (from the repository root; P in 13 23 37)
# Runs family.py at every residue s mod P, 8 at a time, inside the density paper's pinned
# "detector" shell.  p=13: seconds; p=23: ~30 s per marking; p=37: ~10 min per marking.
set -euo pipefail
p=$1
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)
paper=$root/papers/sym5-griffiths-density
D=$paper/verification/detector-23
O=$root/notes/C1376
export PYTHONDONTWRITEBYTECODE=1
(cd "$D" && sha256sum --quiet -c SHA256SUMS)
mkdir -p "$O/out/p$p"
nix develop "path:$paper#detector" -c bash -c \
  "seq 0 $((p-1)) | xargs -P 8 -I{} sh -c 'python3 -s $O/family.py $D $p {} > $O/out/p$p/s\$(printf %02d {}).json'"
