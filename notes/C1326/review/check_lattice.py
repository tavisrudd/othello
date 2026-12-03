#!/usr/bin/env python3
"""Independent referee check for notes/C1313/report--hilbert-siegel-parity.org.

For B^d (B a ppav fourfold, symplectic basis e_1..e_4, f_1..f_4) with the product
principal polarization and a symmetric integral d x d matrix A acting by A (x) 1:
  * R = Q[A] cap M_d(Z) (saturation of span{A^k}),
  * divisor D_T = sum_{p,k,l} T[k,l] e_p^k ^ f_p^l for T in a Z-basis of R,
  * the classes D_i^2/2 and D_i D_j in Lambda^4 H^1(B^d, Z),
and checks (1) these d(d+1)/2 classes span a saturated sublattice (all elementary
divisors 1), (2) the parity matrix N[k][i] = T_i[k][k] mod 2 is invertible over F_2.
Together with rank Hdg^4 = d(d+1)/2 (Sp_8^d invariants) and EdGFS Thm 1.1 (c=2, g=4)
these give the exact cokernel (Z/2)^d. Pure-Python exact integer arithmetic.
Usage: python3 check_lattice.py
"""
from itertools import combinations, product
from fractions import Fraction

import os

G = 4  # dimension of B
DUMP_GP = os.environ.get("DUMP_GP")  # optional path prefix: write PARI cross-check scripts


def snf_diag(rows):
    """Elementary divisors of the integer row lattice (rows: list of int lists)."""
    m = [list(r) for r in rows]
    nr, nc = len(m), len(m[0])
    divs = []
    r0 = 0
    for c0 in range(nc):
        if r0 >= nr:
            break
        while True:
            piv = [(abs(m[i][j]), i, j) for i in range(r0, nr) for j in range(c0, nc) if m[i][j]]
            if not piv:
                return divs
            _, pi, pj = min(piv)
            m[r0], m[pi] = m[pi], m[r0]
            for row in m:
                row[c0], row[pj] = row[pj], row[c0]
            p = m[r0][c0]
            done = True
            for i in range(r0 + 1, nr):
                q = m[i][c0] // p
                if q:
                    m[i] = [a - q * b for a, b in zip(m[i], m[r0])]
                if m[i][c0]:
                    done = False
            for j in range(c0 + 1, nc):
                q = m[r0][j] // p
                if q:
                    for row in m:
                        row[j] -= q * row[c0]
                if m[r0][j]:
                    done = False
            if done:
                # enforce divisibility of the remaining block
                bad = [(i, j) for i in range(r0 + 1, nr) for j in range(c0 + 1, nc) if m[i][j] % p]
                if bad:
                    i, _ = bad[0]
                    m[r0] = [a + b for a, b in zip(m[r0], m[i])]
                    continue
                divs.append(abs(p))
                r0 += 1
                break
    return divs


def matmul(a, b):
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def saturate_powers(A):
    """Z-basis of Q[A] cap M_d(Z) via Hermite reduction over Q then integer saturation."""
    d = len(A)
    pw = [[[int(i == j) for j in range(d)] for i in range(d)]]
    for _ in range(d - 1):
        pw.append(matmul(pw[-1], A))
    vecs = [[x for row in P for x in row] for P in pw]
    # saturation: solve for lattice (Q-span) cap Z^{d^2}; brute force over small denominators
    # using the SNF-based test: the span is saturated iff all divisors are 1.
    divs = snf_diag(vecs)
    return pw, divs


def two_form(T, d):
    """Coefficients {(a,b): c} of D_T on basis indices; e_p^k -> (0,p,k), f_p^k -> (1,p,k)."""
    f = {}
    for p in range(G):
        for k in range(d):
            for l in range(d):
                if T[k][l]:
                    f[((0, p, k), (1, p, l))] = f.get(((0, p, k), (1, p, l)), 0) + T[k][l]
    return f


def wedge(f, g, order):
    """Wedge of two 2-forms -> dict on sorted 4-subsets with sign."""
    out = {}
    for (a, b), x in f.items():
        for (c, e), y in g.items():
            idx = [a, b, c, e]
            if len(set(idx)) < 4:
                continue
            pos = [order[t] for t in idx]
            sign = 1
            for i in range(4):
                for j in range(i + 1, 4):
                    if pos[i] > pos[j]:
                        sign = -sign
            key = tuple(sorted(pos))
            out[key] = out.get(key, 0) + sign * x * y
    return {k: v for k, v in out.items() if v}


