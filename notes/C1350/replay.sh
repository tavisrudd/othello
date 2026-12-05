#!/usr/bin/env bash
# C1350 replay: run from the repository root. PARI/GP 2.17.3 via nix; each script < 1 min, < 2 GiB.
set -euo pipefail
cd notes/C1350
for s in cm_fibres hecke smooth other_cm z_minus3 zhang_aux; do
  nix shell nixpkgs#pari --command gp -q -s 2G "$s.gp" < /dev/null > "$s.replay" 2>&1 || true
  if cmp -s "$s.replay" "$s.out"; then echo "$s: identical"; else echo "$s: DIFFERS"; fi
  rm -f "$s.replay"
done
