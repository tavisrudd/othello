#!/usr/bin/env python3
"""C1414: reciprocal self-intersections of Paley conference eigenspaces, n = 10 and n = 26.

Rewrite of the packet's code/check_reciprocal.py as a reproducible generator.

Object.  C Paley conference matrix of order n = p^2 + 1 (c1414_paley_base.py),
s = p, E = ker(C - sI), M = C - sI.  X_E = {[z] in (C^*)^n / C^* : M z = 0 and
M z^{-1} = 0} (z^{-1} coordinatewise).  A_E = affine slice of symmetric G with
diag G = 1 and column space in E.

Certifies (all integer/rational arithmetic is exact; ranks are taken modulo the
prime 2^61 - 1 and are used only in the safe direction: modular rank <= rank
over Q, so a modular-rank lower bound gives an upper bound on a kernel/tangent
dimension):

n = 10 (p = 3)
  * exactly 6 binary points (+-1 eigenvectors, apex +1); signed Gram 12I - 2J;
    U (10 x 6, signed columns) has rank 5, U 1 = 0, range U = E;
  * the slice A_E has affine dimension 5, and the six rank-one Grams x x^T
    span it affinely, so G = U diag(a) U^T with sum a = 1 parametrizes A_E;
  * for r = 1, 2, 3 the ideal of (r+1)-minors of the restricted form
    N(a) = diag(a_1..a_5) + a_6 J (the form diag(a) on H = {sum h = 0} in the
    basis e_i - e_6) equals the squarefree monomial ideal of degree r+1:
    every minor is a Z-combination of squarefree degree-(r+1) monomials, and
    for every (r+1)-set S an explicit Cauchy--Binet combination of minors
    equals prod_{i in S} a_i (exact polynomial identity);
  * det N = e_5(a_1..a_6);
  * the 15 binary pencils z = a x_i + b x_j lie in X_E with inverse
    (a x_i - b x_j)/(a^2 - b^2); any four columns of U are independent.
  Not certified here: that X_E contains nothing else (proof: packet note 05
  Sec. 3, C1404 report Prop. 6.1; computational replay: c1414_n10_decomp.sing).

n = 26 (p = 5)
  * exactly 130 binary points; the rank-one Grams of the binary points have
    linear rank 66 (= dim A_E + 1);
  * at every binary point the admissible block partitions and the maximal ones
    (histograms below); globally 1950 / 1170 / 325 distinct maximal block tori
    of dimension 1 / 2 / 3 through binary points;
  * stacked tangent matrix [M; M diag(z^2)] at a block point with values
    1, 2, 3, 5: projective tangent dimension <= 1 / 3 / 3 for each torus
    (dimension-1 and -3 tori are therefore irreducible components);
  * 78 distinct hexagon (polygon) subspaces in the orbit of the seed under the
    signed permutations induced by x -> x+1, x -> x+t, x -> -1/x on
    P^1(F_25) (each checked to preserve C); tangent dimension <= 3 at
    u = (1, 2, -2, 3, -3); each contains exactly 10 binary points and
    15 maximal 2-tori; the 78 x 15 two-tori are exactly the 1170 maximal
    2-tori, each once;
  * per-vertex incidences 30 / 20 / 6 (1-tori / 3-tori / hexagon components).
  The 2353 = 1950 + 325 + 78 components are a LOWER BOUND; no completeness.

Usage (working directory notes/C1414/):
  <python> -I c1414_reciprocal.py --out c1414_reciprocal.json
  <python> -I c1414_reciprocal.py --check c1414_reciprocal.json
<python>: nix shell --impure --expr 'with import <nixpkgs> {}; python3.withPackages
(p: [p.numpy p.sympy])' --command python3
"""
from __future__ import annotations

import argparse
import hashlib
import itertools as it
import json
import sys
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import numpy as np  # noqa: E402
import sympy as sp  # noqa: E402

from c1414_paley_base import RANK_PRIME, binary_census, paley_square, rank_mod  # noqa: E402

SCHEMA = "c1414-reciprocal-v1"


