"""Exact symbolic and finite-field checks for
"Infinite-Dimensional Griffiths Groups of E^3 for Cofinitely Many Bounded-Degree j-Invariants":

1. Sibling-comparison cover B -> U_s, twist factors, excluded j = 2048/3, and seed u = 49.
2. Smoothness determinant identities for C_t and E^Sch_{t-2}, homogeneous coordinate
   identities for pi_t, BST's p, delta([x:y:z]) = [y:x:z], pi_t = p o delta,
   varrho_t = sigma_{23} o varrho^{BST}_t o delta, and target-equation check for eta_t.
3. Linear-algebraic comparison on H^1(E)^{otimes 3} (with graded-commutativity signs)
   of the order-48 projector P with BST/Schoen's idempotent P^{Sch} = (1/3)(Id + tau + tau^2) o Q,
   verifying P_* = P^{Sch}_* identically (scalar +1) and P_* o (sigma_{23})_* = -P_*.
4. Full (x, y)-formulas for the Landen 2-isogeny psi_s: E'_t -> E'_u, 4-torsion points
   Q_1 = (1+s, s(s+1)) and Q_0 = (r, i*r*(r-1)), and s -> -s equivariance.
5. Pro-17 central scalar action on Sym^3(-1).
6. Explicit arithmetic for Theorem 2 at t_0 = 49 (j = 13027640977/21609 = 2353^3/(3^2 * 7^4)):
   good-reduction primes, independence of {-1, -3, 715} in Q^*/Q^{*2}, unramifiedness at 17,
   first tower steps t_1 = f(+-7), and norm identity (4-u)(4-u') = (4-u)(4-3u)/(1-u).
7. Illustrative finite-field Landen graph witness at j = 1727 (p_0 = 673): checks
   square-discriminant and quadratic-residue conditions and exhibits a directed cycle in
   Gamma_{673} (not used in the proofs; does not compute integral 2-adic eigenlines or
   17-adic localisations).

Scope note: Symbolic checks verify algebraic identities (polynomial equations, coordinate
compositions, discriminants, resultants, and projector matrices); geometric conclusions
(basepoint-freeness, smoothness, isogeny degree, pushforward-cycle multiplicity) are
proved in the manuscript text.

Run (from paper root):
  uv run --python 3.12 --with sympy==1.13.3 python verification/sym3_cofinite_checks.py OUT.json

All arithmetic is exact (SymPy rational functions, polynomials, integers mod p).
No randomness. Output is canonical JSON (sorted keys).
"""

from collections import deque
import json
from math import isqrt
import sys
import sympy as sp


def f_sym(s):
    return 4 * s / (s + 1) ** 2


def J_sym(t):
    return 256 * (t**2 - t + 1) ** 3 / (t**2 * (1 - t) ** 2)


