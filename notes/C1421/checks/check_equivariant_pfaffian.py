#!/usr/bin/env python3
"""C1421 check 5 (numerical, double precision; evidence, not proof): equivariant Pfaffian
presentations of the pencil members.

Let U be the two-dimensional representation of the binary icosahedral group 2.A5, W = Sym^4 U (the
five-dimensional representation of A5) and V = Sym^5 U (dimension six).  As SL2-modules
wedge^2 V = Sym^8 U + Sym^4 U + Sym^0 U, and Sym^8 U restricted to A5 contains W once, so
Hom_{2.A5}(W, wedge^2 V) should have dimension two.  For a basis M1, M2 of that space the Pfaffian
Pf(alpha M1(x) + beta M2(x)) is an A5-invariant cubic on W for every (alpha : beta), hence a member
a s + b c_S of the pencil.  We compute the resulting map (alpha : beta) -> (a : b).

This addresses Remark 5.6 of Ballard-Duncan-Zhang, arXiv:2610.09962v1 ("It is likely that every
smooth member of the pencil is equivariantly Pfaffian for the binary icosahedral group").

Replay: taskset -c 0-2,4-14,16-23 uv run --no-project --with numpy python -I check_equivariant_pfaffian.py
"""
import itertools
import json
from math import comb
import numpy as np

rng = np.random.default_rng(20261209)
e = np.exp(2j * np.pi / 5)
gS = np.array([[e ** 3, 0], [0, e ** 2]])
gT = np.array([[-(e - e ** 4), e ** 2 - e ** 3], [e ** 2 - e ** 3, e - e ** 4]]) / np.sqrt(5)
assert abs(np.linalg.det(gS) - 1) < 1e-12 and abs(np.linalg.det(gT) - 1) < 1e-12


def sym(g, n):
    """Matrix of g on binary forms of degree n in the monomial basis u^(n-k) v^k (substitution action)."""
    a, b, c, d = g.ravel()
    M = np.zeros((n + 1, n + 1), dtype=complex)
    for k in range(n + 1):
        # (a u + c v)^(n-k) (b u + d v)^k
        p = np.array([1.0 + 0j])
        for _ in range(n - k):
            p = np.convolve(p, [a, c])
        for _ in range(k):
            p = np.convolve(p, [b, d])
        M[:, k] = p
    return M


def gkey(M):
    return tuple(np.round(M.astype(complex).ravel().view(float) + 0.31415e-4, 4))


def generate(gens):
    n = gens[0].shape[0]
    el = {gkey(np.eye(n)): np.eye(n, dtype=complex)}
    fr = [np.eye(n, dtype=complex)]
    while fr:
        new = []
        for g in fr:
            for h in gens:
                k = h @ g
                if gkey(k) not in el:
                    el[gkey(k)] = k
                    new.append(k)
                    assert len(el) <= 120
        fr = new
    return list(el.values())


assert len(generate([gS, gT])) == 120                 # binary icosahedral group
W_gens = [sym(gS, 4), sym(gT, 4)]
V_gens = [sym(gS, 5), sym(gT, 5)]
Wgrp = generate(W_gens)
assert len(Wgrp) == 60
assert sorted({int(round(np.trace(g).real)) for g in Wgrp}) == [-1, 0, 1, 5]

# Equivariant skew maps: tensors M[k] (6x6 skew, k = 0..4) with  rho_V M(x) rho_V^T = M(rho_W x).
skew_basis = []
for i, j in itertools.combinations(range(6), 2):
    E = np.zeros((6, 6), dtype=complex)
    E[i, j], E[j, i] = 1, -1
    skew_basis.append(E)
nvar = 5 * 15


def unpack(vec):
    return [sum(vec[k * 15 + m] * skew_basis[m] for m in range(15)) for k in range(5)]


rows = []
for gW, gV in zip(W_gens, V_gens):
    for col in range(nvar):
        v = np.zeros(nvar, dtype=complex)
        v[col] = 1
        Mk = unpack(v)
        # M(x) = sum_k x_k M_k ;  condition for all x:  gV M_k gV^T = sum_l (gW)_{l k} M_l
        lhs = [gV @ Mk[k] @ gV.T for k in range(5)]
        rhs = [sum(gW[l, k] * Mk[l] for l in range(5)) for k in range(5)]
        rows.append(np.concatenate([(lhs[k] - rhs[k])[np.triu_indices(6, 1)] for k in range(5)]))
A = np.array(rows).T.reshape(2 * nvar, nvar) if False else None
blocks = []
for g_index in range(2):
    cols = rows[g_index * nvar:(g_index + 1) * nvar]
    blocks.append(np.array(cols).T)
A = np.vstack(blocks)
u_, sv, vh = np.linalg.svd(A)
null_dim = int(np.sum(sv < 1e-9)) + (nvar - len(sv))
assert null_dim == 2
M1, M2 = unpack(vh[-1].conj()), unpack(vh[-2].conj())
for gW, gV in zip(W_gens, V_gens):                    # re-verify equivariance of the basis
    for Mk in (M1, M2):
        for k in range(5):
            assert np.allclose(gV @ Mk[k] @ gV.T, sum(gW[l, k] * Mk[l] for l in range(5)), atol=1e-8)

MATCHINGS = []


def matchings(items):
    if not items:
        yield []
        return
    a = items[0]
    for i in range(1, len(items)):
        rest = items[1:i] + items[i + 1:]
        for m in matchings(rest):
            yield [(a, items[i])] + m


