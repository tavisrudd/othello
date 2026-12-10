#!/usr/bin/env python3
"""C1427: the arithmetic group of the A5-equivariant Shimura curve through the A5 pencil.

Model (notes/C1422/gate4/lattice.py, six-axis companion of cubic-stabilization-m1): H_1(J, Z) = L,
with T (x) Lambda' = L0 <= L <= (1/6) L0, T = H_1(E, Z) = Z^2 (norm axis), Lambda' = Z^Omega / Z1 with
form 6I - J, and L / L0 = K = K2 + K3: K2 a golden 2-primary sheet, K3 = C (x) H3, C a line in T/3T.
The commutant of A5 in Sp(L (x) Q) is SL(U), U = T (x) Q, acting on the T factor; the A5-equivariant
Siegel locus of type L is Gamma_L \\ H with Gamma_L = {g in SL(U) : (g (x) 1) L = L}.

Certifies:
  1. T' := L meet (U (x) e_0) (the lattice cut out by the stabilizer of one axis) equals T (x) e_0,
     so Gamma_L is contained in SL(T) = SL2(Z);
  2. Gamma_L meet SL2(Z) is the preimage of its image in SL2(Z/6), computed by brute force on
     (1/6) L0 / L0: that image has order 18, and equals {g : g mod 3 fixes the line C} x
     {g : g mod 2 in A3 = C3};
  3. hence Gamma_L = Gamma_0(3) meet Gamma^2 (Gamma^2 = preimage of A3 under SL2(Z) -> SL2(F_2) = S3),
     index 8 in SL2(Z), -1 in Gamma_L; cusp widths 2 (at infinity) and 6 (at 0), by direct test of
     the unipotent powers; elliptic elements of order 3 and 2 counted on coset representatives.
Replay (cwd notes/C1427):
  taskset -c 0-2,4-14,16-23 uv run --no-project --with sympy==1.14.0 python -I shimura.py > shimura.json
"""
import itertools
import json
import os
import sys
from fractions import Fraction

from sympy import Matrix

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "C1422", "gate4"))
import lattice as Lmod  # noqa: E402


def golden_lattice(line=(1, 0)):
    E = Lmod.endo_h2()
    zero = [[0] * 4 for _ in range(4)]
    eye = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    phi = next(X for X in E if X not in (zero, eye))
    gens = Lmod.k2_generators(eye, phi) + Lmod.k3_generators(line)
    return Lmod.lattice_basis(gens), gens