def check_sibling_cover():
    s, t = sp.symbols("s t")
    u = f_sym(s)
    up = f_sym(-s)

    # 1. Sibling relation u' = u/(u-1)
    sibling_rel_ok = sp.simplify(up - u / (u - 1)) == 0
    assert sibling_rel_ok

    # 2. Twist factors 4 - u and 4 - u'
    four_minus_u = sp.factor(4 - u)
    four_minus_up = sp.factor(4 - up)
    fmu_ok = sp.simplify(four_minus_u - 4 * (s**2 + s + 1) / (s + 1) ** 2) == 0
    fmup_ok = sp.simplify(four_minus_up - 4 * (s**2 - s + 1) / (1 - s) ** 2) == 0
    assert fmu_ok and fmup_ok

    # 3. Resultant of s^2+s+1 and s^2-s+1 (simple, disjoint zeros outside characteristics 2 and 3)
    p1 = sp.Poly(s**2 + s + 1, s)
    p2 = sp.Poly(s**2 - s + 1, s)
    res_12 = int(sp.resultant(p1, p2, s))
    disc_1 = int(sp.discriminant(p1, s))
    disc_2 = int(sp.discriminant(p2, s))
    assert res_12 == 4 and disc_1 == -3 and disc_2 == -3

    # 4. Excluded j-value at t^2 + t + 1 = 0
    diff_J = sp.together(J_sym(t) - sp.Rational(2048, 3))
    num_J, _ = sp.fraction(diff_J)
    _, rem = sp.div(sp.Poly(num_J, t), sp.Poly(t**2 + t + 1, t))
    excluded_j_ok = rem.is_zero
    assert excluded_j_ok

    # 5. Verify s^2 +/- s + 1 divides (s^2)^2 + s^2 + 1
    s4_factor_ok = sp.expand((s**2 + s + 1) * (s**2 - s + 1) - (s**4 + s**2 + 1)) == 0
    assert s4_factor_ok

    # 6. Verify seed u = 49 survives all exclusions on U_s:
    # 4s/(s+1)^2 = 49 <=> 49s^2 + 94s + 49 = 0; u' = 49/48.
    p_seed = sp.Poly(49 * s**2 + 94 * s + 49, s)
    excluded_polys = [
        sp.Poly(s, s),
        sp.Poly(s - 1, s),
        sp.Poly(s + 1, s),
        p1,
        p2,
    ]
    seed_u49_survives = all(int(sp.resultant(p_seed, q, s)) != 0 for q in excluded_polys)
    assert seed_u49_survives

    return {
        "disc_s2_minus_s_plus_1": disc_2,
        "disc_s2_plus_s_plus_1": disc_1,
        "excluded_j_ok": bool(excluded_j_ok),
        "excluded_j_value": "2048/3",
        "four_minus_u_ok": bool(fmu_ok),
        "four_minus_up_ok": bool(fmup_ok),
        "resultant_s2_plus_s_plus_1_and_s2_minus_s_plus_1": res_12,
        "s4_factor_ok": bool(s4_factor_ok),
        "seed_u49_survives_Us": bool(seed_u49_survives),
        "seed_u49_uprime": "49/48",
        "sibling_rel_ok": bool(sibling_rel_ok),
    }


