"""Frobenius on T_R = Sym^5 T_l(R)(-2): the local group modulo 7, and the primes l
for which the local group at the three exhibited residues is nonzero.

Run with no argument to print the result (canonical JSON) to stdout, or with
--check to compare a fresh computation with coefficient.json byte for byte.
Standard-library Python, exact integer arithmetic only.

Conventions (those of the manuscript).  Arithmetic Frobenius F at a prime p
of good reduction acts on T_l(R) with characteristic polynomial X^2 - aX + p,
a the trace, and on the Tate twist (-2) by p^{-2}.  With alpha, beta the
roots, its eigenvalues on T_R are alpha^{3-i} beta^{i-2}, 0 <= i <= 5, and
H^1(F_p, A) = A/(F - 1)A for every finite or profinite F-module A.

Part 1 (the coefficient prime 7).  For every pair (a mod 7, p mod 7), p a
unit, it forms the companion matrix C of X^2 - aX + p over F_7, the matrix
of F on Sym^5 F_7^2 (basis e1^{5-i} e2^i) multiplied by p^{-2}, and the
F_7-dimension of the cokernel of F - 1.  It records whether X^2 - aX + p is
irreducible, has a double root, or two distinct roots in F_7, and checks:
  (1a) irreducible  =>  the cokernel is zero;
  (1b) double root  =>  the cokernel is nonzero exactly when (a, p) = (2, 1),
       for C and also for the scalar matrix with the same characteristic
       polynomial (Frobenius need not be semisimple).
Any matrix with characteristic polynomial X^2 - aX + p is conjugate over F_7
to C or, for a double root, to the scalar matrix; so (1a) and (1b) hold for
the Frobenius of every elliptic curve over F_p, p != 7, whose trace and
p reduce to (a, p).

Part 2 (the exhibited residues).  For (p, t) = (23, 9), (47, 40) and (53, 2) it
counts the points of the root model R_t over F_p (Euler's criterion) to get
the trace a, and computes the integer
  N = prod_{i=0}^{5} (alpha^{5-i} beta^i - p^2) = p^12 det(F - 1 | T_R)
twice: in Z[X]/(X^2 - aX + p) with alpha = X, beta = a - X, and as
det(p^2 I - Sym^5 C) over Z by fraction-free elimination.  It factors N by
trial division and lists the primes l not dividing 30, other than p, that
divide N.  For such l != p the order of H^1(F_p, T_R) is l^{v_l(N)}: F - 1
is injective on T_R, and the order of its cokernel is the l-part of
det(F - 1) = N / p^12.
"""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ELL = 7
RESIDUES = [(23, 9), (47, 40), (53, 2)]


# ---------- matrices ----------
def sym5(m, mod=None):
    """Matrix of Sym^5 m on the basis e1^{5-i} e2^i (columns = images)."""
    (m11, m12), (m21, m22) = m
    # image of e1 is m11 e1 + m21 e2, of e2 is m12 e1 + m22 e2
    cols = []
    for i in range(6):
        poly = [1]  # coefficients in powers of e2 (e1 degree implicit)
        for _ in range(5 - i):
            poly = polymul(poly, [m11, m21])
        for _ in range(i):
            poly = polymul(poly, [m12, m22])
        col = (poly + [0] * 6)[:6]
        cols.append([c % mod for c in col] if mod else col)
    return [[cols[j][i] for j in range(6)] for i in range(6)]


def polymul(u, v):
    out = [0] * (len(u) + len(v) - 1)
    for i, x in enumerate(u):
        for j, y in enumerate(v):
            out[i + j] += x * y
    return out


def rank_mod(rows, mod):
    rows = [list(r) for r in rows]
    rank = 0
    for col in range(len(rows[0])):
        piv = next((r for r in range(rank, len(rows)) if rows[r][col] % mod), None)
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = pow(rows[rank][col], mod - 2, mod)
        rows[rank] = [x * inv % mod for x in rows[rank]]
        for r in range(len(rows)):
            if r != rank and rows[r][col] % mod:
                f = rows[r][col]
                rows[r] = [(x - f * y) % mod for x, y in zip(rows[r], rows[rank])]
        rank += 1
    return rank


