from fractions import Fraction
from math import pi, prod

import numpy as np
from numpy.polynomial.chebyshev import chebvander
from scipy.optimize import linprog


def laws(d, M):
    outer = [(2 * j + 1) * M for j in range(d // 2)]
    nodes = sorted([1, -1] + [s * x for x in outer for s in (-1, 1)])
    if d % 2 == 0:
        nodes.pop()
    w = {x: Fraction(1, prod(x - y for y in nodes if x != y)) for x in nodes}
    for k in range(d + 1):
        assert sum(c * x**k for x, c in w.items()) == int(k == d)
    for b in (1, -1):
        p = {x: c for x, c in w.items() if c * w[b] > 0}
        assert all((x - b) % 4 == 0 for x in p)
        z = sum(p.values())
        assert 1 - p[b] / z <= Fraction(2, M)
        yield {x: c / z for x, c in p.items()}


def stats(law):
    x = np.array(list(law))
    w = np.array(list(law.values()), dtype=float)
    a = np.exp(1j * np.outer(np.linspace(0, pi / 2, 8193), x)) @ w
    return 1 - w @ w, 1 - np.min(abs(a))**2, 4 * float(1 - max(law.values()))


def repair(d, N):
    j = np.arange(N + 1)
    i = 2 * (N // 4)
    V = chebvander(2 * j / N - 1, d - 1).T
    B = V * (-1)**j
    rhs = V[:, i + 1] - V[:, i]
    ones = np.ones(N + 1)
    result = linprog(ones, A_eq=B, b_eq=rhs, method="highs")
    dual = linprog(-rhs, A_ub=B.T, b_ub=ones, bounds=(None, None), method="highs")
    assert result.success and dual.success
    assert abs(result.fun + dual.fun) < 1e-7
    c = result.x.copy()
    c[i:i + 2] += 1
    c /= 1 + result.fun / 2
    assert np.max(abs(B @ c)) < 1e-7
    mean = max(1 - c[b::2] @ c[b::2] for b in [0, 1])
    return result.fun, float(mean), float(mean * N * pi / (2 * d))


def main():
    for d in range(3, 65):
        for M in [7, 11, 31, 127, 1023]:
            list(laws(d, M))
    print("310 exact checks passed")
    print("d M mean sampled_peak tail_bound")
    for d in [4, 9, 32, 63]:
        for M in [31, 127, 1023]:
            print(d, M, *np.max(list(map(stats, laws(d, M))), axis=0))
    print("d N tau mean scaled_mean")
    for d in [8, 16, 32, 64]:
        for scale in [16, 64, 128]:
            print(d, scale * d, *repair(d, scale * d))


if __name__ == "__main__":
    main()
