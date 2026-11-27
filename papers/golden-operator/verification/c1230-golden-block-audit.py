#!/usr/bin/env python3
"""Exact checks for the C1230 correctness repairs of the golden-operator paper.

Run from the repository root:

    uv run -q --with sympy==1.13.3 python \
        papers/golden-operator/verification/c1230-golden-block-audit.py --check

Without --check the JSON certificate is (re)written next to this script.
Every assertion is exact arithmetic: integers, rationals, polynomials over
Q, or polynomials over Q[r]/(r^2-5) with r = sqrt(5).
"""

from __future__ import annotations

import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "c1230-golden-block-audit.json"

BASE_C = (
    (0, 1, 1, 1, -1, -1),
    (1, 0, -1, -1, -1, -1),
    (1, -1, 0, 1, 1, -1),
    (1, -1, 1, 0, -1, 1),
    (-1, -1, 1, -1, 0, -1),
    (-1, -1, -1, 1, -1, 0),
)
BASE_TOTAL = (
    ((0, 1), (2, 3), (4, 5)),
    ((0, 2), (1, 4), (3, 5)),
    ((0, 3), (1, 5), (2, 4)),
    ((0, 4), (1, 3), (2, 5)),
    ((0, 5), (1, 2), (3, 4)),
)
TRIPLES = tuple(itertools.combinations(range(6), 3))
X = sp.symbols("x0:6")
R = sp.Symbol("r")  # r = sqrt(5)
PHI = (1 + R) / 2
PHI_INV = (R - 1) / 2


def phi_pow(n: int):
    return PHI**n if n >= 0 else PHI_INV ** (-n)


def red(expr):
    """Reduce a polynomial in r modulo r^2 - 5."""
    expr = sp.expand(expr)
    return sp.expand(sp.rem(sp.Poly(expr, R), sp.Poly(R**2 - 5, R)).as_expr())


def is_zero_q5(expr) -> bool:
    return red(expr) == 0


def conj(expr):
    return red(sp.expand(expr).subs(R, -R))


def parity(p) -> int:
    inv = sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))
    return -1 if inv % 2 else 1


def perm_matrix(p):
    m = sp.zeros(6)
    for i in range(6):
        m[p[i], i] = 1
    return m


def total_key(p):
    return tuple(
        sorted(
            tuple(sorted(tuple(sorted((p[i], p[j]))) for i, j in matching))
            for matching in BASE_TOTAL
        )
    )


def pfaffian(m):
    n = m.shape[0]
    if n == 0:
        return sp.Integer(1)
    total = sp.Integer(0)
    for j in range(1, n):
        if m[0, j] == 0:
            continue
        rest = [k for k in range(n) if k not in (0, j)]
        total += (-1) ** (j + 1) * m[0, j] * pfaffian(m.extract(rest, rest))
    return sp.expand(total)


def triangle(c, s):
    i, j, k = s
    return int(c[i, j] * c[j, k] * c[k, i])


def hodge_diagonal(c):
    """Diagonal of K = *wedge^3 C with the C704 Hodge convention."""
    out = []
    for s in TRIPLES:
        comp = tuple(i for i in range(6) if i not in s)
        sign = parity(comp + s)
        # (K)_{S,S} = sign(S^c,S) * (wedge^3 C)_{S^c,S}, as in C704
        out.append(int(sign * c.extract(list(comp), list(s)).det()))
    return out


def cubic(coeffs):
    return sp.expand(
        sum(a * X[i] * X[j] * X[k] for a, (i, j, k) in zip(coeffs, TRIPLES))
    )


def epsilon_of(c):
    """Return eps with Pf[D_x,C] = 4 eps sum t_S x_S, or fail."""
    om = sp.diag(*X) * c - c * sp.diag(*X)
    pf = pfaffian(om)
    tri = cubic([triangle(c, s) for s in TRIPLES])
    for eps in (1, -1):
        if sp.expand(pf - 4 * eps * tri) == 0:
            return eps, pf
    raise AssertionError("Pfaffian is not +-4 times the triangle cubic")