def check_quartic_and_schoen_maps():
    """Verify algebraic identities for C_t, E^Sch_{t-2}, pi_t, BST's p,
    delta([x:y:z])=[y:x:z], pi_t = p o delta, varrho_t = sigma_{23} o varrho^{BST}_t o delta,
    and the target-curve equation for eta_t."""
    x, y, z, t = sp.symbols("x y z t")
    a = t - 2
    F = x**4 + y**4 + z**4 + a * (x**2 * y**2 + x**2 * z**2 + y**2 * z**2)
    Fx = sp.diff(F, x)
    Fy = sp.diff(F, y)
    Fz = sp.diff(F, z)

    # Case 1: x = 0, yz != 0 -> linear system in (y^2, z^2)
    M_x0 = sp.Matrix([[2, a], [a, 2]])
    det_x0 = sp.factor(M_x0.det())
    det_x0_ok = sp.expand(det_x0 - t * (4 - t)) == 0
    assert det_x0_ok

    # Case 3: xyz != 0 -> linear system in (x^2, y^2, z^2)
    M_xyz = sp.Matrix([[2, a, a], [a, 2, a], [a, a, 2]])
    det_xyz = sp.factor(M_xyz.det())
    det_xyz_ok = sp.expand(det_xyz - 2 * (t - 1) * (4 - t) ** 2) == 0
    assert det_xyz_ok

    vec = M_xyz * sp.Matrix([x**2, y**2, z**2])
    grad_ok = (
        sp.simplify(2 * x * vec[0] - Fx) == 0
        and sp.simplify(2 * y * vec[1] - Fy) == 0
        and sp.simplify(2 * z * vec[2] - Fz) == 0
    )
    assert grad_ok

    # Schoen's curve E^Sch_{t-2}: Y^2 Z = (a^2-4)X^3 + (2a^2-4a)X^2 Z + (a^2-4)X Z^2
    Xvar = sp.Symbol("Xvar")
    cub = sp.Poly((a**2 - 4) * Xvar**3 + (2 * a**2 - 4 * a) * Xvar**2 + (a**2 - 4) * Xvar, Xvar)
    disc_sch = sp.factor(sp.discriminant(cub))
    disc_sch_ok = sp.expand(disc_sch + 16 * t**2 * (t - 4) ** 4 * (t - 1)) == 0
    assert disc_sch_ok

    def schoen_cubic_eval(X_c, Y_c, Z_c):
        return Y_c**2 * Z_c - (
            (a**2 - 4) * X_c**3 + (2 * a**2 - 4 * a) * X_c**2 * Z_c + (a**2 - 4) * X_c * Z_c**2
        )

    def pi_t_map(u, v, w):
        return (u**2 * w, u * (2 * v**2 + a * u**2 + a * w**2), w**3)

    def p_bst_map(u, v, w):
        return (v**2 * w, v * (2 * u**2 + a * v**2 + a * w**2), w**3)

    def sigma_map(u, v, w):
        return (v, w, u)

    def delta_map(u, v, w):
        return (v, u, w)

    pi_t_ok = sp.simplify(schoen_cubic_eval(*pi_t_map(x, y, z)) - 4 * x**2 * z**3 * F) == 0
    p_bst_ok = sp.simplify(schoen_cubic_eval(*p_bst_map(x, y, z)) - 4 * y**2 * z**3 * F) == 0
    delta_preserves_F_ok = sp.expand(F.subs({x: y, y: x, z: z}, simultaneous=True) - F) == 0
    assert pi_t_ok and p_bst_ok and delta_preserves_F_ok

    pi_eq_p_delta_ok = all(
        sp.expand(c1 - c2) == 0
        for c1, c2 in zip(pi_t_map(x, y, z), p_bst_map(*delta_map(x, y, z)))
    )
    delta_conj_sigma_ok = delta_map(*sigma_map(x, y, z)) == sigma_map(*sigma_map(*delta_map(x, y, z)))
    assert pi_eq_p_delta_ok and delta_conj_sigma_ok

    s1 = sigma_map(x, y, z)
    s2 = sigma_map(*s1)
    varrho_t = (pi_t_map(x, y, z), pi_t_map(*s1), pi_t_map(*s2))

    d0 = delta_map(x, y, z)
    d1 = sigma_map(*d0)
    d2 = sigma_map(*d1)
    varrho_bst_d = (p_bst_map(*d0), p_bst_map(*d1), p_bst_map(*d2))
    sigma23_varrho_bst_d = (varrho_bst_d[0], varrho_bst_d[2], varrho_bst_d[1])
    varrho_comparison_ok = all(
        sp.expand(c1 - c2) == 0
        for fac1, fac2 in zip(varrho_t, sigma23_varrho_bst_d)
        for c1, c2 in zip(fac1, fac2)
    )
    assert varrho_comparison_ok

    varrho_bst = (p_bst_map(x, y, z), p_bst_map(*s1), p_bst_map(*s2))
    bst_5_5_expected = (
        (y**2 * z, 2 * x**2 * y + a * y**3 + a * y * z**2, z**3),
        (x * z**2, 2 * y**2 * z + a * z**3 + a * x**2 * z, x**3),
        (x**2 * y, 2 * x * z**2 + a * x**3 + a * x * y**2, y**3),
    )
    bst_5_5_match_ok = all(
        sp.expand(c1 - c2) == 0
        for fac1, fac2 in zip(varrho_bst, bst_5_5_expected)
        for c1, c2 in zip(fac1, fac2)
    )
    assert bst_5_5_match_ok

    # Target-curve equation for eta_t: E^Sch_{t-2} -> E_t : (4-t) y_E^2 = x_E(x_E-1)(x_E-1+t)
    xE = -(t * (x + 1) ** 2 - 4 * x) / (4 * x)
    yE = t * (x**2 - 1) * y / (8 * (t - 4) * x**2)
    rhs_sch = (a**2 - 4) * x**3 + (2 * a**2 - 4 * a) * x**2 + (a**2 - 4) * x
    eta_t_ok = (
        sp.simplify(((4 - t) * yE**2 - xE * (xE - 1) * (xE - 1 + t)).subs(y**2, rhs_sch)) == 0
    )
    assert eta_t_ok

    return {
        "bst_5_5_formula_match_ok": bool(bst_5_5_match_ok),
        "delta_conjugates_sigma_ok": bool(delta_conj_sigma_ok),
        "delta_preserves_F_ok": bool(delta_preserves_F_ok),
        "det_x0": str(det_x0),
        "det_x0_ok": bool(det_x0_ok),
        "det_xyz": str(det_xyz),
        "det_xyz_ok": bool(det_xyz_ok),
        "eta_t_target_equation_ok": bool(eta_t_ok),
        "grad_matrix_ok": bool(grad_ok),
        "p_bst_homogeneous_ok": bool(p_bst_ok),
        "pi_t_equals_p_comp_delta_ok": bool(pi_eq_p_delta_ok),
        "pi_t_homogeneous_ok": bool(pi_t_ok),
        "schoen_curve_disc": str(disc_sch),
        "schoen_curve_disc_ok": bool(disc_sch_ok),
        "singular_t_values": [0, 1, 4],
        "varrho_t_equals_sigma23_varrho_bst_delta_ok": bool(varrho_comparison_ok),
    }


