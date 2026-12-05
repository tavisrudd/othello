#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${GP:=gp}"
out=$(mktemp)
trap 'rm -f -- "$out"' EXIT
"$GP" -fq -s 384M fields.gp > "$out"
grep -qxF 'sig [6, 21]' "$out"
diff -u field.txt "$out"
"$GP" -fq -s 64M octic.gp > "$out"
grep -qxF 'octic_degree=8 class_number=1 bnfcertify=1' "$out"
echo 'degree-48 compositum and certified octic class group match'
