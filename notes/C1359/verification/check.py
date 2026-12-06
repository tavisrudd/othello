"""Portable integer cross-check of the C1358 model and projective certificate."""
from pathlib import Path
import csv
import json

q = 29


def invariants(a, b):
    n = 5 * a**2 - 729 * b**2
    d = a**2 - 5 * b**2
    p = a**2 - 27 * b**2
    r = 31 * a**2 - 243 * b**2
    s = n**2 - 486 * n * d - 19683 * d**2
    A = -27 * 704**2 * 256 * p * r
    B = -54 * 704**3 * 32 * p * s
    return n, d, p, -16 * (4 * A**3 + 27 * B**2), -48 * A


with Path("local.csv").open() as data:
    reader = csv.reader(data)
    assert next(reader) == ["a", "b", "N", "D", "P", "product", "discriminant", "c4"]
    rows = [tuple(map(int, row)) for row in reader]

points = [(a, 1) for a in range(q)] + [(1, 0)]
assert len(rows) == len(points)
# Recover the common scaling constant at infinity and check the factored
# discriminant in Z on every representative before reduction.
n, d, p, delta, _ = invariants(1, 0)
scale, remainder = divmod(delta, n**3 * p**2 * d)
assert remainder == 0 and scale % q
bad_n, bad_d = [], []
for (a, b), row in zip(points, rows, strict=True):
    n, d, p, delta, c4 = invariants(a, b)
    assert delta == scale * n**3 * p**2 * d
    assert row == (a, b, *(v % q for v in (n, d, p, n * d * p, delta, c4)))
    assert p % q
    if not delta % q:
        assert c4 % q and bool(n % q) != bool(d % q)
        (bad_n if n % q == 0 else bad_d).append(a)
assert bad_n == [13, 16] and bad_d == [11, 18]
assert {(7 + 11155 * i) % q for i in range(q)} == set(range(q))
assert 3 * pow(2, -1, q) % q in bad_n
plan = json.loads(Path("evolve.json").read_text())["evolve"]
assert (plan["training_rows"], plan["holdout_rows"], plan["holdout_perfect"]) == (15, 15, 1)
print("P1(F29): 26 good, 4 multiplicative. N roots 13,16. D roots 11,18.")
print("7 gives good reduction; 3/2 gives the N wall; 7+11155n visits all affine classes.")
