#!/usr/bin/env python3
"""C1421 check 2: special members of the pencil s + t c_S via J(T) = (T+27)(T+3)^3/T, T = 81 t^2.

(a) exact: factor J(T) - j for the Fermat (j = 0) and Klein (j = -32768, CM by -11) values and for
    the other rational CM j-invariants; reduce the Klein factor modulo 11;
(b) evidence only: affine point counts over F_p of every member s + t c_S against the Fermat cubic
    and Klein's cubic x0^2 x1 + ... + x4^2 x0 (equal counts are necessary for projective equivalence
    over F_p, not sufficient);
(c) exact over F_11: singular points of Klein's cubic model and of the pencil member at T = 5.

Replay: taskset -c 0-2,4-14,16-23 uv run --no-project --with sympy --with numpy python -I check_special_members.py
"""
import itertools
import json
import numpy as np
import sympy as sp

T = sp.symbols("T")
NUM = lambda j: sp.expand((T + 27) * (T + 3) ** 3 - j * T)

CM_J = {-3: 0, -4: 1728, -7: -3375, -8: 8000, -11: -32768, -12: 54000, -16: 287496,
        -19: -884736, -27: -12288000, -28: 16581375, -43: -884736000,
        -67: -147197952000, -163: -262537412640768000}

cm_table = {}
for D, j in sorted(CM_J.items(), reverse=True):
    fac = sp.factor_list(NUM(j))[1]
    cm_table[str(D)] = [f"({sp.sstr(f)})^{m}" for f, m in sorted(fac, key=lambda fm: sp.sstr(fm[0]))]

klein_fac = sp.factor_list(NUM(-32768))[1]
klein_quads = [f for f, m in klein_fac if sp.degree(f, T) == 2]
klein_mod11 = {sp.sstr(f): sp.sstr(sp.factor(f, modulus=11)) for f, _ in klein_fac}
klein_roots = {sp.sstr(f): [sp.sstr(rt) for rt in sp.roots(f, T)] for f in klein_quads}

# ---------------------------------------------------------------- finite-field models
OMEGA = ["inf", 0, 1, 2, 3, 4]


def chi5(a):
    a %= 5
    return 0 if a == 0 else (1 if a in (1, 4) else -1)


S = [[0] * 6 for _ in range(6)]
for i, a in enumerate(OMEGA):
    for k, b in enumerate(OMEGA):
        if i != k:
            S[i][k] = 1 if "inf" in (a, b) else chi5(a - b)
TRIPLES = [(a, b, c, S[a][b] * S[b][c] * S[c][a]) for a, b, c in itertools.combinations(range(6), 3)]


def chunks(p):
    """Yield the six coordinate arrays on the sum-zero hyperplane, one (x0, x1) slab at a time."""
    r = np.arange(p, dtype=np.int64)
    grids = list(np.meshgrid(r, r, r, indexing="ij"))
    for x0 in range(p):
        for x1 in range(p):
            xs = [np.full_like(grids[0], x0), np.full_like(grids[0], x1)] + grids
            yield xs


def pencil_histogram(p):
    """hist[a, b] = #{x in F_p^5 : s(x) = a, c_S(x) = b} on the sum-zero hyperplane."""
    hist = np.zeros(p * p, dtype=np.int64)
    for xs in chunks(p):
        xs = xs + [(-sum(xs)) % p]
        s = sum(v * v % p * v for v in xs) % p
        c = sum(sg * (xs[a] * xs[b] % p * xs[c]) for a, b, c, sg in TRIPLES) % p
        hist += np.bincount((s * p + c).ravel(), minlength=p * p)
    return hist.reshape(p, p)


def count_form(p, form):
    return sum(int(np.count_nonzero(form(xs, p) == 0)) for xs in chunks(p))


def fermat(xs, p):
    return sum(v * v % p * v for v in xs) % p


def klein(xs, p):
    return sum(xs[i] * xs[i] % p * xs[(i + 1) % 5] for i in range(5)) % p


def member_counts(p):
    h = pencil_histogram(p)
    out = {}
    for t in range(p):
        out[t] = int(sum(h[a, b] for a in range(p) for b in range(p) if (a + t * b) % p == 0))
    out["inf"] = int(h[:, 0].sum())
    return out


def sqrt_mod(a, p):
    return sorted(x for x in range(p) if (x * x - a) % p == 0)


evidence = {}
for p in (7, 13, 19, 23, 31, 37, 67):
    mc = member_counts(p)
    row = {"fermat_count": count_form(p, fermat), "klein_count": count_form(p, klein)}
    row["t_matching_fermat"] = [t for t in range(p) if mc[t] == row["fermat_count"]]
    row["t_matching_klein"] = [t for t in range(p) if mc[t] == row["klein_count"]]
    # predictions: Fermat at T = -3 or its Fricke image T = -243; Klein at the roots of the quadratic factors
    pred_f = {"T=-3": sorted({t for t in range(p) if (81 * t * t + 3) % p == 0}),
              "T=-243": sorted({t for t in range(p) if (81 * t * t + 243) % p == 0})}
    pred_k = {}
    for f in klein_quads:
        ts = sorted({t for t in range(p) if int(f.subs(T, 81 * t * t)) % p == 0})
        pred_k[sp.sstr(f)] = ts
    row["t_predicted_fermat"] = pred_f
    row["t_predicted_klein_by_factor"] = pred_k
    evidence[str(p)] = row

# ---------------------------------------------------------------- characteristic 11
p = 11


def singular_points(grad):
    pts = set()
    for x in itertools.product(range(p), repeat=5):
        if not any(x):
            continue
        lead = next(v for v in x if v)
        if lead != 1:
            continue
        if all(g % p == 0 for g in grad(x)):
            pts.add(x)
    return pts


def klein_grad(x):
    return [2 * x[i] * x[(i + 1) % 5] + x[(i - 1) % 5] ** 2 for i in range(5)]


klein_sing_11 = singular_points(klein_grad)

xsym = sp.symbols("x0:5")
x6 = list(xsym) + [-sum(xsym)]
s_poly = sum(v ** 3 for v in x6)
c_poly = sum(sg * x6[a] * x6[b] * x6[c] for a, b, c, sg in TRIPLES)
chordal_11 = {}
for t in sqrt_mod((5 * pow(81, -1, p)) % p, p):       # T = 5 = 729/5 mod 11
    f = sp.expand(s_poly + t * c_poly)
    grads = [sp.lambdify(xsym, sp.diff(f, v), "math") for v in xsym]
    pts = singular_points(lambda x: [g(*x) for g in grads])
    chordal_11[str(t)] = len(pts)

cert = {
    "schema": "c1421-special-members-v1",
    "J": "(T+27)(T+3)^3/T, T = 81 t^2",
    "cm_factorizations_of_(T+27)(T+3)^3 - j*T": cm_table,
    "klein_factor_mod_11": klein_mod11,
    "klein_quadratic_roots": klein_roots,
    "point_count_evidence": evidence,
    "char11": {"klein_model_singular_points_F11": len(klein_sing_11),
               "pencil_T=5_singular_points_F11_by_t": chordal_11},
}
print(json.dumps(cert, sort_keys=True, indent=1))
