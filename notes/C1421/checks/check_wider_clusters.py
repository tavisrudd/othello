#!/usr/bin/env python3
"""C1421 check 3: the arithmetic (sym5) marked family and the oscillator papers on the same carrier.

(i)   sym5 family X_h: (h-1) p3 + 6 g3 = 0, g3 = orbit cubic of {inf,0,1}: equals h*s + 3*eps*c_S on
      the sum-zero hyperplane; dictionary t = 3 eps / h, z = h^2 = 729/T; J_3, J_1 and the Fricke map.
(ii)  conference-noise-metastability: the ten rows of B are the ten nodes of the Segre cubic, and
      C_10 = (1/2) B B^T - 3 I is their signed Gram matrix; its columns are the six coordinates.
(iii) the order-six matrix C_6 of that paper is switching-isomorphic to the Paley matrix S; the
      three-phase extremal states of z^* C_6 z are described by their phase classes.

Replay: taskset -c 0-2,4-14,16-23 uv run --no-project --with sympy python -I check_wider_clusters.py
"""
import itertools
import json
import sympy as sp

OMEGA = ["inf", 0, 1, 2, 3, 4]
IDX = {w: i for i, w in enumerate(OMEGA)}


def chi(a):
    a %= 5
    return 0 if a == 0 else (1 if a in (1, 4) else -1)


S = sp.zeros(6, 6)
for a in OMEGA:
    for b in OMEGA:
        if a != b:
            S[IDX[a], IDX[b]] = 1 if "inf" in (a, b) else chi(a - b)


def mobius(a, b, c, d):
    def f(x):
        if x == "inf":
            return "inf" if c % 5 == 0 else (a * pow(c, -1, 5)) % 5
        num, den = (a * x + b) % 5, (c * x + d) % 5
        return "inf" if den == 0 else (num * pow(den, -1, 5)) % 5
    return tuple(IDX[f(w)] for w in OMEGA)


gens = [mobius(1, 1, 0, 1), mobius(0, -1, 1, 0)]
G = {tuple(range(6))}
frontier = list(G)
while frontier:
    new = []
    for g in frontier:
        for h in gens:
            k = tuple(h[g[i]] for i in range(6))
            if k not in G:
                G.add(k)
                new.append(k)
    frontier = new
assert len(G) == 60

# ------------------------------------------------------------------ (i) sym5 dictionary
x = sp.symbols("x0:6")
sub = {x[5]: -sum(x[:5])}
orbit = {frozenset(g[i] for i in (IDX["inf"], IDX[0], IDX[1])) for g in G}
assert len(orbit) == 10
triples = [frozenset(T) for T in itertools.combinations(range(6), 3)]
sigma = {T: S[a, b] * S[b, c] * S[c, a] for T in triples for a, b, c in [sorted(T)]}
eps_set = {sigma[T] for T in orbit}
assert len(eps_set) == 1
eps = int(eps_set.pop())
p3 = sum(v ** 3 for v in x)
g3 = sum(sp.prod([x[i] for i in T]) for T in orbit)
cS = sum(sigma[T] * sp.prod([x[i] for i in T]) for T in triples)
h = sp.symbols("h")
lhs = sp.expand(((h - 1) * p3 + 6 * g3).subs(sub))
rhs = sp.expand((h * p3 + 3 * eps * cS).subs(sub))
assert sp.expand(lhs - rhs) == 0                    # X_h = h s + 3 eps c_S

z, T = sp.symbols("z T")
J = lambda u: (u + 27) * (u + 3) ** 3 / u           # J(T) of cubic-gluing-resolvent = J_3 of sym5
J1 = (z + 27) * (z + 243) ** 3 / z ** 3
assert sp.simplify(J(729 / z) - J1) == 0            # norm axis of X_h (T = 729/z) is E_z; root curve is R_z
dictionary = {
    "member": "X_h = h*s + 3*eps*c_S ; pencil parameter t = 3*eps/h ; z = h^2 = 729/T ; Fricke h -> 27/h is t -> 1/(3t)",
    "eps": eps,
    "segre_s": "h = inf (z = inf, T = 0)",
    "conference_c": "h = 0 (z = 0, T = inf)",
    "chordal": "h^2 = 5 (z = 5, d = z - 5 = 0, T = 729/5)",
    "five_A2": "h^2 = -27 (z = -27 = T, fixed by Fricke)",
    "fricke_fixed_smooth": "h^2 = 27 (T = 27, j = 54000, CM -12)",
}
assert sp.Rational(729, 5) == 729 / sp.Integer(5) and sp.Rational(9, 1) / 5 == sp.Rational(9, 5)

# ------------------------------------------------------------------ (ii) ten oscillators = Segre nodes
cells = [(i, j) for i in range(3) for j in range(3)]
verts = ["apex"] + cells


def row_vec(i):
    return [1] + [-1 if c[0] == i else 1 for c in cells]


def col_vec(j):
    return [1] + [-1 if c[1] == j else 1 for c in cells]


