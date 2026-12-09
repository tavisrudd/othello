#!/bin/sh
set -eu
cd "$(dirname "$0")"
src="$PWD"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cd "$tmp"
for name in atkin_lehner collision5 redesign5; do
  "${CXX:-g++}" -O3 -std=c++17 "$src/$name.cpp" -o "$name"
done
./atkin_lehner > traces11.csv
./collision5 > traces5.csv
./redesign5 > redesign_traces5.csv
cp "$src/verify_tate.py" "$src/verify_followup.py" .
python3 verify_tate.py > results11.json
python3 verify_followup.py > results_followup.json
for name in traces11.csv traces5.csv redesign_traces5.csv results11.json results_followup.json; do
  cmp "$src/$name" "$name"
  printf '%s: exact match\n' "$name"
done
