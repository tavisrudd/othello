#!/usr/bin/env bash
# Replay for C1362. Default: native Ergodis F_2 kernels cross-checked against the portable
# eliminator. --portable: pure Python standard library only (independent replay).
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
ulimit -v 4194304
sha256sum --quiet --strict -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
export CERT_OUT="$work/certificate.json"
compare() { diff <(grep -v f2_backend certificate.json) <(grep -v f2_backend "$CERT_OUT") && echo "certificate matches"; }
if [[ "${1:-}" == --portable ]]; then
    timeout 600 python3 divided_pushforward.py --portable
    compare
    exit 0
fi
: "${ERGODIS_RLIB:?set ERGODIS_RLIB to the Ergodis rlib recorded in README.md}"
lib=$(realpath -- "$ERGODIS_RLIB")
timeout 120 rustc +1.95.0 --edition=2024 -O rank_native.rs --extern "ergodis=$lib" \
    -L "dependency=$(dirname -- "$lib")" -o "$work/rank_native" > "$work/compile.log" 2>&1 \
    || { head -n 20 "$work/compile.log" >&2; exit 1; }
timeout 600 python3 divided_pushforward.py "$work/rank_native"
compare
