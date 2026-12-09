#!/usr/bin/env python3
"""C1421 check 4 (numerical, double precision; evidence, not proof): locate Klein's cubic in the
pencil s + t c_S.

PSL2(11) acts on the odd part of the Weil representation of SL2(F_11) (dimension five).  We build it
from T = diag(zeta^(k^2/2)) and the sine transform S, find its invariant cubic F (Klein's cubic), pick
an icosahedral subgroup A5, take the six functionals fixed by the six dihedral subgroups D10 as the
coordinates x_omega, form s = sum x^3 and c = signed triple sum, and solve F = a s + b c.

Replay: taskset -c 0-2,4-14,16-23 uv run --no-project --with numpy python -I check_klein_location.py
"""
import itertools
import json
import numpy as np

rng = np.random.default_rng(20261209)
z11 = np.exp(2j * np.pi / 11)
ks = np.arange(1, 6)
Tm = np.diag(z11 ** (6 * ks * ks % 11))          # zeta^(k^2/2)
Sm = (2 / np.sqrt(11)) * np.sin(2 * np.pi * np.outer(ks, ks) / 11)
assert np.allclose(Sm @ Sm, np.eye(5))


def key(M):
    A = np.kron(M, M.conj()).astype(complex)         # projective class
    A = A / np.abs(np.linalg.det(M)) ** (2 / 5)
    return tuple(np.round(A.ravel().view(float) + 0.31415e-4, 4))   # offset keeps exact zeros off a rounding boundary


def generate(gens, limit):
    elems = {key(np.eye(5)): np.eye(5, dtype=complex)}
    frontier = [np.eye(5, dtype=complex)]
    while frontier:
        new = []
        for g in frontier:
            for h in gens:
                k = h @ g
                kk = key(k)
                if kk not in elems:
                    elems[kk] = k
                    new.append(k)
                    assert len(elems) <= limit
        frontier = new
    return list(elems.values())


G660 = generate([Tm, Sm], 660)
assert len(G660) == 660

# Invariant cubic: monomials y_i^2 y_j fixed by T have j = +-3i mod 11; signs fixed by S-invariance.
pairs = []
for i in range(1, 6):
    j = (3 * i) % 11
    pairs.append((i, j if j <= 5 else 11 - j))
pts = rng.normal(size=(60, 5)) + 1j * rng.normal(size=(60, 5))


def cubic(signs):
    return lambda Y: sum(sg * Y[:, i - 1] ** 2 * Y[:, j - 1] for sg, (i, j) in zip(signs, pairs))


good = []
for signs in itertools.product((1, -1), repeat=4):
    signs = (1,) + signs
    F = cubic(signs)
    ratio = F(pts @ Sm.T) / F(pts)
    if np.allclose(ratio, ratio[0], atol=1e-8):
        good.append((signs, complex(ratio[0])))
assert len(good) == 1
signs, s_ratio = good[0]
F = cubic(signs)


def proj_order(M):
    P = np.eye(5, dtype=complex)
    for n in range(1, 12):
        P = P @ M
        if np.allclose(P, P[0, 0] * np.eye(5), atol=1e-7):
            return n
    return None


def normalize(M, n):
    """Scale M (projective order 2 or 3) to the genuine W_5 matrix: det 1, trace 1 or -1."""
    M = M / np.linalg.det(M) ** (1 / 5)
    want = 1 if n == 2 else -1
    for k in range(5):
        N = M * np.exp(2j * np.pi * k / 5)
        if abs(np.trace(N) - want) < 1e-6:
            return N
    return None


inv = [normalize(M, 2) for M in G660 if proj_order(M) == 2]
tri = [normalize(M, 3) for M in G660 if proj_order(M) == 3]
inv = [M for M in inv if M is not None]
tri = [M for M in tri if M is not None]
assert len(inv) == 55 and len(tri) == 110

