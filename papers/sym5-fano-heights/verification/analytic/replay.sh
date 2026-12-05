#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
export LC_ALL=C
: "${PARI_PREFIX:?Set PARI_PREFIX to the PARI 2.17.3 installation prefix}"

if [[ $(pkg-config --modversion flint) != 3.6.0 ]]; then
    printf '%s\n' 'FLINT 3.6.0 is required.' >&2
    exit 1
fi

scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
read -r -a flint_flags <<< "$(pkg-config --cflags --libs flint)"
flint_libdir=$(pkg-config --variable=libdir flint)
"${CC:-cc}" -std=c11 -O2 -Wall -Wextra -Werror central_derivative.c \
    -I"$PARI_PREFIX/include" -L"$PARI_PREFIX/lib" "${flint_flags[@]}" \
    -Wl,-rpath,"$flint_libdir:$PARI_PREFIX/lib" -lpari -lm -o "$scratch/central_derivative"

run() (
    ulimit -v 3800000
    timeout -k 5s 840s "$scratch/central_derivative" "$1"
)

case "${1:---check}" in
    --check)
        python3 replay.py
        "$PARI_PREFIX/bin/gp" -f -q -s 100000000 prime-control.gp </dev/null >"$scratch/prime-control.txt"
        diff -u prime-control.txt "$scratch/prime-control.txt"
        for mode in primary control; do
            run "$mode" >"$scratch/$mode.json"
            diff -u "$mode.json" "$scratch/$mode.json"
        done
        printf '%s\n' 'Both analytic and local coefficient certificates replayed exactly.'
        ;;
    --stdout)
        case "${2:-primary}" in
            primary|control|pilot) run "${2:-primary}" ;;
            *) exit 2 ;;
        esac
        ;;
    *) printf '%s\n' 'usage: bash replay.sh [--check | --stdout [primary|control|pilot]]' >&2; exit 2 ;;
esac