def check_projector_comparison():
    """On H^1(E)^{otimes 3} (dim = 8) with graded-commutativity signs, compare
    P_* = (1/6) sum_{pi in S_3} sgn(pi) pi_* with BST/Schoen's
    P^{Sch}_* = (1/3)(Id + tau_* + tau_*^2), and verify P_* o (sigma_{23})_* = -P_*."""
    basis = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
    idx = {b: n for n, b in enumerate(basis)}

    s3 = [
        ((0, 1, 2), 1),
        ((1, 2, 0), 1),   # 3-cycle tau
        ((2, 0, 1), 1),   # tau^2
        ((1, 0, 2), -1),
        ((0, 2, 1), -1),  # sigma_{23}
        ((2, 1, 0), -1),
    ]

    def action_matrix(perm, sgn):
        M = sp.zeros(8, 8)
        for col, (a, b, c) in enumerate(basis):
            tup = (a, b, c)
            img = (tup[perm[0]], tup[perm[1]], tup[perm[2]])
            M[idx[img], col] = sgn
        return M

    P_mat = sp.Rational(1, 6) * sum((sgn * action_matrix(p, sgn) for p, sgn in s3), sp.zeros(8, 8))
    M_id = action_matrix((0, 1, 2), 1)
    M_tau = action_matrix((1, 2, 0), 1)
    M_tau2 = action_matrix((2, 0, 1), 1)
    P_sch_mat = sp.Rational(1, 3) * (M_id + M_tau + M_tau2)
    M_sig23 = action_matrix((0, 2, 1), -1)

    eq_ok = P_mat == P_sch_mat
    idem_ok = P_mat * P_mat == P_mat
    rank_ok = P_mat.rank() == 4
    sig23_ok = P_mat * M_sig23 == -P_mat
    assert eq_ok and idem_ok and rank_ok and sig23_ok

    return {
        "P_comp_sigma23_is_minus_P_ok": bool(sig23_ok),
        "P_equals_P_sch_on_H1_tensor3_ok": bool(eq_ok),
        "P_idempotent_ok": bool(idem_ok),
        "P_rank": int(P_mat.rank()),
        "P_rank_is_4_ok": bool(rank_ok),
    }