def perm_sign(p):
    s, p = 1, list(p)
    for i in range(len(p)):
        while p[i] != i:
            j = p[i]
            p[i], p[j] = p[j], p[i]
            s = -s
    return s


for m in matchings(list(range(6))):
    MATCHINGS.append((perm_sign([v for pair in m for v in pair]), m))
assert len(MATCHINGS) == 15


def pf(M):
    return sum(sg * np.prod([M[i, j] for i, j in m]) for sg, m in MATCHINGS)


# the pencil basis s, c_S on W, built from the six D10-fixed functionals as in check_klein_location.py
def proj_order(M):
    P = np.eye(M.shape[0], dtype=complex)
    for n in range(1, 12):
        P = P @ M
        if np.allclose(P, np.eye(M.shape[0]), atol=1e-7):
            return n


u5 = next(g for g in Wgrp if proj_order(g) == 5)
w, Vv = np.linalg.eig(u5.T)
ell0 = Vv[:, np.argmin(np.abs(w - 1))]
ells = []
for g in Wgrp:
    l = g.T @ ell0
    if not any(np.allclose(l, m, atol=1e-7) for m in ells):
        ells.append(l)
assert len(ells) == 6 and np.allclose(sum(ells), 0, atol=1e-8)


def perm_of(g):
    return tuple(next(i for i, q in enumerate(ells) if np.allclose(g.T @ l, q, atol=1e-7)) for l in ells)


perms = {perm_of(g) for g in Wgrp}
orb = {frozenset(p[i] for i in (0, 1, 2)) for p in perms}
assert len(perms) == 60 and len(orb) == 10
triples = [frozenset(t) for t in itertools.combinations(range(6), 3)]
pts = rng.normal(size=(40, 5)) + 1j * rng.normal(size=(40, 5))
Xp = np.stack([pts @ l for l in ells], axis=1)
s_val = (Xp ** 3).sum(axis=1)
c_val = sum((1 if t in orb else -1) * np.prod(Xp[:, sorted(t)], axis=1) for t in triples)
basis = np.stack([s_val, c_val], axis=1)


def member(alpha, beta):
    vals = np.array([pf(sum(x[k] * (alpha * M1[k] + beta * M2[k]) for k in range(5))) for x in pts])
    coef = np.linalg.lstsq(basis, vals, rcond=None)[0]
    resid = np.max(np.abs(basis @ coef - vals)) / max(np.max(np.abs(vals)), 1e-300)
    return coef, resid


# a(alpha, beta), b(alpha, beta) are binary cubics: interpolate from 4 + check on extra samples
samples = [(1, 0), (0, 1), (1, 1), (1, -1), (1, 2), (2, 1), (1, 1j)]
data = []
max_resid = 0.0
for al, be in samples:
    coef, resid = member(al, be)
    max_resid = max(max_resid, float(resid))
    data.append((al, be, coef))
assert max_resid < 1e-7                               # every Pfaffian lies in the pencil
Vand = np.array([[al ** 3, al ** 2 * be, al * be ** 2, be ** 3] for al, be, _ in data])
a_coef = np.linalg.lstsq(Vand, np.array([c[0] for _, _, c in data]), rcond=None)[0]
b_coef = np.linalg.lstsq(Vand, np.array([c[1] for _, _, c in data]), rcond=None)[0]
fit_err = float(max(np.max(np.abs(Vand @ a_coef - [c[0] for _, _, c in data])),
                    np.max(np.abs(Vand @ b_coef - [c[1] for _, _, c in data]))))
assert fit_err < 1e-7
# the map (alpha:beta) -> (a:b) is constant iff the 2x4 coefficient matrix has rank one
rank = int(np.linalg.matrix_rank(np.stack([a_coef, b_coef]), tol=1e-7))
# degree of the map = 3 - deg gcd(a, b): count common roots
ra = np.roots(a_coef) if abs(a_coef[0]) > 1e-9 else np.roots(a_coef[1:])
rb = np.roots(b_coef) if abs(b_coef[0]) > 1e-9 else np.roots(b_coef[1:])
common = sum(1 for x in ra if np.min(np.abs(rb - x)) < 1e-5) if len(ra) and len(rb) else 0
lead_common = int(abs(a_coef[0]) < 1e-9 and abs(b_coef[0]) < 1e-9)

# which (alpha:beta) give the special members?  t = b/a ; chordal t^2 = 9/5, Segre b = 0, conference a = 0
def t2_at(al, be):
    a = np.polyval(a_coef, al / be) if be != 0 else a_coef[0]
    b = np.polyval(b_coef, al / be) if be != 0 else b_coef[0]
    return complex((b / a) ** 2) if abs(a) > 1e-12 else None


cert = {
    "schema": "c1421-equivariant-pfaffian-v1",
    "dim_Hom(W, wedge2 V)": null_dim,
    "max_relative_residual_of_Pf_in_pencil": float(f"{max_resid:.2e}"),
    "coefficient_matrix_rank": rank,
    "common_roots_of_a_and_b": int(common) + lead_common,
    "map_degree": 3 - int(common) - lead_common,
    "a_coefficients_abs": [float(f"{abs(v):.6g}") for v in a_coef],
    "b_coefficients_abs": [float(f"{abs(v):.6g}") for v in b_coef],
    "verdict": "NONCONSTANT" if rank == 2 else "CONSTANT",
}
print(json.dumps(cert, sort_keys=True, indent=1))
