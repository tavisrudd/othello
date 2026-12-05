"""Exact controls for the cubic descent, the quadratic obstruction and the dyadic bookkeeping (C1348)."""
import itertools
import subprocess
import sys
from fractions import Fraction
from math import comb


def native_rank(matrix):
    """Rank over F_2 by the native Ergodis prime-field kernel (C1339 driver)."""
    entries = " ".join(str(x % 2) for row in matrix for x in row)
    job = f"2 {len(matrix)} {len(matrix[0])} {entries}\n"
    return int(subprocess.run([sys.argv[1]], input=job, text=True,
                              check=True, capture_output=True).stdout)


def sym5(a, b, c, d):
    """Matrix of x -> a x + c y, y -> b x + d y on monomials x^(5-i) y^i (column i)."""
    m = [[0]*6 for _ in range(6)]
    for i in range(6):
        # (a x + c y)^(5-i) (b x + d y)^i
        for r in range(5 - i + 1):
            for s in range(i + 1):
                ypow = r + s
                m[ypow][i] += (comb(5 - i, r) * a**(5 - i - r) * c**r
                               * comb(i, s) * b**(i - s) * d**s)
    return [[v % 2 for v in row] for row in m]


def fixed_dimension(gens):
    stacked = []
    for g in gens:
        stacked += [[(g[i][j] - int(i == j)) % 2 for j in range(6)] for i in range(6)]
    rank = native_rank(stacked)
    brute = sum(all(sum(row[j]*v[j] for j in range(6)) % 2 == 0 for row in stacked)
                for v in itertools.product(range(2), repeat=6))
    assert brute == 2**(6 - rank)
    return 6 - rank


def transpose(m):
    return [list(r) for r in zip(*m)]


def invariants():
    transvection = sym5(1, 1, 0, 1)     # x fixed, y -> x + y
    order_three = sym5(0, 1, 1, 1)      # x -> y, y -> x + y
    over_k = fixed_dimension([transvection])
    over_k_dual = fixed_dimension([transpose(transvection)])
    over_f = fixed_dimension([transvection, order_three])
    assert (over_k, over_k_dual, over_f) == (3, 3, 1)
    print("mod-2 invariants: over K (image Z/2, transvection) dim 3 on quotient and dual;"
          " over Q_2 (image S_3) dim 1")


def fields():
    # Every 2-adic unit is a cube: cubing is a bijection on (Z/2^k)^x.
    for k in range(1, 21):
        units = range(1, 2**k, 2)
        assert len({pow(u, 3, 2**k) for u in units}) == 2**(k - 1)
    # Discriminant subfield Q_2(sqrt(-44)) = Q_2(sqrt(-11)): -11 = 5 mod 8 (unramified);
    # it differs from Q_2(i) because (-11)/(-1) = 11 = 3 mod 8 is not a square.
    assert (-11) % 8 == 5 and 11 % 8 == 3
    # Frobenius over K: x^2 + 2 (a = 0); slopes of Sym^5 twisted by -2 are 5/2 - 2 = 1/2, never 0.
    assert all(Fraction(5, 2) - 2 != 0 for _ in range(6))
    print("fields: Z_2^x = cubes; Q_2(sqrt(-11)) unramified and not Q_2(i); twisted slopes 1/2")


def scaling_heuristic():
    # Labelled heuristic only. If upstairs the good-model tangent lattice were the
    # integral exponential lattice, the Q_2-rational part has basis exponents
    # ceil(-(2/3)m) for Neron scales u^m, m = 5, 3, 1, v_2(u) = 2/3.
    exps = []
    for m in (5, 3, 1):
        v = Fraction(-2*m, 3)
        exps.append(-(-v.numerator // v.denominator))   # ceil
    assert exps == [-3, -2, 0]
    print("heuristic only: good-lattice-upstairs scenario gives k_B =", -sum(exps))


def bookkeeping():
    # (1): q I^2 = (810/1331) 2^k2 J s, q0 = 2^-13 11^-3, I = 180 N, j5 = 1.
    # 2-adic: -13 + 2(2 + v2 N) = 1 + k2 + j2 + b2.
    for v2n, b2, j2 in itertools.product(range(8), range(8), range(2)):
        k2 = -13 + 2*(2 + v2n) - 1 - j2 - b2
        assert 2*v2n - b2 == 10 + k2 + j2
        assert 2*(2 + v2n) - b2 == 14 + k2 + j2
    assert Fraction(810, 1331) / Fraction(1, 2**13 * 11**3) / 180**2 == Fraction(2**10, 5)
    print("2-part at q0: 2 v2(N) - b2 = 10 + k2 + j2  (equivalently 2 a2 - b2 = 14 + k2 + j2)")


if __name__ == "__main__":
    invariants()
    fields()
    scaling_heuristic()
    bookkeeping()
