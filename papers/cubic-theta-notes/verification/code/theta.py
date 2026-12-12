"""Exact signed half-lattice theta series and weight-9 eta-identity certificate."""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
import json
from math import comb, isqrt
from pathlib import Path
from typing import Any

N = 80
EDGES = list(combinations(range(6), 2))
TRIPLES = list(combinations(range(6), 3))
X = ((1, 1, 1, -1, -1, -1), (1, 1, -2, 0, 0, 0))
Y = ((1, 0, 1, 0, 1, -3), (1, -1, 2, -2, 3, -3))


def C(i: int, j: int) -> int:
    if i == j:
        return 0
    return 1 if 5 in (i, j) or (i - j) % 5 in (1, 4) else -1


PHASE = [(i, j) for i, j in EDGES if j < 5 and C(i, j) == 1]


def cubic(x: tuple[int, ...]) -> tuple[int, int]:
    return (
        sum(C(i, j) * C(j, k) * C(k, i) * x[i] * x[j] * x[k] for i, j, k in TRIPLES),
        sum(t**3 for t in x),
    )


def parity(w: tuple[int, ...]) -> int:
    return sum((((a - 1) // 2) & 1) << i for i, a in enumerate(w))


def sign(mask: int) -> int:
    return -1 if sum((mask >> i & 1) * (mask >> j & 1) for i, j in PHASE) % 2 else 1


SIGN = [sign(i) for i in range(64)]


def points(k: int, total: int, budget: int, prefix: tuple[int, ...] = ()):
    if k == 1:
        if total % 2 and total**2 <= budget:
            yield prefix + (total,)
        return
    if budget < k:
        return
    bound = isqrt(budget - (k - 1))
    for i in range(-bound, bound + 1):
        if i % 2 and (total - i) ** 2 <= (k - 1) * (budget - i * i):
            yield from points(k - 1, total - i, budget - i * i, prefix + (i,))


def extract(moments: list[list[int]], tests: tuple[tuple[int, ...], ...]) -> tuple[list[int], list[int]]:
    (a, b), (c, d) = map(cubic, tests)
    den = 48 * (a * d - b * c)
    assert den
    A: list[int] = []
    B: list[int] = []
    for f, g in moments:
        u = Fraction(d * f - b * g, den)
        v = Fraction(a * g - c * f, den)
        assert u.denominator == 1 and v.denominator == 1
        A.append(int(u))
        B.append(int(v))
    return A, B


def direct() -> tuple[list[int], tuple[list[int], list[int]]]:
    counts = [0] * (N + 1)
    mom = [[0, 0] for _ in counts]
    grads = [[0] * 6 for _ in counts]
    for w in points(6, 0, 8 * N + 6):
        norm = sum(t * t for t in w)
        assert norm % 8 == 6
        k = (norm - 6) // 8
        sgn = SIGN[parity(w)]
        counts[k] += 1
        for j, x in enumerate(X):
            mom[k][j] += sgn * sum(u * v for u, v in zip(w, x)) ** 3
        for j, u in enumerate(w):
            grads[k][j] += sgn * u
    assert all(not any(g) for g in grads)
    return counts, extract(mom, X)


def triple_table(tests: list[tuple[int, ...]]) -> dict[int, dict[tuple[int, int], list[int]]]:
    bound = isqrt(8 * N + 4)
    out: dict[int, dict[tuple[int, int], list[int]]] = defaultdict(dict)
    start = -bound if bound % 2 else -bound + 1
    for v in product(range(start, bound + 1, 2), repeat=3):
        norm = sum(z * z for z in v)
        if norm > 8 * N + 3:
            continue
        key = (norm, parity(v))
        m = out[sum(v)].setdefault(key, [0] * 7)
        m[0] += 1
        for j, x in enumerate(tests):
            r = sum(a * b for a, b in zip(v, x))
            for k in range(1, 4):
                m[1 + 3 * j + k - 1] += r**k
    return out


def meet_middle() -> tuple[list[int], tuple[list[int], list[int]]]:
    a = triple_table([x[:3] for x in Y])
    b = triple_table([x[3:] for x in Y])
    counts = [0] * (N + 1)
    mom = [[0, 0] for _ in counts]
    for t, aa in a.items():
        for (u, p), m in aa.items():
            for (v, r), n in b.get(-t, {}).items():
                if u + v > 8 * N + 6:
                    continue
                k = (u + v - 6) // 8
                assert (u + v) % 8 == 6
                counts[k] += m[0] * n[0]
                sgn = SIGN[p | (r << 3)]
                for j in range(2):
                    M = [m[0]] + m[1 + 3 * j : 4 + 3 * j]
                    T = [n[0]] + n[1 + 3 * j : 4 + 3 * j]
                    mom[k][j] += sgn * sum(comb(3, i) * M[i] * T[3 - i] for i in range(4))
    return counts, extract(mom, Y)


def multiply(a: list[int], b: list[int], n: int = N) -> list[int]:
    return [
        sum(a[j] * b[i - j] for j in range(max(0, i - len(b) + 1), min(i, len(a) - 1) + 1))
        for i in range(n + 1)
    ]


def euler_product(step: int) -> list[int]:
    a = [1] + [0] * N
    for k in range(step, N + 1, step):
        b = [0] * (N + 1)
        for j in range(7):
            if j * k <= N:
                b[j * k] = (-1) ** j * comb(6, j)
        a = multiply(a, b)
    return a


def quotient(a: list[int], b: list[int]) -> list[int]:
    assert b[0] == 1
    c: list[int] = []
    for i, v in enumerate(a):
        c.append(v - sum(c[j] * b[i - j] for j in range(i)))
    return c


def compute() -> dict[str, Any]:
    counts, (A, B) = direct()
    assert (counts, (A, B)) == meet_middle()
    P2, P6 = euler_product(2), euler_product(6)
    target = multiply(B, P2)
    rhs = [0] + [-9 * u for u in multiply(A, P6)[:-1]]
    assert target == rhs
    ratio = quotient(B, A)
    assert ratio == [0] + [-9 * u for u in quotient(P6, P2)[:-1]]
    assert A[0] == 1 and B[1] == -9
    assert not any(A[1::2]) and not any(B[::2])
    first_possible = 5 + 4 * (N + 1)
    assert first_possible > 288
    return {
        "A": A,
        "B": B,
        "B_over_A": ratio,
        "N": N,
        "bound": 288,
        "euler2": P2,
        "euler6": P6,
        "first_possible_exponent": first_possible,
        "point_count": sum(counts),
        "shell_counts": counts,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="Output JSON path")
    args = parser.parse_args()
    data = compute()
    text = json.dumps(data, sort_keys=True, indent=2) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
