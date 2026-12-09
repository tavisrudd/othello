#!/bin/sh
set -eu
cd "$(dirname "$0")"
python code/check_connections.py > results/exact_checks.json
python code/check_slodowy.py > results/slodowy.json
OPENBLAS_NUM_THREADS=1 python code/check_paley_fft.py > results/paley_fft.json
OPENBLAS_NUM_THREADS=1 python code/check_reciprocal.py > results/reciprocal_run.txt
printf 'All four checks passed.\n'