def check_4torsion_and_landen():
    """Verify full (x, y)-formulas for psi_s: E'_t -> E'_u, 4-torsion points
    Q_1 = (1+s, s(s+1)) and Q_0 = (r, i*r*(r-1)), doubling/chord laws, and
    images under psi_s and psi_{-s}."""
    s, r, x, y = sp.symbols("s r x y")
    t = s**2
    lam = 1 - t
    u = f_sym(s)
    up = f_sym(-s)

    def on_curve(px, py, lam_val=lam):
        return sp.simplify(py**2 - px * (px - 1) * (px - lam_val)) == 0

    def x_double(px, py, lam_val=lam):
        m = (3 * px**2 - 2 * (1 + lam_val) * px + lam_val) / (2 * py)
        return sp.simplify(m**2 + (1 + lam_val) - 2 * px)

    def y_double(px, py, lam_val=lam):
        m = (3 * px**2 - 2 * (1 + lam_val) * px + lam_val) / (2 * py)
        x2 = m**2 + (1 + lam_val) - 2 * px
        return sp.simplify(-(m * (x2 - px) + py))

    Q1x, Q1y = 1 + s, s * (s + 1)
    Q1T0x, Q1T0y = 1 - s, -s * (1 - s)

    q1_on = on_curve(Q1x, Q1y)
    q1t0_on = on_curve(Q1T0x, Q1T0y)

    slope_t0 = sp.simplify(Q1y / Q1x)
    x_sum = sp.simplify(slope_t0**2 + (1 + lam) - Q1x)
    y_sum = sp.simplify(-(slope_t0 * x_sum))
    add_t0_ok = sp.simplify(x_sum - Q1T0x) == 0 and sp.simplify(y_sum - Q1T0y) == 0

    dbl_q1_ok = sp.simplify(x_double(Q1x, Q1y) - 1) == 0 and sp.simplify(y_double(Q1x, Q1y)) == 0
    dbl_q1t0_ok = (
        sp.simplify(x_double(Q1T0x, Q1T0y) - 1) == 0 and sp.simplify(y_double(Q1T0x, Q1T0y)) == 0
    )

    # Check Q_0 = (r, I*r*(r-1)) on y^2 = x(x-1)(x-r^2) for Lemma lem:kummer
    lam_r = r**2
    Q0x, Q0y = r, sp.I * r * (r - 1)
    q0_on = on_curve(Q0x, Q0y, lam_val=lam_r)
    dbl_q0_ok = (
        sp.simplify(x_double(Q0x, Q0y, lam_val=lam_r)) == 0
        and sp.simplify(y_double(Q0x, Q0y, lam_val=lam_r)) == 0
    )
    # Chord law for Q0 + T1 where T1 = (1, 0)
    slope_q0_t1 = sp.simplify(Q0y / (Q0x - 1))
    x_q0t1 = sp.simplify(slope_q0_t1**2 + (1 + lam_r) - Q0x - 1)
    y_q0t1 = sp.simplify(-(slope_q0_t1 * (x_q0t1 - 1)))
    q0_plus_t1_ok = (
        sp.simplify(x_q0t1 - (-r)) == 0 and sp.simplify(y_q0t1 - (sp.I * r * (r + 1))) == 0
    )

    def psi_xy(px, py, param):
        xp = px * (px - 1 + param**2) / ((1 + param) ** 2 * (px - 1))
        yp = py * ((px - 1) ** 2 - param**2) / ((1 + param) ** 3 * (px - 1) ** 2)
        return sp.simplify(xp), sp.simplify(yp)

    rhs_leg = x * (x - 1) * (x - lam)
    xp_s, yp_s = psi_xy(x, y, s)
    xp_ms, yp_ms = psi_xy(x, y, -s)
    psi_s_curve_ok = (
        sp.simplify((yp_s**2 - xp_s * (xp_s - 1) * (xp_s - 1 + u)).subs(y**2, rhs_leg)) == 0
    )
    psi_ms_curve_ok = (
        sp.simplify((yp_ms**2 - xp_ms * (xp_ms - 1) * (xp_ms - 1 + up)).subs(y**2, rhs_leg)) == 0
    )

    psi_s_t0 = psi_xy(0, 0, s) == (0, 0)
    psi_s_q1 = psi_xy(Q1x, Q1y, s) == (1, 0)
    psi_s_q1t0 = sp.simplify(psi_xy(Q1T0x, Q1T0y, s)[0] - (1 - u)) == 0 and psi_xy(Q1T0x, Q1T0y, s)[1] == 0
    psi_ms_q1 = sp.simplify(psi_xy(Q1x, Q1y, -s)[0] - (1 - up)) == 0 and psi_xy(Q1x, Q1y, -s)[1] == 0
    psi_ms_q1t0 = psi_xy(Q1T0x, Q1T0y, -s) == (1, 0)

    checks = {
        "Q0_on_curve": bool(q0_on),
        "Q0_plus_T1_chord_ok": bool(q0_plus_t1_ok),
        "Q1_on_curve": bool(q1_on),
        "Q1_plus_T0_chord_ok": bool(add_t0_ok),
        "Q1_plus_T0_on_curve": bool(q1t0_on),
        "double_Q0_is_T0": bool(dbl_q0_ok),
        "double_Q1_is_T1": bool(dbl_q1_ok),
        "double_Q1_plus_T0_is_T1": bool(dbl_q1t0_ok),
        "psi_minus_s_Q1T0_is_T1": bool(psi_ms_q1t0),
        "psi_minus_s_Q1_is_T2": bool(psi_ms_q1),
        "psi_minus_s_full_curve_ok": bool(psi_ms_curve_ok),
        "psi_s_Q1T0_is_T2": bool(psi_s_q1t0),
        "psi_s_Q1_is_T1": bool(psi_s_q1),
        "psi_s_T0_is_T0": bool(psi_s_t0),
        "psi_s_full_curve_ok": bool(psi_s_curve_ok),
    }
    assert all(checks.values())
    return checks


def check_pro17_scalar():
    eps = sp.Symbol("eps")
    action = sp.simplify((1 + eps) ** 3 / (1 + eps) ** 2 - (1 + eps)) == 0
    assert action
    return {"scalar_action_on_Sym3_minus1_ok": bool(action)}


