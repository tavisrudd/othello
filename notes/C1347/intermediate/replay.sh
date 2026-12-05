#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${GP:=gp}"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
for n in 16 24; do
  (ulimit -v 2500000; timeout 35s "$GP" -fq -s 256M "field$n.gp") > "$work/$n.txt"
done
cat "$work/16.txt" "$work/24.txt" | diff -u expected.txt -
echo 'intermediate class groups match'
