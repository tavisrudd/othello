#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
ulimit -v 4194304
sha256sum --quiet --strict -c SHA256SUMS
case "${1:---check}" in
    --check|--native)
        bash route-replay.sh "${1:---check}"
        python3 -B transport-run.py check
        ;;
    --transport)
        case "${2:-}" in
            diagonal|mixed|assemble)
                "${GREEN_PYTHON:-python3}" -B transport-run.py "$2"
                ;;
            *) printf 'Use --transport diagonal, mixed or assemble\n' >&2; exit 2 ;;
        esac
        ;;
    *) printf 'Use --check, --native or --transport PIECE\n' >&2; exit 2 ;;
esac
