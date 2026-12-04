#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
export LC_ALL=C
tmp=$(mktemp -d)
cleanup() {
    for name in z-output.jsonl w-output.jsonl z-refine.jsonl w-refine.jsonl audit.json; do
        if [[ -f "$tmp/$name" ]]; then rm -- "$tmp/$name"; fi
    done
    rmdir -- "$tmp"
}
trap cleanup EXIT
for marking in z w; do
    uv run --with numpy==2.5.5 --with sympy==1.14.0 \
        python pilot.py "$marking" > "$tmp/$marking-output.jsonl"
    uv run --with numpy==2.5.5 --with sympy==1.14.0 \
        python pilot.py "$marking" --refine > "$tmp/$marking-refine.jsonl"
done
uv run --with numpy==2.5.5 --with sympy==1.14.0 --with scipy==1.18.1 \
    --with python-flint==0.8.0 python audit.py > "$tmp/audit.json"
for name in z-output.jsonl w-output.jsonl z-refine.jsonl w-refine.jsonl audit.json; do
    case "${1:-}" in
        --generate) cp -- "$tmp/$name" "$name" ;;
        --check) cmp "$tmp/$name" "$name" ;;
        *) cat "$tmp/$name" ;;
    esac
done