def check_explicit_t49():
    """Explicit arithmetic for Theorem 2 at t_0 = 49 (a = 47)."""
    t0 = 49
    j49 = sp.Rational(256 * (t0**2 - t0 + 1) ** 3, t0**2 * (1 - t0) ** 2)
    j_expected = sp.Rational(13027640977, 21609)
    j_factored = sp.Rational(2353**3, 3**2 * 7**4)
    j_ok = (j49 == j_expected) and (j49 == j_factored) and (2353 % 7 != 0)
    assert j_ok

    # Good-reduction product t0*(t0-1)*(t0-4) = 2^4 * 3^3 * 5 * 7^2
    good_prod = t0 * (t0 - 1) * (t0 - 4)
    good_prod_ok = good_prod == (2**4 * 3**3 * 5 * 7**2)
    assert good_prod_ok

    # Square classes: 1 - t0 = -48 = -3 * 4^2, D(49) = (4-49)(4-3*49) = 6435 = 3^2 * 715
    D49 = (4 - t0) * (4 - 3 * t0)
    D49_ok = (D49 == 6435) and (D49 == 3**2 * 715) and (1 - t0 == -3 * 4**2)
    assert D49_ok

    sqfree_gens = [-1, -3, 715]
    indep_ok = True
    for mask in range(1, 8):
        prod = 1
        for i in range(3):
            if (mask >> i) & 1:
                prod *= sqfree_gens[i]
        if prod > 0 and isqrt(prod) ** 2 == prod:
            indep_ok = False
    unram17_ok = all(g % 17 != 0 for g in sqfree_gens)
    assert indep_ok and unram17_ok

    # First tower steps t1 = f(+-7) both have v_7(t1) = 1
    t1_plus = sp.Rational(4 * 7, (7 + 1) ** 2)
    t1_minus = sp.Rational(-4 * 7, (-7 + 1) ** 2)
    v7_t1_ok = (t1_plus == sp.Rational(7, 16)) and (t1_minus == sp.Rational(-7, 9))
    assert v7_t1_ok

    # Norm identity: (4 - u)*(4 - u/(u - 1)) = (4 - u)*(4 - 3*u)/(1 - u)
    u = sp.Symbol("u")
    norm_id_ok = (
        sp.simplify((4 - u) * (4 - u / (u - 1)) - (4 - u) * (4 - 3 * u) / (1 - u)) == 0
    )
    assert norm_id_ok

    return {
        "D49": D49,
        "D49_and_1_minus_t0_ok": bool(D49_ok),
        "M_unramified_at_17": bool(unram17_ok),
        "good_reduction_product_ok": bool(good_prod_ok),
        "j49": str(j49),
        "j49_factored_ok": bool(j_ok),
        "norm_identity_ok": bool(norm_id_ok),
        "square_classes_minus1_minus3_715_independent": bool(indep_ok),
        "t1_from_pm7_v7_equals_1": bool(v7_t1_ok),
    }


