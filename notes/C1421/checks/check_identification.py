#!/usr/bin/env python3
"""C1421 check 1: the pencil <s, c_S> of chordal-conference-reconstruction is the
nonstandard A5 pencil P + tQ of cubic-gluing-resolvent / six-axis-cubic-pencil.

Exact (sympy, QQ and QQ(sqrt5)); deterministic; prints a canonical JSON certificate.
Replay: taskset -c 0-2,4-14,16-23 uv run --no-project --with sympy python -I check_identification.py
"""
import itertools
import json
import sympy as sp

OMEGA = ["inf", 0, 1, 2, 3, 4]          # P^1(F_5)
IDX = {w: i for i, w in enumerate(OMEGA)}


def chi(a):
    a %= 5
    return 0 if a == 0 else (1 if a in (1, 4) else -1)


# Paley conference matrix of order six.
S = sp.zeros(6, 6)
for a in OMEGA:
    for b in OMEGA:
        if a == b:
            continue
        S[IDX[a], IDX[b]] = 1 if "inf" in (a, b) else chi(a - b)
assert S == S.T and S * S == 5 * sp.eye(6)


def mobius(a, b, c, d):
    def f(x):
        if x == "inf":
            return "inf" if c % 5 == 0 else (a * pow(c, -1, 5)) % 5
        num, den = (a * x + b) % 5, (c * x + d) % 5
        return "inf" if den == 0 else (num * pow(den, -1, 5)) % 5
    return tuple(IDX[f(w)] for w in OMEGA)


gens = [mobius(1, 1, 0, 1), mobius(0, -1, 1, 0)]   # x+1, -1/x generate PSL2(5)
tau = mobius(2, 0, 0, 1)                           # x -> 2x, in PGL2(5) \ PSL2(5)


def compose(p, q):
    return tuple(p[q[i]] for i in range(6))


G = {tuple(range(6))}
frontier = list(G)
while frontier:
    new = []
    for g in frontier:
        for h in gens:
            k = compose(h, g)
            if k not in G:
                G.add(k)
                new.append(k)
    frontier = new
assert len(G) == 60
assert len({g[0] for g in G}) == 6                 # transitive
assert tau not in G

# Character of the sum-zero module on class representatives: W_5 = (5,1,-1,0,0).
def order(g):
    k, h = 1, g
    while h != tuple(range(6)):
        h, k = compose(g, h), k + 1
    return k


char = {}
for g in G:
    char.setdefault(order(g), set()).add(sum(1 for i in range(6) if g[i] == i) - 1)
assert char == {1: {5}, 2: {1}, 3: {-1}, 5: {0}}
norm = sp.Rational(sum((sum(1 for i in range(6) if g[i] == i) - 1) ** 2 for g in G), 60)
assert norm == 1                                   # absolutely irreducible

# Orbits of G on triples; triple sign of S is constant on each.
triples = [frozenset(t) for t in itertools.combinations(range(6), 3)]
sigma = {T: S[a, b] * S[b, c] * S[c, a] for T in triples for a, b, c in [sorted(T)]}
orbits = []
seen = set()
for T in triples:
    if T in seen:
        continue
    orb = {frozenset(g[i] for i in T) for g in G}
    seen |= orb
    orbits.append(orb)
assert sorted(len(o) for o in orbits) == [10, 10]
signs = [{sigma[T] for T in o} for o in orbits]
assert all(len(s) == 1 for s in signs) and signs[0] != signs[1]
# tau exchanges the two orbits (so it negates Q and c_S).
assert {frozenset(tau[i] for i in T) for T in orbits[0]} == orbits[1]

x = sp.symbols("x0:6")
P = sum(v ** 3 for v in x)
Tplus = [o for o, s in zip(orbits, signs) if s == {1}][0]
Tminus = [o for o, s in zip(orbits, signs) if s == {-1}][0]
Q = sum(sp.prod([x[i] for i in T]) for T in Tplus) - sum(sp.prod([x[i] for i in T]) for T in Tminus)
c_hat = sum(sigma[T] * sp.prod([x[i] for i in T]) for T in triples)
assert sp.expand(Q - c_hat) == 0                   # Q = c_S on the nose (orbit labelled by sign +)

# Parameter dictionary.  Member P + t Q  <->  [a s + b c_S] with t = b/a,  T = 81 t^2.
t2_chordal = sp.Rational(9, 5)                     # 5 b^2 = 9 a^2
t2_cusp = sp.Rational(-1, 3)                       # c_S +- sqrt(-3) s
Tv = sp.symbols("T")
J = (Tv + 27) * (Tv + 3) ** 3 / Tv
assert 81 * t2_chordal == sp.Rational(729, 5) and 81 * t2_cusp == -27
assert J.subs(Tv, sp.Rational(729, 5)) == sp.Rational(2 ** 14 * 31 ** 3, 5 ** 3)
assert J.subs(Tv, -27) == 0

