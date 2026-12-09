#!/usr/bin/env python3
"""C1422 link check 1: Klein's member at 11 versus the Clebsch hexagon of clebsch-rigidity.

Exact (sympy; F_11 arithmetic and Q(sqrt5) polynomial identities). Deterministic JSON on stdout.
Replay: taskset -c 0-2,4-14,16-23 uv run --no-project --with sympy python -I klein_at_11.py

Setup (C1421 dictionary): Omega = P^1(F_5) = [inf,0,1,2,3,4]; S = Paley conference matrix;
s = sum x^3, c = sum_T sigma_T x_T (triangle cubic of S); cubics on the sum-zero hyperplane.
Klein's member 9s + (4 +- sqrt(-11))c reduces at the prime (sqrt(-11)) to 9s + 4c over F_11
(and 9s - (4 +- sqrt(-11))c to 9s - 4c).
W_r = (r)-eigenspace of S, r^2 = 5; q(v) = (v_w^2)_w - mean (coordinatewise squaring, which kills
the signs of the monomial A5-action on W_r and lands in the permutation module).
"""
import itertools
import json
import sympy as sp

P = 11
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
assert S * S == 5 * sp.eye(6)
TRIPLES = list(itertools.combinations(range(6), 3))
SIGMA = {T: int(S[T[0], T[1]] * S[T[1], T[2]] * S[T[2], T[0]]) for T in TRIPLES}

X = sp.symbols("x0:6")
s_form = sum(v ** 3 for v in X)
c_form = sum(SIGMA[T] * X[T[0]] * X[T[1]] * X[T[2]] for T in TRIPLES)
Y = X[:5]
HYP = {X[5]: -sum(Y)}


def on_hyp(F):
    return sp.expand(F.subs(HYP))


out = {"schema": "c1422-klein-at-11-v1"}

# ---- 0. Reduction of Klein's member.  t = (4 + sqrt(-11))/9 has t^2 = (5+8sqrt(-11))/81.
r11 = sp.sqrt(-11)
for eps in (1, -1):
    t = (4 + eps * r11) / 9
    assert sp.expand(81 * t ** 2 - (5 + 8 * eps * r11)) == 0
out["klein_reduction"] = "9s+(4+-sqrt(-11))c -> 9s+4c and 9s-(4+-sqrt(-11))c -> 9s-4c mod (sqrt(-11)); t^2=16/81=4=9/5 mod 11 (chordal value)"
assert (16 * pow(81, -1, P)) % P == (9 * pow(5, -1, P)) % P == 4


# ---- 1. Singular points of 9s + eps*4c over F_11 on the hyperplane.
def proj_points(n):
    for q in itertools.product(range(P), repeat=n):
        if any(q) and next(v for v in q if v) == 1:
            yield q


def normalize(vec):
    vec = [int(v) % P for v in vec]
    lead = next(v for v in vec if v)
    inv = pow(lead, -1, P)
    return tuple((v * inv) % P for v in vec)


sing = {}
grads = {}
for eps in (1, -1):
    G = on_hyp(9 * s_form + eps * 4 * c_form)
    gr = [sp.lambdify(Y, sp.diff(G, v)) for v in Y]
    pts = [q for q in proj_points(5) if all(int(f(*q)) % P == 0 for f in gr)]
    sing[eps] = pts
    grads[eps] = G
out["singular_F11_points_count"] = {str(e): len(sing[e]) for e in sing}

# Hilbert function of the Jacobian ideal (degree-4 rational curve has HF = 4d+1).
G = grads[1]
J = [sp.diff(G, v) for v in Y]
GB = sp.groebner(J, *Y, order="grevlex", modulus=P)
lms = [sp.Poly(e, *Y, modulus=P).monoms(order="grevlex")[0] for e in GB.exprs]
hf = []
for d in range(1, 9):
    n = 0
    for m in itertools.combinations_with_replacement(range(5), d):
        e = [0] * 5
        for i in m:
            e[i] += 1
        if not any(all(e[k] >= l[k] for k in range(5)) for l in lms):
            n += 1
    hf.append(n)
out["jacobian_ideal_hilbert_function_deg1to8_mod11"] = hf

# Cubics on P^4 singular at the twelve points: dimension of that linear system.
mons3 = [m for m in itertools.combinations_with_replacement(range(5), 3)]
def mon(m):
    return sp.prod([Y[i] for i in m])
rows = []
for q in sing[1]:
    sub = dict(zip(Y, q))
    rows.append([int(mon(m).subs(sub)) % P for m in mons3])
    for v in Y:
        rows.append([int(sp.diff(mon(m), v).subs(sub)) % P for m in mons3])
