#!/usr/bin/env bash
# Run in the heights manuscript Nix shell (see verification/README.md).
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
case "${1:---check}" in --check|--write) ;; *) echo 'Expected --check or --write' >&2; exit 2 ;; esac
ulimit -v 4194304
export SOURCE_DATE_EPOCH=1796515200 FORCE_SOURCE_DATE=1 TZ=UTC
work=$(mktemp -d "$(pwd)/.report-build.XXXXXX")
trap 'rm -rf -- "$work"' EXIT
for pass in 1 2; do
    if ! timeout 120 pdflatex -halt-on-error -interaction=nonstopmode -output-directory="$work" report.tex > "$work/pass"; then
        tail -30 "$work/pass" >&2
        exit 1
    fi
done
if rg -q 'undefined references|multiply defined|Overfull' "$work/report.log"; then
    rg 'undefined references|multiply defined|Overfull' "$work/report.log" >&2
    exit 1
fi
if [[ "${1:---check}" == --write ]]; then
    cp -- "$work/report.pdf" report.pdf
else
    cmp -- "$work/report.pdf" report.pdf
fi