def main():
    basis, gens = golden_lattice()
    B = Matrix(basis).T  # columns
    # 1. T' = L meet (U (x) e_0): coordinates (a, i) -> 5a + i; keep i = 0
    # T' = {u in Q^2 : u (x) e_0 in L}; L <= (1/6) L0, so test u = (p/6, q/6) modulo T
    Binv = B.inv()
    Tprime = []
    for p_, q_ in itertools.product(range(6), repeat=2):
        u = [Fraction(p_, 6), Fraction(q_, 6)]
        vec = [0] * 10
        vec[0], vec[5] = u[0], u[1]
        c = Binv * Matrix(vec)
        if all(x.q == 1 for x in c):
            Tprime.append((p_, q_))
    t_equals_T = Tprime == [(0, 0)]

    # 2. stabilizer in SL2(Z/6) of K = L/L0 inside (1/6)L0/L0 = (Z/6)^10
    def to6(v):
        return tuple(int(x * 6) % 6 for x in v)
    # K as a set: span of generators mod L0
    Kgens = [to6(g) for g in gens]
    Kset = {tuple([0] * 10)}
    frontier = [tuple([0] * 10)]
    while frontier:
        nxt = []
        for k in frontier:
            for g in Kgens:
                s = tuple((a + b) % 6 for a, b in zip(k, g))
                if s not in Kset:
                    Kset.add(s)
                    nxt.append(s)
        frontier = nxt
    assert len(Kset) == 6**4, len(Kset)

    def act(gm, v):
        # g acts on T-index a: (g (x) 1) v, v index 5a + i
        out = [0] * 10
        for i in range(5):
            for a in range(2):
                out[5 * a + i] = (gm[a][0] * v[i] + gm[a][1] * v[5 + i]) % 6
        return tuple(out)

    sl6 = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(6), repeat=4) if (a * d - b * c) % 6 == 1]
    assert len(sl6) == 144
    stab = [g for g in sl6 if all(act(g, k) in Kset for k in Kset)]
    # predicted: g mod 3 fixes C = <(1,0)> (lower-left entry c = 0 mod 3), g mod 2 in A3 (order 1 or 3)
    def in_A3(g):
        a, b, c, d = g[0][0] % 2, g[0][1] % 2, g[1][0] % 2, g[1][1] % 2
        m = ((a, b), (c, d))
        I2 = ((1, 0), (0, 1))
        def mul(x, y):
            return tuple(tuple(sum(x[i][k] * y[k][j] for k in range(2)) % 2 for j in range(2)) for i in range(2))
        return m == I2 or mul(mul(m, m), m) == I2 and m != I2 and mul(m, m) != I2
    pred = [g for g in sl6 if g[1][0] % 3 == 0 and in_A3(g)]
    match = sorted(stab) == sorted(pred)

    # 3. cusp widths: smallest k with [[1,k],[0,1]] and [[1,0],[k,1]] in the stabilizer (mod 6)
    def member(g):
        return ((g[0][0] % 6, g[0][1] % 6), (g[1][0] % 6, g[1][1] % 6)) in set(stab)
    w_inf = next(k for k in range(1, 13) if member(((1, k), (0, 1))))
    w_0 = next(k for k in range(1, 13) if member(((1, 0), (k, 1))))
    minus_one = member(((5, 0), (0, 5)))
    # elliptic points: count fixed points of S (order 4) and ST (order 6) on SL2(Z)/Gamma cosets mod 6
    stabset = set(stab)

    def mul6(x, y):
        return tuple(tuple(sum(x[i][k] * y[k][j] for k in range(2)) % 6 for j in range(2)) for i in range(2))

    def inv6(x):
        (a, b), (c, d) = x
        return ((d % 6, (-b) % 6), ((-c) % 6, a % 6))
    # coset space SL2(Z/6) / image(Gamma)
    cosets = []
    seen = set()
    for g in sl6:
        if g in seen:
            continue
        cos = frozenset(mul6(g, h) for h in stab)
        seen |= cos
        cosets.append(cos)
    S = ((0, 5), (1, 0))
    U = ((0, 5), (1, 1))  # order 6 in SL2(Z), order 3 in PSL2(Z)
    def fixed(x):
        n = 0
        for cos in cosets:
            g = next(iter(cos))
            if mul6(x, g) in cos:
                n += 1
        return n
    out = {
        "T' = T (no extra lattice on an axis)": t_equals_T,
        "|K| = 6^4": True,
        "stabilizer order in SL2(Z/6)": len(stab),
        "stabilizer == {c = 0 mod 3} x {mod 2 in A3}": match,
        "index in SL2(Z)": 144 // len(stab),
        "-1 in Gamma_L": minus_one,
        "cusp width at infinity": w_inf,
        "cusp width at 0": w_0,
        "cosets": len(cosets),
        "fixed cosets of S (elliptic points of order 2)": fixed(S),
        "fixed cosets of ST-type element of order 3 in PSL2 (elliptic points of order 3)": fixed(U),
    }
    # genus by Riemann-Hurwitz for PSL2: g = 1 + mu/12 - e2/4 - e3/3 - c/2
    mu = len(cosets)
    e2, e3 = out["fixed cosets of S (elliptic points of order 2)"], out["fixed cosets of ST-type element of order 3 in PSL2 (elliptic points of order 3)"]
    ncusps = 2 if w_inf + w_0 == mu else None
    out["number of cusps (widths sum to index)"] = ncusps
    out["genus"] = str(Fraction(1) + Fraction(mu, 12) - Fraction(e2, 4) - Fraction(e3, 3) - Fraction(ncusps or 0, 2))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