def check(A, label):
    d = len(A)
    pw, divs = saturate_powers(A)
    assert divs == [1] * d, f"{label}: Z[A] not saturated in M_d(Z), divisors {divs}; adapt basis"
    basis = pw  # Z[A] already saturated, so it is a Z-basis of R
    order = {}
    for t in product((0, 1), range(G), range(d)):
        order[t] = len(order)
    forms = [two_form(T, d) for T in basis]
    classes, names = [], []
    for i in range(d):
        sq = wedge(forms[i], forms[i], order)
        assert all(v % 2 == 0 for v in sq.values())
        classes.append({k: v // 2 for k, v in sq.items()})
        names.append(f"D{i}^2/2")
    for i, j in combinations(range(d), 2):
        classes.append(wedge(forms[i], forms[j], order))
        names.append(f"D{i}D{j}")
    keys = sorted(set().union(*classes))
    rows = [[c.get(k, 0) for k in keys] for c in classes]
    sdivs = snf_diag(rows)
    if DUMP_GP:
        with open(f"{DUMP_GP}-d{d}.gp", "w") as fh:
            fh.write("M=Mat([" + ";".join(",".join(map(str, r)) for r in rows) + "]);\n")
            fh.write(f'print("PARI d={d} matsnf(M~) nonzero: ", select(x->x, matsnf(M~)));\n')
            fh.write(f'print("PARI d={d} matsnf with D0^2 undivided, nonzero: ", select(x->x, matsnf(matconcat([2*M[1,]; M[2..#M[,1],]])~)));\n')
    N = [[basis[i][k][k] % 2 for i in range(d)] for k in range(d)]
    # rank of N over F2
    M = [r[:] for r in N]
    rk = 0
    for c in range(d):
        piv = next((r for r in range(rk, d) if M[r][c]), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for r in range(d):
            if r != rk and M[r][c]:
                M[r] = [(a + b) % 2 for a, b in zip(M[r], M[rk])]
        rk += 1
    print(f"{label}: d={d} classes={len(classes)} elem.div={sdivs} parityN_rank_F2={rk}")
    return sdivs == [1] * len(classes) and rk == d


def charpoly_mod2_irreducible(A):
    d = len(A)
    # Faddeev-LeVerrier over Q then reduce
    n = d
    c = [Fraction(1)]
    Mk = [[Fraction(0)] * n for _ in range(n)]
    I = [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    Af = [[Fraction(x) for x in r] for r in A]
    coeffs = [Fraction(1)]
    for k in range(1, n + 1):
        Mk = [[sum(Af[i][t] * Mk[t][j] for t in range(n)) + coeffs[-1] * I[i][j] for j in range(n)] for i in range(n)]
        AM = [[sum(Af[i][t] * Mk[t][j] for t in range(n)) for j in range(n)] for i in range(n)]
        coeffs.append(-sum(AM[i][i] for i in range(n)) / k)
    poly = [int(x) % 2 for x in coeffs]  # x^d + c1 x^{d-1} + ...
    # brute-force irreducibility over F2 for small d: no root/no factor of degree <= d/2
    def pmod(a, b):
        a = a[:]
        while len(a) >= len(b):
            if a[0]:
                for i in range(len(b)):
                    a[i] ^= b[i]
            a.pop(0)
        return a
    for deg in range(1, d // 2 + 1):
        for tail in product((0, 1), repeat=deg):
            if not any(pmod(poly, [1, *tail])):
                return False
    return True


def find_A(d):
    for bits in product((0, 1), repeat=d * (d + 1) // 2):
        A = [[0] * d for _ in range(d)]
        it = iter(bits)
        for i in range(d):
            for j in range(i, d):
                A[i][j] = A[j][i] = next(it)
        if charpoly_mod2_irreducible(A):
            return A
    return None


if __name__ == "__main__":
    ok = check([[0, 1], [1, 1]], "report M (d=2)")
    for d in (3, 4):
        A = find_A(d)
        print(f"d={d} symmetric A with char poly irreducible mod 2: {A}")
        ok &= check(A, f"search (d={d})")
    print("ALL OK" if ok else "FAIL")
