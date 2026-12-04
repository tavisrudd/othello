#!/usr/bin/env bash
# Check the marked-plane example with the retained ramified evaluator.
set -euo pipefail
cd "$(dirname "$0")"
lib=${ERGODIS_RLIB:-"$HOME/.cache/ergodis/target/ergodis/debug/deps/libergodis-d084198c99ed27c7.rlib"}
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
cp hensel_ramified.rs "$scratch/"
python3 - "$scratch/segre_offsets.rs" <<'PY'
from pathlib import Path
import sys

source = Path("segre_offsets.rs").read_text()
marker = "        let actual = points.map(offset);"
assert source.count(marker) == 1, "expected a unique marked-offset check"
instrumentation = r"""
        if masks == [2, 0] {
            assert_eq!(pivots, [1, 2]);
            assert_eq!(parameters, [0, 0, 10, 7, 1, 4]);
            assert_eq!(seed, [0, 0]);
            assert_eq!(
                super::jacobian(equations, parameters),
                [
                    [5, 0, 5, 0, 5, 0],
                    [9, 5, 9, 5, 9, 5],
                    [10, 9, 0, 9, 0, 9],
                    [0, 10, 0, 0, 0, 0],
                ]
            );
            assert_eq!(
                equations(parameters.map(Ball::integer)).map(|value| value.coefficient(2)),
                [0, 5, 1, 10]
            );
            let jet = [3, 10, 8, 0, 0, 0];
            for ((value, constant), linear) in line.into_iter().zip(parameters).zip(jet) {
                let expected = Ball::integer(constant) + Ball::monomial(linear, 2);
                assert!((value - expected).order >= 4);
            }
            let expected_orders = [4, 4, 0, 0, 0];
            let expected_w = [10, 2, 7, 2, 7];
            let expected_y = [1, 2, 8, 3, 8];
            for (j, [x, y]) in points.into_iter().enumerate() {
                let w = Ball::integer(116) * x - Ball::integer(631);
                let ordinate = Ball::integer(116) * y;
                let order = expected_orders[j]; // u^2 = s
                assert_eq!((w.order, ordinate.order), (order, order));
                assert_eq!(w.coefficient(order), expected_w[j]);
                assert_eq!(ordinate.coefficient(order), expected_y[j]);
            }
            assert_eq!(actual, [4, 2, 0, 0, 0]);
            println!("marked plane witness verified");
        }
"""
Path(sys.argv[1]).write_text(source.replace(marker, marker + "\n" + instrumentation))
PY
rustc --edition=2024 -O -C panic=abort -L "dependency=$(dirname "$lib")" \
  --extern "ergodis=$lib" "$scratch/hensel_ramified.rs" -o "$scratch/marked"
"$scratch/marked" --segre-offsets > "$scratch/output"
test "$(grep -c -x 'marked plane witness verified' "$scratch/output")" -eq 1
echo 'Marked plane Jacobian, first jet, leading residues, and offset verified.'
