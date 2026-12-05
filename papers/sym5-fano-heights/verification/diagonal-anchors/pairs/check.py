"""Exact witness checks in Z[zeta], zeta^2 + zeta + 1 = 0."""
from itertools import combinations
import json
from pathlib import Path

ZERO = (0, 0)
ONE = (1, 0)
POWERS = (ONE, (0, 1), (-1, -1))

def sub(x, y):
    return (x[0] - y[0], x[1] - y[1])

def mul(x, y):
    a, b = x
    c, d = y
    return (a*c - b*d, a*d + b*c - b*d)

def conj(x):
    return (x[0] - x[1], -x[1])

def norm(x):
    a, b = x
    answer = a*a - a*b + b*b
    assert mul(x, conj(x)) == (answer, 0)
    # Independent determinant of multiplication by x in basis (1, zeta).
    assert answer == a*(a-b) + b*b
    return answer

def divide_pi(x):
    a, b = x
    assert (2*a-b) % 3 == (a+b) % 3 == 0
    quotient = ((2*a-b)//3, (a+b)//3)
    assert mul((1, -1), quotient) == x
    return quotient

def det(block):
    return sub(mul(block[0][0], block[1][1]), mul(block[0][1], block[1][0]))

raw = [list(map(int, line.split())) for line in Path(__file__).with_name('exponents.txt').read_text().splitlines()]
assert len(raw) == 6 and all(len(row) == 6 for row in raw)
assert raw[0] == [0]*6
assert all(e in (0, 1, 2) for row in raw for e in row)
rows = [row[:] for row in raw[1:]]
for row in rows:
    row[4], row[5] = row[5], row[4]
partners = []
for row in rows:
    matches = [j for j in range(5) if row[j] == row[5]]
    assert len(matches) == 1
    partners.append(matches[0])
assert sorted(partners) == list(range(5))
records = []
for conjugated in (False, True):
    # Base matrix is the conjugate of the printed five-by-six matrix.
    # The second branch conjugates that base matrix once again.
    sign = 1 if conjugated else 2
    matrix = [[POWERS[(sign*e) % 3] for e in row] for row in rows]
    for i, j in combinations(range(5), 2):
        columns = [partners[i], partners[j]]
        block = [[sub(matrix[r][c], matrix[r][5]) for c in columns] for r in (i, j)]
        normalized = [[divide_pi(value) for value in row] for row in block]
        determinant = det(normalized)
        assert norm(determinant) == 1
        assert norm(det(block)) == 9
        assert det(block) == mul(mul((1, -1), (1, -1)), determinant)
        records.append({'conjugated_base': conjugated, 'rows': [i, j], 'partner_columns': columns,
                        'normalized_block': normalized, 'determinant': determinant,
                        'normalized_norm': norm(determinant),
                        'undivided_norm': norm(det(block))})
# Controls must fail the exact same unit criterion.
control = [[ZERO, ZERO], [ONE, ONE]]
assert norm(det(control)) == 0
repeated_columns = [[ONE, ONE], [(0, 1), (0, 1)]]
assert norm(det(repeated_columns)) == 0
print(json.dumps({'schema': 'cusp-pair-witness-v1', 'indexing': 'zero-based after deleting row zero and swapping columns four/five',
                  'five_by_six_exponents': rows, 'partners': partners, 'row_pairs': 10, 'witnesses': records,
                  'controls': {'zero_first_row_norm': norm(det(control)), 'repeated_columns_norm': norm(det(repeated_columns))},
                  'scope': 'Integer Eisenstein coordinate witnesses, not geometric specialization or product-degree proof'},
                 sort_keys=True, indent=2))
