#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p results
export PYTHONDONTWRITEBYTECODE=1
python code/audit.py | tee results/run.txt
python code/equilibrium.py | tee results/equilibrium_run.txt
python code/orbits.py | tee results/orbits_run.txt
python code/rigid_graph.py | tee results/rigid_graph_run.txt
