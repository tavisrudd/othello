#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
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
for check in verify.py ../main/visual-guide-sources/check_labels.py; do
  uv run --no-project --with pymupdf python -B "$check" "$work/$name.pdf"
done
case "${1:---check}" in
  --write) cp "$work/$name.pdf" "$name.pdf";;
  --check) cmp "$work/$name.pdf" "$name.pdf";;
  *) exit 2;;
esac
