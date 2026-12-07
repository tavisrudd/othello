#!/usr/bin/env bash
# Replay of the exact computations of the paper.
#
# Usage (from the paper directory, inside the pinned toolchain):
#   nix develop "path:$PWD#manuscript" -c bash verification/replay.sh [--full]
#
# 1. Checks every file of torsor/, level3/ and prime/ against that directory's SHA256SUMS
#    (every file except SHA256SUMS itself must be listed).
# 2. Regenerates every output into a temporary directory and compares it byte for byte with
#    the tracked file.  Nothing is written into the tree.
# --full also reruns the unpruned subgroup search level3/jline-full.g (about 15 minutes).
# ERGODIS_RLIB=/path/to/libergodis.rlib additionally rebuilds torsor/tuples.rs and
# prime/genera.rs against the Ergodis library and compares their output; when it is unset these
# two routes are skipped with a notice.
# Tools: python3 (standard library only), gp (PARI/GP), gap (GAP), Singular, sha256sum, cmp;
# rustc only for the Ergodis routes.
set -euo pipefail

full=0
for arg in "$@"; do
    case "$arg" in
        --full) full=1 ;;
        *) echo "usage: $0 [--full]" >&2; exit 2 ;;
    esac
done

here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
cd -- "$here"

need() {
    for c in "$@"; do
        command -v "$c" >/dev/null 2>&1 || { echo "replay.sh: required command '$c' not found on PATH" >&2; exit 1; }
    done
}
need python3 gp gap Singular sha256sum cmp grep sed find mktemp sort comm dirname

py() { python3 -I -B "$@"; }

tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT

# ---------------------------------------------------------------- 1. hashes
for d in torsor level3 prime; do
    [[ -f "$d/SHA256SUMS" ]] || { echo "replay.sh: $d/SHA256SUMS missing" >&2; exit 1; }
    (cd -- "$d" && sha256sum -c --quiet SHA256SUMS)
    (cd -- "$d" && find . -maxdepth 1 -type f ! -name SHA256SUMS -printf '%f\n' | LC_ALL=C sort) > "$tmp/present"
    sed -E 's/^[0-9a-f]{64}  \*?//' "$d/SHA256SUMS" | LC_ALL=C sort > "$tmp/listed"
    unlisted=$(LC_ALL=C comm -23 "$tmp/present" "$tmp/listed")
    if [[ -n "$unlisted" ]]; then
        echo "replay.sh: files in $d not listed in $d/SHA256SUMS: $unlisted" >&2
        exit 1
    fi
done
echo "hashes OK"

check() {   # check <tracked file> <regenerated file>
    if ! cmp -- "$1" "$2"; then
        echo "replay.sh: MISMATCH $1" >&2
        exit 1
    fi
    echo "ok $1"
}

# ---------------------------------------------------------------- 2. torsor
py torsor/model.py > "$tmp/model.json";                 check torsor/model.json "$tmp/model.json"
(cd torsor && gp -q identities.gp) > "$tmp/identities.txt"; check torsor/identities.txt "$tmp/identities.txt"
(cd torsor && Singular -q identities.sing 2>&1) > "$tmp/identities-sing.txt"
check torsor/identities-sing.txt "$tmp/identities-sing.txt"
(cd torsor && python3 -I -B pencil.py | Singular -q 2>&1) > "$tmp/pencil.txt"
check torsor/pencil.txt "$tmp/pencil.txt"
py torsor/tuples.py > "$tmp/tuples.txt";                check torsor/tuples.txt "$tmp/tuples.txt"
py torsor/groups7.py > "$tmp/groups7.json";             check torsor/groups7.json "$tmp/groups7.json"

# ---------------------------------------------------------------- 3. level3
py level3/groups.py --out "$tmp/groups.json";           check level3/groups.json "$tmp/groups.json"
(cd level3 && gp -q sheets.gp 2>&1) > "$tmp/sheets.txt"; check level3/sheets.txt "$tmp/sheets.txt"
(cd level3 && gap -q level7.g 2>/dev/null | grep -v '^#I') > "$tmp/level7.txt"
check level3/level7.txt "$tmp/level7.txt"
(cd level3 && gap -q localclasses.g 2>&1 | grep -v '^#I') > "$tmp/localclasses.txt"
check level3/localclasses.txt "$tmp/localclasses.txt"
(cd level3 && gap -q jline-pruned.g 2>&1 | grep -v '^#I') > "$tmp/jline-pruned.txt"
check level3/jline-pruned.txt "$tmp/jline-pruned.txt"
if [[ "$full" = 1 ]]; then
    (cd level3 && gap -q jline-full.g 2>&1 | grep -v '^#I') > "$tmp/jline-full.txt"
    check level3/jline-full.txt "$tmp/jline-full.txt"
fi
# independent check of the groups printed by both searches (reads the tracked outputs)
py level3/avoiders.py level3/jline-pruned.txt level3/jline-full.txt > "$tmp/avoiders.json"
check level3/avoiders.json "$tmp/avoiders.json"

# ---------------------------------------------------------------- 4. prime
py prime/genera.py > "$tmp/genera.txt";                 check prime/genera.txt "$tmp/genera.txt"
py prime/checks.py > "$tmp/checks.json";                check prime/checks.json "$tmp/checks.json"

# ---------------------------------------------------------------- 5. optional Ergodis routes
ergodis="not replayed (ERGODIS_RLIB unset)"
if [[ -n "${ERGODIS_RLIB:-}" ]]; then
    need rustc
    lib=$(dirname -- "$ERGODIS_RLIB")
    rustc --edition=2024 -C panic=abort -O -L "dependency=$lib/deps" -L "dependency=$lib" \
        --extern "ergodis=$ERGODIS_RLIB" torsor/tuples.rs -o "$tmp/tuples"
    "$tmp/tuples" > "$tmp/tuples-rs.txt";               check torsor/tuples.txt "$tmp/tuples-rs.txt"
    rustc --edition=2024 -C panic=abort -C lto=thin -O -L "dependency=$lib/deps" -L "dependency=$lib" \
        --extern "ergodis=$ERGODIS_RLIB" prime/genera.rs -o "$tmp/genera"
    "$tmp/genera" > "$tmp/genera-rs.txt";               check prime/genera.txt "$tmp/genera-rs.txt"
    ergodis="replayed"
else
    echo "ERGODIS_RLIB not set: the Ergodis routes (tuples.rs, genera.rs) are not replayed"
fi

if [[ "$full" = 1 ]]; then scope="full (with jline-full.g)"; else scope="default (without jline-full.g)"; fi
echo "replay OK: hashes and all outputs match; scope $scope; Ergodis routes $ergodis"