def rank_mod_p(rows_):
    A = [list(r) for r in rows_]
    rk, col, ncol = 0, 0, len(A[0])
    while rk < len(A) and col < ncol:
        piv = next((i for i in range(rk, len(A)) if A[i][col] % P), None)
        if piv is None:
            col += 1
            continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = pow(A[rk][col], -1, P)
        A[rk] = [(v * inv) % P for v in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][col] % P:
                f = A[i][col]
                A[i] = [(a - f * b) % P for a, b in zip(A[i], A[rk])]
        rk += 1
        col += 1
    return rk


out["cubics_singular_at_the_12_points_dim"] = len(mons3) - rank_mod_p(rows)

# ---- 2. The golden frame W_r over F_11 and the squaring map.
res = {}
for r in (4, 7):  # the two square roots of 5 mod 11
    Pr = (sp.eye(6) + S * pow(r, -1, P)) * pow(2, -1, P)
    Pr = Pr.applyfunc(lambda e: int(e) % P)
    assert (Pr * Pr - Pr).applyfunc(lambda e: int(e) % P) == sp.zeros(6, 6)
    # basis of W_r = column space of Pr mod 11 (columns 0,1,2 are independent; check rank 3)
    B = [list(Pr[:, j]) for j in range(6)]
    basis = []
    for col in B:
        if rank_mod_p(basis + [col]) > len(basis):
            basis.append([int(v) % P for v in col])
        if len(basis) == 3:
            break
    assert len(basis) == 3

    def vec(a):
        return [sum(a[k] * basis[k][w] for k in range(3)) % P for w in range(6)]

    def qmap(v):
        sq = [(x * x) % P for x in v]
        mean = (sum(sq) * pow(6, -1, P)) % P
        return [(x - mean) % P for x in sq]

    conic = [a for a in proj_points(3) if sum(x * x for x in vec(a)) % P == 0]
    img = {normalize(qmap(vec(a))[:5]) for a in conic}
    entry = {"conic_F11_points": len(conic), "image_size": len(img)}
    for eps in (1, -1):
        entry[f"q(conic)==Sing(9s{'+' if eps == 1 else '-'}4c)"] = img == set(sing[eps])
    # hexagon points P_r e_w map to the vertices 6e_w - 1
    hexmap = []
    for w in range(6):
        v = [int(Pr[i, w]) for i in range(6)]
        vert = [(6 if i == w else 0) - 1 for i in range(6)]
        hexmap.append(normalize(qmap(v)) == normalize(vert))
    entry["hexagon_to_vertices"] = all(hexmap)
    # code: W_r as a [6,3,d] code over F_11
    dmin = min(sum(1 for x in vec(a) if x) for a in itertools.product(range(P), repeat=3) if any(a))
    entry["code_W_r_min_distance"] = dmin
    # C5 pairs: the Sylow-5 subgroup fixing w fixes two conic points; is x_w = 0 tangent there?
    # Check: image points with coordinate x_w = 0 (in 6 coordinates).
    pairs = {}
    for a in conic:
        x6 = qmap(vec(a))
        zero = [w for w in range(6) if x6[w] == 0]
        for w in zero:
            pairs.setdefault(w, []).append(a)
    entry["points_of_Gamma_on_each_hyperplane_x_w=0"] = [len(pairs.get(w, [])) for w in range(6)]
    res[str(r)] = entry
    if r == 4:
        basis4, conic4, vec4 = basis, conic, vec
out["golden_frame_mod11"] = res

# ---- 3. Projective equivalence with clebsch-rigidity's hexagon A and conic XZ = Y^2.
A = [(1, 10, 0), (1, 9, 1), (1, 4, 7), (1, 8, 5), (0, 1, 4), (1, 1, 7)]
Aset = {normalize(a) for a in A}
Pr4 = ((sp.eye(6) + S * pow(4, -1, P)) * pow(2, -1, P)).applyfunc(lambda e: int(e) % P)


def solve_mod(Mrows, rhs):
    """Solve 3x3 system mod P; Mrows list of 3 rows."""
    Mm = sp.Matrix(Mrows)
    det = int(Mm.det()) % P
    if det == 0:
        return None
    inv = (Mm.adjugate() * pow(det, -1, P)).applyfunc(lambda e: int(e) % P)
    return [int(e) % P for e in inv * sp.Matrix(rhs)]


# coordinates of hexagon points P_r e_w in basis4
def coords(v):
    # solve sum a_k basis4[k] = v using three independent coordinates
    for idx in itertools.combinations(range(6), 3):
        Mrows = [[basis4[k][i] for k in range(3)] for i in idx]
        sol = solve_mod(Mrows, [v[i] for i in idx])
        if sol is not None:
            return sol
    raise ValueError


