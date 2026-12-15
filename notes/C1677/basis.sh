#!/usr/bin/env bash
# Replay the rank inputs from the root of the Othello tree.
set -euo pipefail
rev=a7410686b181cbf5a26902fcacd3b7d35401ea75
src=papers/sym5-fano-selmer/verification
tree=ccd31ce93faff2ead8b4a5fa0207692ea014efe6
test "$(git rev-parse "$rev:$src")" = "$tree"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
git archive "$rev" "$src" | tar -xf - -C "$work"
export work tree PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
cd "$work/$src"
export gmpdev=$(nix build --no-link --print-out-paths nixpkgs#gmp.dev)
export gmplib=$(nix build --no-link --print-out-paths nixpkgs#gmp.out)
nix shell nixpkgs#pari nixpkgs#sage nixpkgs#gcc -c bash <<'REPLAY'
set -euo pipefail
unset PYTHONOPTIMIZE
sha256sum --quiet -c SHA256SUMS
pariprefix=$(dirname "$(dirname "$(command -v gp)")")
cc -O3 -std=c11 hecke_prime_stream.c -I"$pariprefix/include" -L"$pariprefix/lib" -lpari -o "$work/stream"
c++ -O3 -std=c++17 hecke_prime_moments.cpp -I"$gmpdev/include" -L"$gmplib/lib" -lgmpxx -lgmp -o "$work/moments"
sage -python -c 'from sage.version import version; from sage.all import pari; assert __debug__ and version=="10.9" and tuple(map(int,pari("version()")))==(2,17,3)'
check_result() {
    local name=$1
    echo "checking $name" >&2
    sage -python "$name.py" | cmp - "$name.json"
}
run_upper() {
    for name in selmer_descent_fields selmer_descent_rows descent_models residue_markings selmer_unit_basis selmer_relative_regulator hecke_value_estimate hecke_unit_separation hecke_ray_character; do
        check_result "$name"
    done
}
run_lower() {
    for name in source_orbits detector_rows twist_target twist_fixed_lines rational_pair_97 transport_table; do
        check_result "$name"
    done
    sage -python rational_pair_chords.py >&2
    for entry in '23 z 9' '23 z -9' '23 w 3' '23 w -3' '97 z 38' '97 z -38' '97 w 39' '97 w -39'; do
        set -- $entry
        mode=batched
        if [ "$1" = 23 ]; then mode=k1; fi
        echo "checking $entry" >&2
        sage -python k1_marked_sums.py "$1" "$2" "$3" --enumerator "$mode" --chords --cross-check | cmp - "marked-sums-k1/$1-$2-$3.json"
    done
    check_result k1_independence_row
}
run_integral() {
    sage -python hecke_value_integral.py --stream "$work/stream" --collector "$work/moments" --jobs 10 | cmp - hecke_value_integral.json
}
run_upper & upper=$!
run_lower & lower=$!
run_integral & integral=$!
rc=0
for job in "$upper" "$lower" "$integral"; do wait "$job" || rc=1; done
test "$rc" = 0
sha256sum --quiet -c SHA256SUMS
sage -python - <<'PY'
import hashlib, json, os, pathlib
def digest(name):
    data = pathlib.Path(name).read_bytes()
    return [len(data),hashlib.sha256(data).hexdigest()]
files = [line.split("  ",1)[1] for line in pathlib.Path('SHA256SUMS').read_text().splitlines()]
assert len(set(files)) == len(files) == 112
checks = [s+'.json' for s in ('selmer_descent_fields selmer_descent_rows descent_models residue_markings selmer_unit_basis selmer_relative_regulator hecke_value_estimate hecke_unit_separation hecke_ray_character hecke_value_integral source_orbits detector_rows twist_target twist_fixed_lines rational_pair_97 transport_table k1_independence_row').split()]
checks += [f'marked-sums-k1/{p}-{v}-{s*d}.json' for p,v,d in [(23,'z',9),(23,'w',3),(97,'z',38),(97,'w',39)] for s in [-1,1]]
assert len(checks)==25 and set(checks)<=set(files)
print(json.dumps(dict(tree=os.environ['tree'],sage='10.9',pari='2.17.3',matches=sorted(checks),
    independent_chord_assertions=True,markings_653='read from archive only',
    bytes_and_sha256={f:digest(f) for f in files+['SHA256SUMS']}),sort_keys=True,indent=2))
PY
REPLAY
