#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python=${PYTHON:-python3}
sage=${SAGE:-sage}
gp=${GP:-gp}
singular=${SINGULAR:-Singular}

check_inputs() {
    sha256sum --strict --quiet -c SHA256SUMS
    "$python" geometry/check.py --gp "$gp" --singular "$singular" --check
    GP="$gp" "$python" transport/control.py | cmp - transport/control.json
    "$python" assemble.py | cmp - rows.json
}

check_domains() {
    timeout 8m "$sage" -python check-lines.py | cmp - lines.json
}

check_marking() {
    local p=$1 source=$2 marking=$3
    local name="$p-$source-$marking"
    local expected="measure/$name.json"
    local options=()
    case "$name" in
        23-z-9)
            expected="previous-paper/marked-sums-k2/$name.json"
            options=(--seed --verify-trace)
            ;;
    esac
    timeout 12m "$sage" -python measure/marked_sums.py \
        "$p" "$source" "$marking" --binary "$scratch/enumlines" \
        --workers "${GRAPH_WORKERS:-2}" "${options[@]}" >"$scratch/$name.json"
    cmp "$expected" "$scratch/$name.json"
    if [[ "$name" == 167-z--42 ]]; then
        timeout 12m "$sage" -python measure/marked_sums.py \
            "$p" "$source" "$marking" --binary "$scratch/enumlines" \
            --workers "${GRAPH_WORKERS:-2}" --enumerator k1 --verify-trace \
            >"$scratch/$name-reference.json"
        cmp "$expected" "$scratch/$name-reference.json"
    fi
}

prepare_markings() {
    scratch=$(mktemp -d)
    trap 'rm -rf -- "$scratch"' EXIT
    "${CC:-cc}" -std=c17 -O3 support/enumlines.c -o "$scratch/enumlines"
}

all_markings() {
    prepare_markings
    check_marking 23 z 9
    check_marking 167 z 42
    check_marking 167 z -42
    check_marking 167 w 108
    check_marking 167 w -108
    check_marking 223 z 22
    check_marking 223 z -22
    check_marking 223 w 133
    check_marking 223 w -133
}

case "${1:-check}" in
    check) check_inputs ;;
    domains) check_domains ;;
    marking)
        shift
        test "$#" -eq 3
        prepare_markings
        check_marking "$@"
        ;;
    all) check_inputs; check_domains; all_markings ;;
    *) printf 'Usage: %s [check|domains|marking P SOURCE SIGNED_MARKING|all]\n' "$0" >&2; exit 2 ;;
esac