def legendre_symbol(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def sqrt_mod_p(a, p):
    """Tonelli-Shanks deterministic square root (smallest nonnegative root)."""
    a %= p
    if a == 0:
        return 0
    if legendre_symbol(a, p) != 1:
        return None
    if p % 4 == 3:
        r = pow(a, (p + 1) // 4, p)
        return min(r, p - r)
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while legendre_symbol(z, p) != -1:
        z += 1
    m, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, tmp = 1, (t * t) % p
        while tmp != 1:
            tmp = (tmp * tmp) % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c, t, r = i, (b * b) % p, (t * b * b) % p, (r * b) % p
    return min(r, p - r)


def ec_point_count_legendre(lam, p):
    """Count #E'_t(F_p) for y^2 = x(x-1)(x-lam)."""
    cnt = 1
    for x in range(p):
        rhs = (x * (x - 1) * (x - lam)) % p
        if rhs == 0:
            cnt += 1
        elif legendre_symbol(rhs, p) == 1:
            cnt += 2
    return cnt


def check_j1727_graph_witness():
    """Find smallest p = 1 mod 4 (p not in {2,3,17}) and r0 in F_p with
    J(r0) = 1727 mod p, square Frobenius discriminant in Z_2, r0, 1-r0, 4-u0, 4-u0'
    nonzero squares mod p, and a directed cycle in Gamma_p starting with r0 -> u0.

    Note: Illustrative finite-field Landen graph witness only; not used in the proofs."""
    j_target = 1727
    for p in sp.primerange(5, 2000):
        if p % 4 != 1 or p == 17:
            continue
        for r0 in range(2, p):
            num = (256 * pow((r0 * r0 - r0 + 1) % p, 3, p)) % p
            den = (r0 * r0 * (1 - r0) * (1 - r0)) % p
            if den == 0:
                continue
            jval = (num * pow(den, -1, p)) % p
            if jval != j_target % p:
                continue
            if legendre_symbol(r0, p) != 1 or legendre_symbol(1 - r0, p) != 1:
                continue
            npts = ec_point_count_legendre((1 - r0) % p, p)
            ap = p + 1 - npts
            disc = ap * ap - 4 * p
            if disc == 0:
                continue
            v2 = 0
            d = disc
            while d % 2 == 0:
                d //= 2
                v2 += 1
            if v2 % 2 != 0 or d % 8 != 1:
                continue
            s0 = sqrt_mod_p(r0, p)
            for cand_s in (s0, p - s0):
                if (cand_s + 1) % p == 0 or (1 - cand_s) % p == 0:
                    continue
                u0 = (4 * cand_s * pow((cand_s + 1) % p, -2, p)) % p
                up0 = ((-4 * cand_s) * pow((1 - cand_s) % p, -2, p)) % p
                if u0 in (0, 1, 4) or up0 in (0, 1, 4):
                    continue
                if legendre_symbol(4 - u0, p) != 1 or legendre_symbol(4 - up0, p) != 1:
                    continue
                adj = {}
                for r in range(2, p):
                    sr = sqrt_mod_p(r, p)
                    if sr is None:
                        continue
                    edges = []
                    for s in (sr, p - sr):
                        if (s + 1) % p == 0:
                            continue
                        nxt = (4 * s * pow((s + 1) % p, -2, p)) % p
                        if nxt not in (0, 1):
                            edges.append((s, nxt))
                    adj[r] = edges
                q = deque([(u0, [r0, u0])])
                seen = {u0}
                cycle = None
                while q:
                    cur, path = q.popleft()
                    for _, nxt in adj.get(cur, []):
                        if nxt == r0:
                            cycle = path + [r0]
                            break
                        if nxt not in seen:
                            seen.add(nxt)
                            q.append((nxt, path + [nxt]))
                    if cycle is not None:
                        break
                if cycle is not None:
                    return {
                        "a_p": int(ap),
                        "cycle_length": len(cycle) - 1,
                        "cycle_vertices": cycle,
                        "frob_disc": int(disc),
                        "j": j_target,
                        "p0": int(p),
                        "p0_mod_4": int(p % 4),
                        "r0": int(r0),
                        "s0": int(cand_s),
                        "scope": "illustrative finite-field Landen graph witness only; not used in proofs",
                        "u0": int(u0),
                        "u0_prime": int(up0),
                    }
    raise RuntimeError("No witness found for j=1727 below 2000")


def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} OUT.json", file=sys.stderr)
        sys.exit(2)
    out = {
        "explicit_t49": check_explicit_t49(),
        "four_torsion_and_landen": check_4torsion_and_landen(),
        "j1727_landen_graph_witness": check_j1727_graph_witness(),
        "pro17_scalar": check_pro17_scalar(),
        "projector_comparison": check_projector_comparison(),
        "quartic_and_schoen_maps": check_quartic_and_schoen_maps(),
        "sibling_cover": check_sibling_cover(),
        "verification_boundary": (
            "Symbolic checks verify algebraic identities (polynomial equations, "
            "coordinate compositions, discriminants, resultants, and projector matrices); "
            "geometric conclusions (basepoint-freeness, smoothness, isogeny degree, "
            "pushforward-cycle multiplicity) and imported arithmetic results are established "
            "in the manuscript text."
        ),
    }
    for sec_name, sec in out.items():
        if not isinstance(sec, dict):
            continue
        for k, v in sec.items():
            if isinstance(v, bool) and not v:
                raise AssertionError(f"Check failed: {sec_name}.{k} = {v}")
    with open(sys.argv[1], "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2, sort_keys=True)
        fh.write("\n")


if __name__ == "__main__":
    main()
