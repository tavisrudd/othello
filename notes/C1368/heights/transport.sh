#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
root=$(git rev-parse --show-toplevel)
base="$root/notes/C1349/arch-transport"
case "${1:-}" in diagonal|mixed|assemble) piece=$1 ;; *) exit 2 ;; esac
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
(cd "$base" && python3 -B inputs.py "$work")
ulimit -v 2097152
timeout 12m "${GREEN_PYTHON:-python3}" -B transport.py "$piece" "$work" "$work/output.json"
file=$piece
if [[ $piece == assemble ]]; then file=regulator; fi
if [[ ${2:-} == --record ]]; then cp "$work/output.json" "$file.json"; else cmp "$work/output.json" "$file.json"; fi
