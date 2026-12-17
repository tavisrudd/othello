#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$(realpath "$0")")"
public="../../../../../papers/summary/guides/two-hard-problems-one-fool"
export SOURCE_DATE_EPOCH=1797465600 UV_SYSTEM_CERTS=true
work=$(mktemp -d)
trap 'rm -f "$work"/projective-cap-game.{aux,log,out,pdf}; rmdir "$work"' EXIT
name=projective-cap-game
for pass in 1 2; do
  pdflatex -halt-on-error -interaction=batchmode -output-directory="$work" -jobname="$name" guide.tex || {
    tail -15 "$work/$name.log"
    exit 1
  }
done
if grep -Em 5 'Overfull|Missing character|Warning|^!' "$work/$name.log"; then exit 1; fi
uv run --no-project --with pymupdf python -B verify.py "$work/$name.pdf"
case "${1:---check}" in
  --write) cp "$work/$name.pdf" "$public/guide.pdf";;
  --check) cmp "$work/$name.pdf" "$public/guide.pdf";;
  *) exit 2;;
esac
uv run --no-project --with pymupdf python -B collection.py "${1:---check}"
