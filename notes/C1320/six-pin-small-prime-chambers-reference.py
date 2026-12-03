"""Cross-check the chamber formulas on specialized integral lattices."""

from itertools import product
from math import gcd
from pathlib import Path
from runpy import run_path

from sympy import Matrix


def determinant_columns(prime, free_depth, gap, word_matrix, saturated_basis):
    pin_depth = free_depth + gap
    pins = range(6)
    frees = range(6, 10)
    pin_words = list(product(range(2), repeat=6))
    values = []
    for word in pin_words:
        arguments = [(0, prime ** pin_depth) if bit else (1, t)
                     for t, bit in zip(pins, word)]
        matrix = Matrix([
            [(x if row < 3 else y) * t ** power for t, (x, y) in zip(pins, arguments)]
            for row, power in enumerate((0, 1, 2, 0, 1, 2))
        ])
        values.append(int(matrix.det()))
    content = gcd(*values)
    free_bases = [((1, t), (0, prime ** free_depth)) for t in range(10)]
    free_basis = saturated_basis(word_matrix(frees, free_bases))
    return [
        [value // content * int(free_basis[i, j])
         for value in values for i in range(free_basis.rows)]
        for j in range(free_basis.cols)
    ]


def main():
    reference = run_path(str(Path(__file__).with_name("check--six-pin-quartet-products.py")))
    for prime in (2, 3):
        for free_depth, gap in ((2, 0), (2, 1), (2, 2), (4, 5)):
            depths = [free_depth + gap] * 6 + [free_depth] * 4
            columns = reference["product_matrix"](depths, prime)
            expected = ([], [1, 1, 1])[gap] if gap < 2 else [1, 1, gap - 1, gap]
            valuations = reference["local_smith_valuations"](columns, prime, 26)
            assert [value for value in valuations if value] == expected

            columns += determinant_columns(
                prime, free_depth, gap, reference["word_matrix"], reference["saturated_basis"]
            )
            expected_augmented = [1, 1] if gap else []
            valuations = reference["local_smith_valuations"](columns, prime, 26)
            assert [value for value in valuations if value] == expected_augmented
    print("Eight specialized depth pairs verified, with and without the pinned determinant.")


if __name__ == "__main__":
    main()
