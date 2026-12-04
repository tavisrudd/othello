#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../../.."
which_seed=${1:?Specify z or w}
case "$which_seed" in z|w) ;; *) exit 2;; esac
radius=${2:-7}
samples=${3:-32}
task_dir=notes/C1339/stage4e-analytic-fit
input_dir=notes/C1339/stage4e-complex
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
uv run --with numpy==2.5.5 --with scipy==1.18.1 python "$task_dir/fit.py" "$input_dir/$which_seed-points.npz" --radius "$radius" --check-radius "$((radius+1))" --samples "$samples" --output "$scratch/fit.npz"
uv run --with numpy==2.5.5 --with scipy==1.18.1 python "$task_dir/validate.py" "$input_dir/$which_seed-points.npz" "$input_dir/$which_seed-holdout.npz" "$scratch/fit.npz" --radius "$radius" --output "$scratch/validate.npz"