cols = [row_vec(0), row_vec(1), row_vec(2)] + [[-v for v in col_vec(j)] for j in range(3)]
B = sp.Matrix(10, 6, lambda a, b: cols[b][a])
assert B.T * B == 12 * sp.eye(6) - 2 * sp.ones(6, 6)
C10 = B * B.T / 2 - 3 * sp.eye(10)
assert C10 == C10.T and C10 * C10 == 9 * sp.eye(10)
assert all(C10[i, i] == 0 for i in range(10))
assert all(abs(C10[i, k]) == 1 for i in range(10) for k in range(10) if i != k)
# the paper's stated couplings: apex +, same row or column +, else -
for a, va in enumerate(verts):
    for b, vb in enumerate(verts):
        if a == b:
            continue
        want = 1 if "apex" in (va, vb) or va[0] == vb[0] or va[1] == vb[1] else -1
        assert C10[a, b] == want
rows = [tuple(B.row(a)) for a in range(10)]
assert all(sum(r) == 0 for r in rows)               # balanced 3+3, in the sum-zero hyperplane
parts = {frozenset([frozenset(i for i in range(6) if r[i] == 1), frozenset(i for i in range(6) if r[i] == -1)]) for r in rows}
assert len(parts) == 10                             # all ten 3+3 partitions, each once
# each row is a singular point of the Segre cubic {sum x^3 = 0} in P(sum-zero): grad = 3 x^2 is constant
assert all(len({v * v for v in r}) == 1 and sum(v ** 3 for v in r) == 0 for r in rows)
# coupling sign = (1/2) <n_I, n_J>, i.e. + iff |I cap J| is 2 for the positive triples I, J
gram_vals = sorted({int(sum(a * b for a, b in zip(rows[i], rows[k]))) for i in range(10) for k in range(10) if i != k})
assert gram_vals == [-2, 2]

# ------------------------------------------------------------------ (iii) order six
C6 = sp.Matrix([[0, 1, 1, 1, 1, 1], [1, 0, 1, -1, -1, 1], [1, 1, 0, 1, -1, -1],
                [1, -1, 1, 0, 1, -1], [1, -1, -1, 1, 0, 1], [1, 1, -1, -1, 1, 0]])
assert C6 * C6 == 5 * sp.eye(6)
sig6 = {T: C6[a, b] * C6[b, c] * C6[c, a] for T in triples for a, b, c in [sorted(T)]}
iso = {1: 0, -1: 0}
for perm in itertools.permutations(range(6)):
    img = {frozenset(perm[i] for i in T): sig6[T] for T in triples}
    for sgn in (1, -1):
        if all(img[T] == sgn * sigma[T] for T in triples):
            iso[sgn] += 1
assert iso[1] == 60 and iso[-1] == 60               # [C6] = [S] = pi[-S]; stabilizer A5, normalizer S5

w = sp.exp(2 * sp.pi * sp.I / 3)
vals = {}
for ks in itertools.product(range(3), repeat=5):
    k = (0,) + ks
    val = sum(int(C6[i, j]) * sp.Rational(1) * (2 if (k[i] - k[j]) % 3 == 0 else -1) for i in range(6) for j in range(i + 1, 6))
    vals[k] = val                                    # = z^* C6 z for z_i = w^{k_i}
top, bot = max(vals.values()), min(vals.values())
top_states = [k for k, v in vals.items() if v == top]
bot_states = [k for k, v in vals.items() if v == bot]


def class_sizes(k):
    return tuple(sorted(k.count(a) for a in range(3)))


three_phase = {
    "max_zCz": int(top), "count_max": len(top_states), "class_sizes_max": sorted({class_sizes(k) for k in top_states}),
    "min_zCz": int(bot), "count_min": len(bot_states), "class_sizes_min": sorted({class_sizes(k) for k in bot_states}),
}
# the 2+2+2 extremal states: are their three pairs the edges of a perfect matching (syntheme)?
synthemes_max = {frozenset(frozenset(i for i in range(6) if k[i] == a) for a in range(3)) for k in top_states}
synthemes_min = {frozenset(frozenset(i for i in range(6) if k[i] == a) for a in range(3)) for k in bot_states}
three_phase["distinct_partitions_max"] = len(synthemes_max)
three_phase["distinct_partitions_min"] = len(synthemes_min)
three_phase["partitions_shared"] = len(synthemes_max & synthemes_min)

cert = {
    "schema": "c1421-wider-clusters-v1",
    "sym5_dictionary": dictionary,
    "oscillators_order_ten": {"rows_of_B_are_the_ten_segre_nodes": True, "C10_is_half_gram_minus_3I": True,
                              "offdiagonal_gram_values": gram_vals},
    "order_six": {"C6_two_graph_isomorphisms_to_S": iso[1], "to_minus_S": iso[-1], "three_phase_extrema": three_phase},
}
print(json.dumps(cert, sort_keys=True, indent=1))