H = [coords([int(Pr4[i, w]) for i in range(6)]) for w in range(6)]


def frame_map(src, dst):
    """projective map sending src[0..3] to dst[0..3] (4 points in general position)."""
    Ms = sp.Matrix([list(p) for p in src[:3]]).T
    Md = sp.Matrix([list(p) for p in dst[:3]]).T
    ls = solve_mod(Ms.tolist(), list(src[3]))
    ld = solve_mod(Md.tolist(), list(dst[3]))
    if ls is None or ld is None or 0 in ls or 0 in ld:
        return None
    Ms2 = Ms * sp.diag(*ls)
    Md2 = Md * sp.diag(*ld)
    det = int(Ms2.det()) % P
    inv = (Ms2.adjugate() * pow(det, -1, P)).applyfunc(lambda e: int(e) % P)
    return (Md2 * inv).applyfunc(lambda e: int(e) % P)


Qform = sp.zeros(3, 3)
for i in range(3):
    for j in range(3):
        Qform[i, j] = sum(basis4[i][w] * basis4[j][w] for w in range(6)) % P
target = sp.Matrix([[0, 0, 1], [0, -2, 0], [1, 0, 0]])  # 2(XZ - Y^2)
found = []
for perm in itertools.permutations(range(6), 4):
    Mp = frame_map(H, [A[k] for k in perm])
    if Mp is None:
        continue
    if all(normalize(list(Mp * sp.Matrix(h))) in Aset for h in H):
        Minv = (Mp.adjugate() * pow(int(Mp.det()) % P, -1, P)).applyfunc(lambda e: int(e) % P)
        Qt = (Minv.T * Qform * Minv).applyfunc(lambda e: int(e) % P)
        lam = [(int(Qt[i, j]) * pow(int(target[i, j]) % P, -1, P)) % P
               for i in range(3) for j in range(3) if int(target[i, j]) % P]
        zero_ok = all(int(Qt[i, j]) % P == 0 for i in range(3) for j in range(3) if int(target[i, j]) % P == 0)
        found.append(zero_ok and len(set(lam)) == 1)
out["hexagon_W4_projectively_equal_to_paper_A"] = {"maps": len(found), "all_send_invariant_conic_to_XZ=Y^2": all(found) and bool(found)}

# ---- 4. Characteristic zero: q(conic in W_r) is the singular curve of 5s + 3r c (r = sqrt5),
# and sum q(v)^2 = lambda (sum v^2)^2 on W_r.
r = sp.sqrt(5)
a = sp.symbols("a0:3")
char0 = {}
for sgn in (1, -1):
    rr = sgn * r
    Pr = (sp.eye(6) + S / rr) / 2
    v = [sp.expand(sum(a[k] * Pr[w, k] for k in range(3))) for w in range(6)]
    Qv = sp.expand(sum(x ** 2 for x in v))
    sq = [sp.expand(x ** 2) for x in v]
    mean = sum(sq) / 6
    qv = [sp.expand(x - mean) for x in sq]
    pull = sp.expand(sum(x ** 2 for x in qv))
    lam = sp.simplify(pull / Qv ** 2)
    for tsgn in (1, -1):
        F = 5 * s_form + tsgn * 3 * rr * c_form
        Fq = sp.expand(F.subs(dict(zip(X, qv))))
        gq = [sp.expand(sp.diff(F, xx).subs(dict(zip(X, qv)))) for xx in X]
        # singular on the hyperplane: all partials equal (Lagrange multiplier for sum x = 0)
        diffs = [sp.expand(gq[i] - gq[5]) for i in range(5)]
        Gb = sp.groebner([Qv], *a, order="grevlex", extension=sp.sqrt(5))
        rem_F = Gb.reduce(Fq)[1]
        rem_g = [Gb.reduce(dd)[1] for dd in diffs]
        char0[f"W_(r={'+' if sgn == 1 else '-'}sqrt5), member 5s{'+' if tsgn * sgn == 1 else '-'}3sqrt5 c"] = {
            "F(q(v)) = 0 mod Q": sp.simplify(rem_F) == 0,
            "grad F(q(v)) prop. to 1 mod Q": all(sp.simplify(x) == 0 for x in rem_g),
        }
    char0[f"lambda_r={'+' if sgn == 1 else '-'}sqrt5: sum q^2 / (sum v^2)^2"] = str(sp.nsimplify(lam))
out["char0_identities"] = char0

print(json.dumps(out, sort_keys=True, indent=1, default=str))