A5 = None
for a in inv[:4]:
    for b in tri:
        if proj_order(a @ b) == 5:
            try:
                cand = generate([a, b], 60)
            except AssertionError:
                continue
            if len(cand) == 60:
                A5 = (a, b)
                break
    if A5:
        break
assert A5 is not None
a, b = A5


def gkey(M):
    return tuple(np.round(M.astype(complex).ravel().view(float) + 0.31415e-4, 4))


grp = {gkey(np.eye(5)): np.eye(5, dtype=complex)}
frontier = [np.eye(5, dtype=complex)]
while frontier:
    new = []
    for g in frontier:
        for h in (a, b):
            k = h @ g
            if gkey(k) not in grp:
                grp[gkey(k)] = k
                new.append(k)
    frontier = new
grp = list(grp.values())
assert len(grp) == 60                                # a genuine linear A5
chars = sorted({int(round(np.trace(g).real)) for g in grp})
assert chars == [-1, 0, 1, 5]

# functional fixed by a dihedral subgroup: left eigenvector of an order-five u with eigenvalue 1
u = next(g for g in grp if proj_order(g) == 5)
w, V = np.linalg.eig(u.T)
ell0 = V[:, np.argmin(np.abs(w - 1))]
ells = []
for g in grp:
    l = g.T @ ell0
    if not any(np.allclose(l, m, atol=1e-7) for m in ells):
        ells.append(l)
assert len(ells) == 6
assert np.allclose(sum(ells), 0, atol=1e-8)          # coordinates sum to zero
X = lambda Y: np.stack([Y @ l for l in ells], axis=1)


def perm_of(g):
    out = []
    for l in ells:
        m = g.T @ l
        out.append(next(i for i, q in enumerate(ells) if np.allclose(m, q, atol=1e-7)))
    return tuple(out)


perms = {perm_of(g) for g in grp}
assert len(perms) == 60
orb = {frozenset(p[i] for i in (0, 1, 2)) for p in perms}
assert len(orb) == 10
triples = [frozenset(t) for t in itertools.combinations(range(6), 3)]


def s_fn(Y):
    return (X(Y) ** 3).sum(axis=1)


def c_fn(Y):
    x = X(Y)
    return sum((1 if t in orb else -1) * np.prod(x[:, sorted(t)], axis=1) for t in triples)


A = np.stack([s_fn(pts), c_fn(pts)], axis=1)
coef, res, rank, sv = np.linalg.lstsq(A, F(pts), rcond=None)
resid = float(np.max(np.abs(A @ coef - F(pts))) / np.max(np.abs(F(pts))))
assert resid < 1e-8
t = coef[1] / coef[0]
Tval = 81 * t * t
cands = {
    "(4+sqrt(-11))/9": (4 + 1j * np.sqrt(11)) / 9, "(4-sqrt(-11))/9": (4 - 1j * np.sqrt(11)) / 9,
    "(2sqrt(-3)+sqrt(-11))/9": (2j * np.sqrt(3) + 1j * np.sqrt(11)) / 9,
    "(2sqrt(-3)-sqrt(-11))/9": (2j * np.sqrt(3) - 1j * np.sqrt(11)) / 9,
}
match = sorted(name for name, v in cands.items() if min(abs(t - v), abs(t + v)) < 1e-7)
cert = {
    "schema": "c1421-klein-location-v1",
    "klein_cubic_signs_on_pairs": [list(p) + [sg] for p, sg in zip(pairs, signs)],
    "fit_residual_below": 1e-8,
    "t_squared": [round(float((t * t).real), 9), round(float((t * t).imag), 9)],
    "T": [round(float(Tval.real), 8), round(float(Tval.imag), 8)],
    "T_minpoly_values": {"T^2-10T+729": round(float(abs(Tval ** 2 - 10 * Tval + 729)), 6),
                         "T^2+46T+1": round(float(abs(Tval ** 2 + 46 * Tval + 1)), 6)},
    "t_matches_up_to_sign": match,
}
print(json.dumps(cert, sort_keys=True, indent=1))
