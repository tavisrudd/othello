#!/usr/bin/env bash
set -eu
export SOURCE_DATE_EPOCH=1767225600 FORCE_SOURCE_DATE=1
d=/tmp/persistent/tavis/C1696
mkdir -p "$d"
nix develop 'path:./papers/ordered-allocation-tests#manuscript-pdf' --command bash -ec '
for pass in 1 2; do
 pdflatex -halt-on-error -file-line-error -interaction=nonstopmode -output-directory="$1" notes/C1696/walk.tex >"$1/texlog" || { tail -10 "$1/texlog"; exit 1; }
done
pdfinfo "$1/walk.pdf" |head -16
' _ "$d"
