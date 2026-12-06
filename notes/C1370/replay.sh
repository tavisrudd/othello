#!/usr/bin/env bash
# Run from the repository root, one step at a time.
set -euo pipefail
case_name=${1:?t6 or t4-3}
base=notes/C1370
dir=$base/$case_name
case "$case_name" in
  t6) parameter=6; period_script=$base/period.py; gp_script=$base/pari-check.gp; frame_script=$base/frames.py ;;
  t4-3) parameter=4/3; period_script=$dir/period.py; gp_script=$dir/pari-check.gp; frame_script=$dir/frames.py ;;
  *) exit 2 ;;
esac
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
sha256sum --quiet -c "$dir/bundle.sha256"
python3 -I "$base/local-factors.py" "$case_name" | cmp - "$dir/local-factors.json"
python3 -I "$frame_script" "$case_name" | cmp - "$dir/frames.json"
if [[ $case_name == t6 ]]; then
  python3 -I "$base/node-check.py" --check --evolve | cmp - "$dir/evolve.out"
fi
bash "$base/native.sh" "$case_name" --check
timeout 840s nice -n 10 nix shell nixpkgs#pari --command gp -q "$gp_script" > "$work/pari.out" 2>&1
# Nix progress and PARI stack-growth notices carry no arithmetic inputs.
sed -n -e '/^PARI version/p' -e '/^case = /p' -e '/^conductor_E/p' -e '/^discriminant/p' \
   -e '/^local p/p' -e '/^Neron_lattice/p' -e '/^u_/p' -e '/^Re_w2/p' -e '/^Omega_DW/p' \
   -e '/^Sym3 conductor/p' -e '/^cost_terms_bits/p' -e '/^FE_log2_error/p' -e '/^L.*_at_2/p' \
   "$work/pari.out" > "$work/pari.stable"
while IFS= read -r row; do
  [[ -z $row || "$row" == *'*** '* ]] || printf '%s\n' "$row"
done < "$dir/pari.out" | cmp - "$work/pari.stable"
python3 -I "$period_script" --check --pari "$dir/pari.out"
uvcmd=(uv run --offline -q --with python-flint==0.9.0 python)
timeout 890s nice -n 10 "${uvcmd[@]}" "$base/green.py" --t "$parameter" --output "$work/green.json"
cmp "$work/green.json" "$dir/green.json"
"${uvcmd[@]}" "$base/test.py" "$dir" | cmp - "$dir/comparison.json"
printf 'Verified %s\n' "$case_name"