def build_family():
    reps = {}
    for p in itertools.permutations(range(6)):
        key = total_key(p)
        if key not in reps:
            pm = perm_matrix(p)
            reps[key] = parity(p) * pm * sp.Matrix(BASE_C) * pm.T
    keys = sorted(reps)
    family = []
    for key in keys:
        c = reps[key]
        eps, _ = epsilon_of(c)
        if eps == -1:  # switch vertex 0: det D = -1 flips the orientation
            d = sp.diag(-1, 1, 1, 1, 1, 1)
            c = d * c * d
        family.append(c)
    return keys, family


# ---------------------------------------------------------------- items


def check_orientation(family):
    """Gap 1: (K_T)_SS = 4 eps t_S with one sign eps; eps fixed by switching."""
    cstar = sp.zeros(6)
    for j in range(1, 6):
        cstar[0, j] = cstar[j, 0] = 1
    for i in range(1, 6):
        for j in range(1, 6):
            if i != j:
                cstar[i, j] = 1 if (i - j) % 5 in (1, 4) else -1
    assert cstar * cstar == 5 * sp.eye(6)
    eps_star, _ = epsilon_of(cstar)
    switched = sp.diag(-1, 1, 1, 1, 1, 1) * cstar * sp.diag(-1, 1, 1, 1, 1, 1)
    eps_switched, _ = epsilon_of(switched)
    rows = []
    for c in family:
        assert c * c == 5 * sp.eye(6)
        eps, pf = epsilon_of(c)
        diag = hodge_diagonal(c)
        tri = [triangle(c, s) for s in TRIPLES]
        assert sp.expand(pf - cubic(diag)) == 0  # matching expansion
        assert diag == [4 * eps * t for t in tri]
        # 3x3 blocks: |det C_{S,S^c}| = 4 and B B^T = 3I - t A
        for s in TRIPLES:
            comp = [i for i in range(6) if i not in s]
            b = c.extract(list(s), comp)
            a = c.extract(list(s), list(s))
            assert abs(b.det()) == 4
            assert b * b.T == 3 * sp.eye(3) - triangle(c, s) * a
        rows.append(eps)
    # coherence of the oriented cubics: g Z_T = sgn(g) Z_{gT}
    zs = [cubic([triangle(c, s) for s in TRIPLES]) for c in family]
    assert sp.expand(sum(zs)) == 0
    assert sp.expand(sum(z**3 for z in zs)) == 0
    return {
        "normalized_five_cycle_epsilon": eps_star,
        "after_one_vertex_switch_epsilon": eps_switched,
        "family_epsilons_after_orientation": rows,
        "family_matrices": [[list(map(int, c.row(i))) for i in range(6)] for c in family],
    }


