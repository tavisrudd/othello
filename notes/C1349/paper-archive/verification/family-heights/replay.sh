#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
ulimit -v 4194304
python3 -B manifest.py --check
case "${1:---check}" in
    --check) python3 -B replay.py --check ;;
    --native)
        source ./native-env.sh
        python3 -B replay.py --native
        ;;
    --transport)
        case "${2:-}" in
            diagonal|mixed|assemble)
                (cd real && "${GREEN_PYTHON:-python3}" -B transport-run.py "$2")
                ;;
            *) printf 'Use --transport diagonal, mixed or assemble\n' >&2; exit 2 ;;
        esac
        ;;
    *) printf 'Use --check, --native or --transport PIECE\n' >&2; exit 2 ;;
esac
