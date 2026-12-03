#!/usr/bin/env bash
# Replay of the C1320 codimension-four review checks.  From this directory:
#   bash run.sh            (needs uv; about ten minutes on 20 cores)
# Every line of certificates.jsonl is one JSON record printed by review_codim4.py.
set -euo pipefail
py() { uv run -q --with numpy==2.3.5 python3 review_codim4.py "$@"; }
{
  py fivepin
  py hubs 2
  py hubs 3
  py hubs 5
  py split 2 4 20000 7
  py split 2 6 40000 8
  py split 3 3 40000 7
  py split 5 2 5000 7
  py replay 2 6 600 1
  py replay 2 9 400 2
  py replay 3 5 500 3
  py replay 5 4 300 4
  py replay 7 3 200 5
  py scan-distinct 2 6 400 22
  py scan-distinct 3 5 300 27
  py exhaust 2 2 0 1 20
  py exhaust 3 2 0 1 20
  py exhaust 2 3 30000 2 20
  py exhaust 2 6 6000 3 20
  py exhaust 3 4 6000 4 20
  py exhaust 5 3 3000 5 20
} > certificates.jsonl
py replay-misses certificates.jsonl >> certificates.jsonl