def det_int(m):
    """Determinant over Z by Bareiss fraction-free elimination."""
    m = [list(r) for r in m]
    n, sign, prev = len(m), 1, 1
    for k in range(n - 1):
        if m[k][k] == 0:
            swap = next((r for r in range(k + 1, n) if m[r][k]), None)
            if swap is None:
                return 0
            m[k], m[swap] = m[swap], m[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = m[i][j] * m[k][k] - m[i][k] * m[k][j]
                assert num % prev == 0
                m[i][j] = num // prev
        prev = m[k][k]
    return sign * m[n - 1][n - 1]


# ---------- Part 1 ----------
def cokernel_dim(m, p):
    inv2 = pow(p * p % ELL, ELL - 2, ELL)
    s = sym5(m, ELL)
    f_minus_1 = [[(inv2 * s[i][j] - (i == j)) % ELL for j in range(6)] for i in range(6)]
    return 6 - rank_mod(f_minus_1, ELL)


def part1():
    rows = []
    for a in range(ELL):
        for p in range(1, ELL):
            roots = [x for x in range(ELL) if (x * x - a * x + p) % ELL == 0]
            disc = (a * a - 4 * p) % ELL
            kind = "irreducible" if not roots else ("double" if disc == 0 else "split")
            dims = [cokernel_dim([[0, -p % ELL], [1, a]], p)]
            if kind == "double":
                r = roots[0]
                dims.append(cokernel_dim([[r, 0], [0, r]], p))
            rows.append({"a": a, "p": p, "kind": kind, "cokernel dims": dims})
    ok_irr = all(r["cokernel dims"] == [0] for r in rows if r["kind"] == "irreducible")
    ok_double = all((min(r["cokernel dims"]) > 0) == ((r["a"], r["p"]) == (2, 1))
                    and (max(r["cokernel dims"]) > 0) == ((r["a"], r["p"]) == (2, 1))
                    for r in rows if r["kind"] == "double")
    if not (ok_irr and ok_double):
        raise SystemExit("coefficient.py: Part 1 fails")
    nonzero_split = sorted([r["a"], r["p"]] for r in rows
                           if r["kind"] == "split" and r["cokernel dims"][0] > 0)
    return {"rows": rows, "irreducible implies zero": ok_irr,
            "double root: nonzero exactly at (a,p)=(2,1)": ok_double,
            "split pairs with nonzero cokernel": nonzero_split}


# ---------- Part 2 ----------
def trace_root_model(p, t):
    d = t - 5
    a4 = -27 * d * d * (t + 3) * (t + 27) % p
    a6 = 54 * d ** 3 * (t + 27) * (t * t + 18 * t - 27) % p
    assert (4 * a4 ** 3 + 27 * a6 ** 2) % p
    count = 1
    for x in range(p):
        r = (x ** 3 + a4 * x + a6) % p
        count += 1 if r == 0 else (2 if pow(r, (p - 1) // 2, p) == 1 else 0)
    return p + 1 - count


def product_ring(a, p):
    def mul(u, v):
        c2 = u[1] * v[1]
        return (u[0] * v[0] - p * c2, u[0] * v[1] + u[1] * v[0] + a * c2)

    def power(u, n):
        r = (1, 0)
        for _ in range(n):
            r = mul(r, u)
        return r
    alpha, beta, prod = (0, 1), (a, -1), (1, 0)
    for i in range(6):
        term = mul(power(alpha, 5 - i), power(beta, i))
        prod = mul(prod, (term[0] - p * p, term[1]))
    if prod[1] != 0:
        raise SystemExit("coefficient.py: product not rational")
    return prod[0]


def product_det(a, p):
    s = sym5([[0, -p], [1, a]])
    return det_int([[(p * p if i == j else 0) - s[i][j] for j in range(6)] for i in range(6)])


def factor(n):
    n, out, q = abs(n), {}, 2
    while q * q <= n:
        while n % q == 0:
            out[q] = out.get(q, 0) + 1
            n //= q
        q += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def part2():
    out = {}
    for p, t in RESIDUES:
        a = trace_root_model(p, t)
        n1, n2 = product_ring(a, p), product_det(a, p)
        if n1 != n2:
            raise SystemExit("coefficient.py: the two routes differ")
        fac = factor(n1)
        out[f"{p},{t}"] = {
            "trace": a, "N": n1, "factorization": [[q, e] for q, e in sorted(fac.items())],
            "primes l not dividing 30, l != p, dividing N": [q for q in sorted(fac)
                                                             if q not in (2, 3, 5, p)],
            "v_7(N)": fac.get(7, 0)}
    return out


def certificate():
    return {"part 1 (l = 7)": part1(), "part 2": part2()}


def main():
    text = json.dumps(certificate(), indent=1, sort_keys=True) + "\n"
    if sys.argv[1:] == ["--check"]:
        if text != (HERE / "coefficient.json").read_text():
            raise SystemExit("coefficient.json differs")
        print("Local group modulo 7 and coefficient primes at 23, 47 and 53 verified")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
