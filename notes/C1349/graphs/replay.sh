#!/usr/bin/env bash
# Run from the Othello repository root in nix develop ~/src/ergodis/nix.
# Add PARI/GP, Singular and SageMath for the corresponding regeneration steps.
set -euo pipefail
graph=notes/C1349/graphs
export PYTHONDONTWRITEBYTECODE=1
rpc=${ERGODIS_RPC:-"$HOME/.cache/ergodis/target/ergodis/release/ergodis-rpc"}
case "${1:-check}" in
  check)
    sha256sum --strict --quiet -c "$graph/SHA256SUMS"
    python3 "$graph/geometry/check.py" --rpc "$rpc" --check
    python3 "$graph/transport/control.py" | cmp - "$graph/transport/control.json"
    python3 "$graph/assemble.py" | cmp - "$graph/rows.json"
    ;;
  domains)
    timeout 8m "${SAGE:-sage}" -python "$graph/check-lines.py" | cmp - "$graph/lines.json"
    ;;
  marking)
    shift
    test "$#" -eq 3
    bash "$graph/measure/replay.sh" "$@"
    ;;
  *) printf 'Usage: %s [check|domains|marking P SOURCE SIGNED_MARKING]\n' "$0" >&2; exit 2 ;;
esac
