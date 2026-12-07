#!/usr/bin/env bash
# C1381 bundle replay. From the repository root:
#   nix shell nixpkgs#pari nixpkgs#gap nixpkgs#python3 -c bash notes/C1381/bundle/replay.sh
# Versions used on 2026-12-06: PARI/GP 2.17.3, GAP 4.15.1, Python 3 (standard library only).
# Regenerates every output in a temporary directory and compares byte for byte; the worktree is
# left unchanged. The default replay takes 2 to 3.5 minutes (2m14s and 3m15s measured on 2026-12-06),
# almost all of it jline2.g. LONG=1 also
# reruns the unpruned search jline.g (about 15 minutes), an independent route: it finds the same
# eight subgroups and a ninth that contains no complex-conjugation-type involution.
# rh.py and localclasses.g (added for repairs.md) take a few seconds each.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 groups.py --out "$tmp/groups.json"
cmp groups.json "$tmp/groups.json"
python3 rh.py > "$tmp/rh.out"
cmp rh.out "$tmp/rh.out"
gp -q sheets.gp > "$tmp/sheets.out" 2>&1
cmp sheets.out "$tmp/sheets.out"
gap -q level7.g 2>/dev/null | grep -v '^#I' > "$tmp/level7.out"
cmp level7.out "$tmp/level7.out"
gap -q localclasses.g 2>&1 | grep -v '^#I' > "$tmp/localclasses.out"
cmp localclasses.out "$tmp/localclasses.out"
gap -q jline2.g 2>&1 | grep -v '^#I' > "$tmp/jline2.out"
cmp jline2.out "$tmp/jline2.out"
if [ "${LONG:-0}" = 1 ]; then
  gap -q jline.g 2>&1 | grep -v '^#I' > "$tmp/jline.out"
  cmp jline.out "$tmp/jline.out"
fi
echo "replay OK"