def check_golden_block(family):
    """Item 2: field of definition of the cross-golden determinant."""
    dx = sp.diag(*X)
    per_t = []
    for t_index, c in enumerate(family):
        om = dx * c - c * dx
        z = pfaffian(om) / 4
        pp = (sp.eye(6) + c * R / 5) / 2
        pm = (sp.eye(6) - c * R / 5) / 2
        # projectors are idempotent and complementary over Q(sqrt5)
        assert all(is_zero_q5(e) for e in (pp * pp - pp))
        assert all(is_zero_q5(e) for e in (pp * pm))
        # the two diagonal blocks of the commutator vanish
        assert all(is_zero_q5(e) for e in (pp * om * pp))
        assert all(is_zero_q5(e) for e in (pm * om * pm))
        # cross block is 2 sqrt5 P_- D P_+
        assert all(is_zero_q5(e) for e in (pm * om * pp - 2 * R * pm * dx * pp))
        ratios = set()
        for s in TRIPLES:
            v = [pp[:, j] for j in s]
            w = [pm[:, j] for j in s]
            gp = sp.Matrix(3, 3, lambda i, j: red((v[i].T * v[j])[0]))
            gm = sp.Matrix(3, 3, lambda i, j: red((w[i].T * w[j])[0]))
            dp, dm = red(gp.det()), red(gm.det())
            ts = triangle(c, s)
            # det G_+ = (5 + t_S sqrt5)/100 and det G_- is its conjugate
            assert dm == conj(dp)
            assert is_zero_q5(dp - (5 + ts * R) / 100)
            # norm of det G_+ is 20/10^4, i.e. in 5 Q^{x2}: ratio is a square
            assert red(dp * dm) == sp.Rational(20, 10**4)
            # det G_- / det G_+ = phi^(-2 t_S)
            assert is_zero_q5(dm - phi_pow(-2 * ts) * dp)
            ratios.add(-2 * ts)
        # the determinant identity, in Galois-conjugate bases on S = {0,1,2}
        s = (0, 1, 2)
        v = [pp[:, j] for j in s]
        w = [pm[:, j] for j in s]
        vmat = sp.Matrix.hstack(*v, *w)
        det_v = red(vmat.det())
        nmat = sp.Matrix(3, 3, lambda i, j: red((w[i].T * dx * v[j])[0]))
        det_n = red(nmat.det())
        assert is_zero_q5(z * det_v - 10 * R * det_n)
        # det V^2 = det G_+ det G_-
        gp = sp.Matrix(3, 3, lambda i, j: red((v[i].T * v[j])[0]))
        gm = sp.Matrix(3, 3, lambda i, j: red((w[i].T * w[j])[0]))
        assert is_zero_q5(det_v**2 - gp.det() * gm.det())
        # equal-Gram rescaling: w_1 -> phi^{-k/2} w_1 makes det G_- = det G_+
        k = next(k for k in (2, -2) if is_zero_q5(gm.det() - phi_pow(k) * gp.det()))
        scale = phi_pow(-k // 2)
        w2 = [red(e) for e in (w[0] * scale)]
        w2 = [sp.Matrix(w2)] + w[1:]
        gm2 = sp.Matrix(3, 3, lambda i, j: red((w2[i].T * w2[j])[0]))
        assert is_zero_q5(gm2.det() - gp.det())
        v2mat = sp.Matrix.hstack(*v, *w2)
        dv2 = red(v2mat.det())
        sign = 1 if is_zero_q5(dv2 - red(gp.det())) else -1
        assert is_zero_q5(dv2 - sign * red(gp.det()))
        n2 = sp.Matrix(3, 3, lambda i, j: red((w2[i].T * dx * v[j])[0]))
        # operator matrix M of B_T: N = G_- M, so det M = det N / det G_-
        # Z = 10 sqrt5 det N / det V = sign * 10 sqrt5 det M
        assert is_zero_q5(z * dv2 - 10 * R * red(n2.det()))
        # compound grades: principal Pfaffians of V^T omega V
        gram_form = (vmat.T * om * vmat).applyfunc(red)
        for rr in range(4):
            for i_set in itertools.combinations(range(3), rr):
                for j_set in itertools.combinations(range(3), rr):
                    idx = list(i_set) + [3 + j for j in j_set]
                    sub = gram_form.extract(idx, idx)
                    minor = nmat.extract(list(j_set), list(i_set)).det() if rr else 1
                    val = red(pfaffian(sub))
                    target = red((2 * R) ** rr * minor)
                    assert is_zero_q5(val - target) or is_zero_q5(val + target)
        per_t.append(
            {
                "T_index": t_index,
                "galois_gram_ratio_exponents_of_phi": sorted(ratios),
                "equal_gram_orientation_sign": sign,
            }
        )
    # 5 + sqrt5 is not a square in Q(sqrt5): its norm 20 is not a rational square
    assert sp.sqrt(20).is_rational is False
    return {
        "identity": "Z_T * det[v|w] = 10*sqrt5 * det(w_i^T D_x v_j) for all six T",
        "gram_determinant": "det G_+(P_+ e_S) in {(5 +- t_S sqrt5)/100}, norm 20/10^4",
        "per_T": per_t,
    }


def check_chambers():
    """Item 1: six projective pole chambers; the two exterior intervals agree."""
    r = [Fraction(v) for v in (-3, -2, -1, 0, 1, 3)]
    s = sp.Symbol("s")
    endpoints = [None] + r + [None]
    rows = []
    quartics = []
    for k in range(7):
        lo, hi = endpoints[k], endpoints[k + 1]
        if lo is None:
            pair = (r[0], r[5])
            probe = r[0] - 1
        elif hi is None:
            pair = (r[0], r[5])
            probe = r[5] + 1
        else:
            pair = (lo, hi)
            probe = (lo + hi) / 2
        y = [1 / (ri - probe) for ri in r]
        a = r[y.index(min(y))]
        b = r[y.index(max(y))]
        assert {a, b} == set(pair)
        others = [ri for ri in r if ri not in pair]
        num = sp.expand(
            sp.cancel(
                (
                    2 / (s - pair[0])
                    + 2 / (s - pair[1])
                    - sum(1 / (s - sp.Rational(o)) for o in others)
                )
                * sp.prod([s - sp.Rational(ri) for ri in r])
            )
        )
        poly = sp.Poly(num, s)
        assert poly.degree() <= 4
        lead_s4 = 2 * pair[0] + 2 * pair[1] - sum(others)
        assert poly.coeff_monomial(s**4) == lead_s4
        lo_s = -sp.oo if lo is None else sp.Rational(lo)
        hi_s = sp.oo if hi is None else sp.Rational(hi)
        roots = sum(
            1 for root in sp.real_roots(poly) if lo_s < root < hi_s
        )
        quartics.append(tuple(poly.all_coeffs()))
        rows.append(
            {
                "interval": [str(lo), str(hi)],
                "extreme_pair": [str(pair[0]), str(pair[1])],
                "quartic": [str(cf) for cf in poly.all_coeffs()],
                "real_critical_points_in_interval": roots,
            }
        )
        # derivation of mu_{a,b}: normalized amplitude scale at the probe pole
        lam = Fraction(2) / (max(y) - min(y))
        mu = 8 * abs(probe - a) ** 2 * abs(probe - b) ** 2
        den = abs(b - a) ** 3
        for o in others:
            den *= abs(probe - o)
        rprod = 1
        for ri in r:
            rprod *= abs(ri - probe)
        # Z(lam*y + c) = lam^3 Z(y) and Z(y) = -Z(r)/prod(r_i - s)
        assert lam**3 / rprod == mu / den
    assert quartics[0] == quartics[6]
    assert len(set(quartics)) == 6
    return {
        "witness_path_points": [str(v) for v in r],
        "real_intervals": rows,
        "distinct_quartics": 6,
        "exterior_intervals_share_quartic": True,
    }


def check_twisted_hom(family):
    """Gap 3: Hom_{S6}(A_X, twisted module) is one-dimensional."""
    tri = [tuple(triangle(c, s) for s in TRIPLES) for c in family]
    tri_index = {t: i for i, t in enumerate(tri)}
    total_tw = Fraction(0)
    total_plain = Fraction(0)
    total_plain_sgn = Fraction(0)
    xs = sp.Matrix(X)
    alpha = [
        sp.Matrix(6, 6, lambda i, j: c[i, j] * (X[i] - X[j])) for c in family
    ]
    for g in itertools.permutations(range(6)):
        pg = perm_matrix(g)
        sg = parity(g)
        fix_x = sum(1 for i in range(6) if g[i] == i)
        chi_a = fix_x - 1
        chi_tw = 0
        fix_t = 0
        for t, c in enumerate(family):
            moved = sg * pg * c * pg.T
            key = tuple(triangle(moved, s) for s in TRIPLES)
            gt = tri_index[key]
            target = family[gt]
            d = [1] + [int(target[0, j] / moved[0, j]) for j in range(1, 6)]
            dm = sp.diag(*d)
            assert dm * moved * dm == target
            m = dm * pg
            # oriented family: every switching isometry has determinant one
            assert m.det() == 1
            # equivariance of the marked lift x -> alpha_{C_T}(x)
            gx = pg * xs
            sub = dict(zip(X, list(gx)))
            lhs = alpha[gt].subs(sub, simultaneous=True)
            rhs = sg * m * alpha[t] * m.T
            assert (lhs - rhs).expand() == sp.zeros(6)
            if gt == t:
                fix_t += 1
                tr1 = m.trace()
                tr2 = (m * m).trace()
                chi_tw += sg * (tr1 * tr1 - tr2) // 2
        chi_wedge = (fix_x**2 - sum(1 for i in range(6) if g[g[i]] == i)) // 2
        total_tw += chi_a * chi_tw
        total_plain += chi_a * chi_wedge * fix_t
        total_plain_sgn += chi_a * chi_wedge * fix_t * sg
    return {
        "dim_Hom_A_X_twisted": str(total_tw / 720),
        "dim_Hom_A_X_source_free": str(total_plain / 720),
        "dim_Hom_A_X_sgn_source_free": str(total_plain_sgn / 720),
    }


def check_primitivity(family):
    """Gap 4: the two kernel vectors are primitive on the centered slice."""
    slice_sub = {X[5]: -sum(X[:5])}
    zs = [cubic([triangle(c, s) for s in TRIPLES]).subs(slice_sub) for c in family]
    sq = [sp.expand(z**2) for z in zs]
    w_hat = [sp.expand(6 * q - sum(sq)) for q in sq]
    xs = list(X[:5]) + [-sum(X[:5])]
    q_vec = [sp.expand(6 * xi**2 - sum(xj**2 for xj in xs)) for xi in xs]
    g_q = sp.gcd_list(q_vec[:5])
    g_w = sp.gcd_list(w_hat[:5])
    assert g_q.is_number and g_w.is_number
    assert sp.expand(sum(w_hat)) == 0
    return {"gcd_q_first_five": str(g_q), "gcd_W_hat_first_five": str(g_w)}


def check_anomaly_clauses(family):
    """Gap 7: alternating e_5, the e_1/e_3 identity, and the inverse chart."""
    zs = [cubic([triangle(c, s) for s in TRIPLES]) for c in family]
    pt = dict(zip(X, range(6)))
    vals = [int(z.subs(pt)) for z in zs]
    e5 = sum(sp.prod(cmb) for cmb in itertools.combinations(vals, 5))
    vdm = sp.prod([j - i for i, j in itertools.combinations(range(6), 2)])
    assert e5 == 32 * vdm
    zz = sp.symbols("z0:6")
    el = [sum(sp.prod(cm) for cm in itertools.combinations(zz, k)) for k in range(7)]
    prod = sp.prod([zz[i] + zz[j] for i, j in itertools.combinations(range(6), 2)])
    basis = sp.groebner([el[1], el[3]], *zz, order="grevlex")
    assert basis.reduce(sp.expand(prod + el[5] ** 3))[1] == 0
    a, b, c = sp.symbols("a b c")
    u = [0, 1, 1, a, b, c]
    v = [1, 1, 0, 1, 1, 1]
    zc = []
    for fam_c in family:
        tot = 0
        for s in TRIPLES:
            mono = 1
            for idx in range(6):
                mono *= u[idx] if idx in s else v[idx]
            tot += triangle(fam_c, s) * mono
        zc.append(sp.expand(tot))
    beta = (zc[1] + zc[5]) / 2
    gamma = -(zc[3] + zc[4]) / 2
    delta = -(zc[2] + zc[3]) / 2
    eps = (zc[0] + zc[1]) / 2
    assert sp.expand(delta - eps - (a - b)) == 0
    assert sp.expand(delta * c - beta + c * (c - 1)) == 0
    assert sp.simplify((beta - gamma) / (delta - eps) - c) == 0
    return {
        "e5_scalar": 32,
        "prod_pair_sums_plus_e5_cubed_in_ideal_e1_e3": True,
        "chart_delta_minus_epsilon": "p3 - p4",
        "chart_delta_c_minus_beta": "-c(c-1)",
    }


def build():
    keys, family = build_family()
    return {
        "schema": "c1230-golden-block-audit/1",
        "orientation": check_orientation(family),
        "golden_block": check_golden_block(family),
        "chambers": check_chambers(),
        "twisted_hom": check_twisted_hom(family),
        "primitivity": check_primitivity(family),
        "anomaly_clauses": check_anomaly_clauses(family),
    }


def main() -> int:
    text = json.dumps(build(), indent=1, sort_keys=True) + "\n"
    if "--check" in sys.argv[1:]:
        if OUTPUT.read_text() != text:
            print("certificate mismatch")
            return 1
        print("c1230 golden-block audit: ok")
        return 0
    OUTPUT.write_text(text)
    print(f"wrote {OUTPUT.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
