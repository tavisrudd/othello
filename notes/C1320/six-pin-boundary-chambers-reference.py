"""Independent HNF and modular Smith controls for the prime-five boundary."""
from pathlib import Path
from runpy import run_path

root = Path(__file__).parent
quartet = run_path(str(root / 'check--six-pin-quartet-products.py'))
reference = run_path(str(root / 'six-pin-small-prime-chambers-reference.py'))
for free, gap in ((0, 0), (0, 1), (0, 2), (0, 4), (1, 3), (3, 5)):
    depths = [free + gap] * 6 + [free] * 4
    columns = quartet['product_matrix'](depths, 5)
    got = [x for x in quartet['local_smith_valuations'](columns, 5, 26) if x]
    assert got == ([gap - 1] * 2 if gap >= 2 else [])
    columns += reference['determinant_columns'](
        5, free, gap, quartet['word_matrix'], quartet['saturated_basis'])
    assert not [x for x in quartet['local_smith_valuations'](columns, 5, 26) if x]
print('Six prime-five depth pairs verified, with and without the pinned determinant.')
for prime, free, gap, expected, augmented in (
    (2, 0, 2, [], []),
    (2, 0, 3, [1, 1, 1, 1, 1], [1, 1, 1]),
    (2, 0, 5, [1, 1, 1, 3, 3], [1, 1, 1]),
    (2, 1, 4, [3, 3], []),
    (3, 0, 4, [3, 3], []),
    (3, 1, 1, [1, 1, 1], [1]),
    (3, 1, 4, [1, 4, 4], [1]),
):
    depths = [free + gap] * 6 + [free] * 4
    columns = quartet['product_matrix'](depths, prime)
    got = [x for x in quartet['local_smith_valuations'](columns, prime, 26) if x]
    assert got == expected
    columns += reference['determinant_columns'](
        prime, free, gap, quartet['word_matrix'], quartet['saturated_basis'])
    got = [x for x in quartet['local_smith_valuations'](columns, prime, 26) if x]
    assert got == augmented
print('Seven small-prime boundary pairs verified, with and without the pinned determinant.')
