#!/usr/bin/env bash
# Run from the Othello root. An optional prime, source and marking select one row.
set -euo pipefail

measure=notes/C1349/graphs/measure
paper=papers/sym5-fano-selmer/verification
rpc=${ERGODIS_RPC:-"$HOME/.cache/ergodis/target/ergodis/release/ergodis-rpc"}
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
"${CC:-cc}" -O3 notes/C1322/computational-audit/fixed-lines/enumlines.c -o "$scratch/enumlines"

check_marking() {
    local p=$1 source=$2 marking=$3
    local name="$p-$source-$marking"
    local expected="$measure/$name.json"
    local options=()
    case "$name" in
        23-z-9)
            expected="$paper/marked-sums-k2/$name.json"
            options=(--seed --verify-trace)
            ;;
    esac
    OPENBLAS_NUM_THREADS=1 timeout 12m "${SAGE:-sage}" -python "$measure/marked_sums.py" \
        "$p" "$source" "$marking" --binary "$scratch/enumlines" --rpc "$rpc" \
        --workers "${GRAPH_WORKERS:-2}" "${options[@]}" >"$scratch/$name.json"
    cmp "$expected" "$scratch/$name.json"
    if [[ "$name" == 167-z--42 ]]; then
        OPENBLAS_NUM_THREADS=1 timeout 12m "${SAGE:-sage}" -python "$measure/marked_sums.py" \
            "$p" "$source" "$marking" --binary "$scratch/enumlines" --rpc "$rpc" \
            --workers "${GRAPH_WORKERS:-2}" --enumerator k1 --verify-trace \
            >"$scratch/$name-reference.json"
        cmp "$expected" "$scratch/$name-reference.json"
    fi
}

case $# in
    0)
        check_marking 23 z 9
        check_marking 167 z 42
        check_marking 167 z -42
        check_marking 167 w 108
        check_marking 167 w -108
        check_marking 223 z 22
        check_marking 223 z -22
        check_marking 223 w 133
        check_marking 223 w -133
        ;;
    3) check_marking "$@" ;;
    *) printf 'Usage: %s [P SOURCE MARKING]\n' "$0" >&2; exit 2 ;;
esac