# Golden frame determinant: 300 det X_r(x) = 5 s + 3 r c_S on the sum-zero hyperplane,
# so the chordal member of chordal-conference-reconstruction is P + (3r/5) Q.
r = sp.sqrt(5)
frame_ok = {}
for sgn in (1, -1):
    rr = sgn * r
    Pr = (sp.eye(6) + S / rr) / 2
    assert sp.simplify(Pr * Pr - Pr) == sp.zeros(6, 6)
    basis = Pr.columnspace()
    assert len(basis) == 3
    Bm = sp.Matrix.hstack(*basis)                  # 6x3, columns span W_r
    Gram = (Bm.T * Bm)
    X = Gram.inv() * (Bm.T * sp.diag(*x) * Bm)     # matrix of w -> P_r(x.w) on W_r
    det = sp.expand(sp.simplify(X.det()))
    sub = {x[5]: -sum(x[:5])}
    lhs = sp.expand(300 * det.subs(sub))
    rhs = sp.expand((5 * P + 3 * rr * Q).subs(sub))
    frame_ok[sgn] = sp.simplify(lhs - rhs) == 0
    assert frame_ok[sgn]

# The F_4 heart.  H = D_6 / 2 D_6^dual = (sum-zero vectors of F_2^6) / <1>.
# phi_S = (I + S)/2 preserves D_6 and 2 D_6^dual; on H it satisfies phi^2 = phi + 1.
def in_D6(v):
    return all(sp.Integer(c).is_integer for c in v) and sum(v) % 2 == 0


phi = (sp.eye(6) + S) / 2
e = [sp.Matrix([1 if i == j else 0 for i in range(6)]) for j in range(6)]
d6_gens = [e[0] + e[j] for j in range(1, 6)] + [e[0] - e[1]]
assert all(in_D6(list(phi * v)) for v in d6_gens)  # phi D_6 subset D_6
half = sp.Matrix([sp.Rational(1, 2)] * 6)
dual_gens = e + [half]                             # D_6^dual = Z^6 + Z (1/2)1
for v in dual_gens:                                # phi (2 D_6^dual) subset 2 D_6^dual
    w = phi * (2 * v)
    w2 = w / 2
    assert all((2 * c).is_integer for c in w2) and len({(2 * c) % 2 for c in w2}) == 1

# Coordinates on H: basis u_j = e_0 + e_j (j = 1..4) of sum-zero(F_2^6) modulo 1.
def to_H(v):
    v = [int(c) % 2 for c in v]
    assert sum(v) % 2 == 0
    if v[5]:
        v = [(c + 1) % 2 for c in v]
    return tuple(v[1:5])                           # x0 determined by parity


def mat_on_H(f):
    cols = [to_H(f(e[0] + e[j])) for j in range(1, 5)]
    return sp.Matrix(4, 4, lambda i, j: cols[j][i])


def mod2(M):
    return M.applyfunc(lambda c: c % 2)


Phi = mat_on_H(lambda v: phi * v)
assert mod2(Phi * Phi + Phi + sp.eye(4)) == sp.zeros(4, 4)          # phi^2 = phi + 1 on H
PhiNeg = mat_on_H(lambda v: ((sp.eye(6) - S) / 2) * v)
assert mod2(PhiNeg + Phi + sp.eye(4)) == sp.zeros(4, 4)             # phi_{-S} = phi_S + 1 = phi_S^2


def perm_mat(g):
    M = sp.zeros(6, 6)
    for i in range(6):
        M[g[i], i] = 1
    return M


gen_H = [mat_on_H(lambda v, g=g: perm_mat(g) * v) for g in gens]
assert all(mod2(A * Phi - Phi * A) == sp.zeros(4, 4) for A in gen_H)  # G-linear
tau_H = mat_on_H(lambda v: perm_mat(tau) * v)
assert mod2(tau_H * Phi - (Phi + sp.eye(4)) * tau_H) == sp.zeros(4, 4)  # tau is Frobenius-semilinear

# End_{F_2 G}(H) has exactly four elements {0, 1, phi, phi+1}: it is F_4.
commutant = 0
for bits in itertools.product((0, 1), repeat=16):
    M = sp.Matrix(4, 4, bits)
    if all(mod2(A * M - M * A) == sp.zeros(4, 4) for A in gen_H):
        commutant += 1
assert commutant == 4

# Six-axis polarization 6I - J on Z^Omega / Z1: Smith form (1,6,6,6,6).
from sympy.matrices.normalforms import smith_normal_form
G6 = 6 * sp.eye(6) - sp.ones(6, 6)
G5 = G6[:5, :5]                                    # basis e_0..e_4 of Z^6/Z1
snf = sorted(int(abs(d)) for d in smith_normal_form(G5, domain=sp.ZZ).diagonal())
assert snf == [1, 6, 6, 6, 6]

cert = {
    "schema": "c1421-identification-v1",
    "group_order": 60,
    "triple_orbits": [10, 10],
    "Q_equals_triangle_cubic": True,
    "outer_coset_negates_Q": True,
    "character_W5": [5, 1, -1, 0, 0],
    "parameter_map": "P + tQ = s + t c_S ; T = 81 t^2",
    "chordal": {"t2": "9/5", "T": "729/5", "j": "2^14*31^3/5^3", "frame_determinant_identity": [frame_ok[1], frame_ok[-1]]},
    "five_A2": {"t2": "-1/3", "T": "-27", "j": "0"},
    "heart": {"dim_F2": 4, "phi_minpoly": "x^2+x+1", "commutant_size": commutant,
              "negation_is_frobenius": True, "outer_coset_semilinear": True},
    "six_axis_smith": snf,
    "verdict": "IDENTIFIED",
}
print(json.dumps(cert, sort_keys=True, indent=1))