# ---------------------------------------------------------------- n = 10
def order_ten():
    C, classes, _ = paley_square(3)
    n, s = len(C), 3
    X = binary_census(C, s)
    assert len(X) == 6
    G = X @ X.T
    signs = np.r_[1, -G[0, 1:] // 2]
    Xs = signs[:, None] * X
    Gs = Xs @ Xs.T
    assert np.array_equal(Gs, 12 * np.eye(6, dtype=np.int64) - 2 * np.ones((6, 6), dtype=np.int64))
    U = Xs.T  # 10 x 6
    assert not np.any(U @ np.ones(6, dtype=np.int64))
    assert rank_mod(U) == 5  # and U 1 = 0, so rank exactly 5
    M = C - s * np.eye(n, dtype=np.int64)
    assert rank_mod(M) == 5 and not np.any(M @ U)  # dim E = 5 = rank U: range U = E
    # slice dimension: S in Sym_5 -> diag(V S V^T), V = first five columns of U (a basis of E)
    V = U[:, :5]
    assert rank_mod(V) == 5
    sym_basis = [(i, j) for i in range(5) for j in range(i, 5)]
    cons = []
    for k in range(n):
        cons.append([V[k, i] * V[k, j] * (1 if i == j else 2) for i, j in sym_basis])
    cons_rank = rank_mod(cons)
    slice_dim = len(sym_basis) - cons_rank
    assert slice_dim == 5
    # rank-one Grams: Frobenius Gram 100 I + 4 (J - I) is nonsingular -> linearly independent
    R1 = [np.outer(x, x).ravel() for x in Xs]
    frob = np.array([[int(a @ b) for b in R1] for a in R1])
    assert np.array_equal(frob, 96 * np.eye(6, dtype=np.int64) + 4 * np.ones((6, 6), dtype=np.int64))
    assert all(np.all(np.diag(np.outer(x, x)) == 1) for x in Xs)
    # affine span of 6 independent points with diag 1 has dimension 5 = slice_dim: equal.

    # determinantal ideals of N(a) = diag(a1..a5) + a6 J
    a = sp.symbols("a1:7")
    N = sp.Matrix(5, 5, lambda i, j: (a[i] if i == j else 0) + a[5])
    ideal_rows = []
    for r in (1, 2, 3):
        k = r + 1
        minors = 0
        for I in it.combinations(range(5), k):
            for J in it.combinations(range(5), k):
                poly = sp.Poly(sp.expand(N.extract(list(I), list(J)).det()), *a)
                for mon, coeff in (poly.terms() if not poly.is_zero else []):
                    assert sum(mon) == k and max(mon) <= 1 and coeff == int(coeff)
                minors += 1
        # reverse inclusion: explicit Cauchy--Binet combinations
        gens = 0
        for S in it.combinations(range(6), k):
            out = [i for i in range(6) if i not in S]
            j0, k0 = out[0], out[1]

            def coords(i, j):  # e_i - e_j in the basis f_l = e_l - e_6 (l = 0..4; e_6 is index 5)
                v = [0] * 5
                if i < 5:
                    v[i] += 1
                if j < 5:
                    v[j] -= 1
                return v

            Lm = sp.Matrix([coords(i, j0) for i in S]).T  # 5 x k
            Rm = sp.Matrix([coords(i, k0) for i in S]).T
            target = sp.prod([a[i] for i in S])
            assert sp.expand((Lm.T * N * Rm).det() - target) == 0
            cb = 0
            for I in it.combinations(range(5), k):
                dl = Lm.extract(list(I), list(range(k))).det()
                if dl == 0:
                    continue
                for J in it.combinations(range(5), k):
                    dr = Rm.extract(list(J), list(range(k))).det()
                    if dr == 0:
                        continue
                    cb += dl * dr * N.extract(list(I), list(J)).det()
            assert sp.expand(cb - target) == 0
            gens += 1
        ideal_rows.append({"r": r, "minors_checked": minors, "squarefree_generators_certified": gens,
                           "equal_to_squarefree_monomial_ideal": True})
    e5 = sum(sp.prod([a[i] for i in range(6) if i != j]) for j in range(6))
    assert sp.expand(N.det() - e5) == 0
    # pencils
    A_, B_ = sp.symbols("A B")
    pencils = 0
    for i, j in it.combinations(range(6), 2):
        z = [A_ * Xs[i, k] + B_ * Xs[j, k] for k in range(n)]
        w = [(A_ * Xs[i, k] - B_ * Xs[j, k]) / (A_ ** 2 - B_ ** 2) for k in range(n)]
        assert all(sp.simplify(z[k] * w[k] - 1) == 0 for k in range(n))
        pencils += 1
    four_indep = all(rank_mod(U[:, list(Q)]) == 4 for Q in it.combinations(range(6), 4))
    assert four_indep
    return {
        "binary_points": 6,
        "signed_binary_gram": "12I-2J",
        "U_rank": 5,
        "affine_slice_dim": slice_dim,
        "rank_one_grams_linearly_independent": True,
        "rank_one_grams_affinely_span_slice": True,
        "determinantal_ideals": ideal_rows,
        "det_N_equals_e5": True,
        "binary_pencils_in_X_E": pencils,
        "any_four_columns_of_U_independent": True,
        "rank_le_r_schemes": {"1": "6 reduced points", "2": "15 reduced affine lines",
                              "3": "20 reduced affine planes"},
        "matrix_sha256": hashlib.sha256(C.astype(np.int8).tobytes()).hexdigest(),
    }


# ---------------------------------------------------------------- n = 26
def canonical(W):
    return tuple(sorted(tuple(int(v) for v in w * w[np.flatnonzero(w)[0]]) for w in W))


def stacked_tangent_bound(M, z):
    n = len(M)
    return n - rank_mod(np.concatenate([M, M * (z[None, :] ** 2)])) - 1


def binary_tori(C, X, s):
    n = len(C)
    full = (1 << n) - 1
    allx = np.concatenate([X, -X])
    tori = {1: set(), 2: set(), 3: set()}
    witness = {}
    hist0 = maxhist0 = None
    per_vertex = Counter()
    for x in X:
        S = {sum(1 << i for i, v in enumerate(y != x) if v) for y in allx} - {0}

        @lru_cache(None)
        def partitions(mask):
            if not mask:
                return ((),)
            first = mask & -mask
            return tuple((b,) + q for b in sorted(S) if b & first and b & mask == b for q in partitions(mask ^ b))

        P = partitions(full)
        hist = Counter(tuple(sorted(b.bit_count() for b in q)) for q in P)
        maximal = [q for q in P if len(q) >= 2 and all(len(partitions(b)) == 1 for b in q)]
        mh = Counter(tuple(sorted(b.bit_count() for b in q)) for q in maximal)
        if hist0 is None:
            hist0, maxhist0 = hist, mh
        assert hist == hist0 and mh == maxhist0
        for q in maximal:
            W = np.array([x * np.array([(b >> i) & 1 for i in range(n)]) for b in q])
            assert np.array_equal(W @ C, s * W)
            key = canonical(W)
            tori[len(q) - 1].add(key)
            witness.setdefault(key, tuple(sorted(b.bit_count() for b in q)))
            per_vertex[len(q) - 1] += 1
    M = C - s * np.eye(n, dtype=np.int64)
    bounds = Counter()
    for k, keys in tori.items():
        for W in keys:
            z = np.array([1, 2, 3, 5][:len(W)]) @ np.array(W)
            assert np.all(z != 0) and not np.any(M @ z)
            b = stacked_tangent_bound(M, z)
            bounds[(k, witness[W], b)] += 1
            if k in (1, 3):
                assert b == k
    return tori, hist0, maxhist0, bounds, per_vertex


def projective_generators(p, C, field):
    mul, chi, F = field["mul"], field["chi"], field["points"]
    zero, one = (0, 0), (1, 0)

    def add(x, y):
        return tuple((u + v) % p for u, v in zip(x, y))

    def inv(x):
        return next(y for y in F if mul(x, y) == one)

    Vp = [(one, zero)] + [(x, one) for x in F]
    index = {v: i for i, v in enumerate(Vp)}
    gens = [(one, (1, 0), zero, one), (one, (0, 1), zero, one), (zero, ((-1) % p, 0), one, zero)]
    out = []
    for a, b, c, d0 in gens:
        perm, sign = [], []
        for x, y in Vp:
            u, v = add(mul(a, x), mul(b, y)), add(mul(c, x), mul(d0, y))
            sc = u if v == zero else v
            w = (one, zero) if v == zero else (mul(u, inv(v)), one)
            perm.append(index[w])
            sign.append(chi(sc))
        perm, sign = np.array(perm), np.array(sign)
        assert np.array_equal(C[np.ix_(perm, perm)], sign[:, None] * C * sign[None, :])
        out.append((perm, sign))
    return out


def polygon_components(C, classes, field, tori, X):
    n = len(C)
    M = C - 5 * np.eye(n, dtype=np.int64)
    W = np.array([np.r_[1, (classes[0] == i).astype(np.int64)] for i in range(5)])
    assert not np.any(W @ M)
    u = np.array([1, 2, -2, 3, -3])
    assert sum(u) == 1 and sum(Fraction(1, int(v)) for v in u) == 1
    assert stacked_tangent_bound(M, u @ W) == 3
    seed = canonical(W)
    seen, todo = {seed}, [seed]
    gens = projective_generators(5, C, field)
    while todo:
        A = np.array(todo.pop())
        for perm, sign in gens:
            B = np.empty_like(A)
            B[:, perm] = A * sign
            key = canonical(B)
            if key not in seen:
                seen.add(key)
                todo.append(key)
    binset = {tuple(int(v) for v in x) for x in X}
    embedded, incidence = set(), Counter()
    bin_per_poly = Counter()
    poly_per_vertex = Counter()
    for W0 in seen:
        A = np.array(W0)
        ap = int(np.flatnonzero(np.all(A != 0, axis=0))[0])
        A = A * A[:, ap:ap + 1]
        assert np.all(A[:, ap] == 1)
        assert np.all(np.count_nonzero(A, axis=1) == 6)
        assert np.all(np.count_nonzero(A, axis=0)[np.arange(n) != ap] == 1)
        # tangent bound at the same rational polygon point in this subspace
        assert stacked_tangent_bound(M, u @ A) == 3
        # binary points of the polygon: u in {+-1}^5 with sum u = 1 (3 plus, 2 minus)
        cnt = 0
        for sg in it.product((1, -1), repeat=5):
            if sum(sg) == 1:
                z = np.array(sg) @ A
                zz = z * z[0]
                assert tuple(int(v) for v in zz) in binset
                poly_per_vertex[tuple(int(v) for v in zz)] += 1
                cnt += 1
        bin_per_poly[cnt] += 1
        for i in range(5):
            b, c, d, e = [j for j in range(5) if j != i]
            for (j, k), (l, m) in (((b, c), (d, e)), ((b, d), (c, e)), ((b, e), (c, d))):
                key = canonical([A[i], A[j] - A[k], A[l] - A[m]])
                embedded.add(key)
                incidence[key] += 1
    assert embedded == tori[2] and set(incidence.values()) == {1}
    assert len(poly_per_vertex) == len(X) and set(poly_per_vertex.values()) == {6}
    return len(seen), len(embedded), dict(bin_per_poly)


def order_twenty_six():
    C, classes, field = paley_square(5)
    n, s = len(C), 5
    X = binary_census(C, s)
    assert len(X) == 130
    i, j = np.triu_indices(n)
    gram_rank = rank_mod(X[:, i] * X[:, j])
    assert gram_rank == (n // 2) * (n // 2 + 1) // 2 - n + 1 == 66
    tori, hist, mh, bounds, per_vertex = binary_tori(C, X, s)
    counts = {k: len(v) for k, v in tori.items()}
    assert counts == {1: 1950, 2: 1170, 3: 325}
    npoly, n2, binpp = polygon_components(C, classes, field, tori, X)
    assert npoly == 78 and n2 == 1170 and binpp == {10: 78}
    # each k-torus contains 2^k binary points; per-vertex counts
    pv = {str(k): per_vertex[k] // len(X) for k in (1, 2, 3)}
    assert pv == {"1": 30, "2": 36, "3": 20}
    assert 1950 * 2 == 130 * 30 and 325 * 8 == 130 * 20 and 1170 * 4 == 130 * 36
    fmt = lambda c: {",".join(map(str, k)): v for k, v in sorted(c.items())}  # noqa: E731
    return {
        "binary_points": len(X),
        "binary_gram_linear_rank": gram_rank,
        "partition_counts_per_binary": fmt(hist),
        "maximal_partition_counts_per_binary": fmt(mh),
        "global_maximal_binary_tori": {str(k): v for k, v in sorted(counts.items())},
        "tangent_upper_bounds": {f"dim{k}|{','.join(map(str, w))}|tangent<={b}": v
                                 for (k, w, b), v in sorted(bounds.items())},
        "polygon_components": npoly,
        "binary_points_per_polygon": {str(k): v for k, v in binpp.items()},
        "two_tori_in_polygon_components": n2,
        "per_vertex": {"tori_dim1": 30, "tori_dim2_maximal": 36, "tori_dim3": 20, "polygon_components": 6},
        "certified_component_lower_bound": counts[1] + counts[3] + npoly,
        "matrix_sha256": hashlib.sha256(C.astype(np.int8).tobytes()).hexdigest(),
        "binary_points_sha256": hashlib.sha256(X.astype(np.int8).tobytes()).hexdigest(),
    }


def build():
    return {
        "schema": SCHEMA,
        "rank_prime": RANK_PRIME,
        "conventions": "Paley q=p^2, F_{p^2}=F_p[t]/(t^2-d), d least nonresidue; apex index 0; "
                       "eigenvalue +p; binary points normalized apex +1; tangent dims projective",
        "n10": order_ten(),
        "n26": order_twenty_six(),
    }


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--out")
    g.add_argument("--check")
    args = ap.parse_args()
    text = json.dumps(build(), indent=1, sort_keys=True) + "\n"
    if args.out:
        Path(args.out).write_text(text)
        print("wrote", args.out, hashlib.sha256(text.encode()).hexdigest())
    else:
        old = Path(args.check).read_text()
        if old != text:
            print("CHECK FAILED: regenerated certificate differs")
            sys.exit(1)
        print("CHECK OK", hashlib.sha256(text.encode()).hexdigest())


if __name__ == "__main__":
    main()
