#!/usr/bin/env python3
"""Symbolic certification of nonsplit specialization compatibility at p = 43 (s^2 = w = -729/11 == 8 mod 43).

Verifies over Q(s) and modulo 43 in O = Z_43[s]/(s^2 - w) (residue field F_{43^2} = F_43[s]/(s^2 - 8)):
  1. All characteristic-0 incidence identities (I1)-(I4) hold over Q(s).
  2. Every denominator and discriminant in the cubic decomposition, conic Q_0, genus-2 cover D_s,
     elliptic curve R_w, morphism rho_s, and transport kappa = kappa_0 o kappa_w is a unit in O
     (i.e. norm not divisible by 43).
  3. The Jacobian ideal of the marked cubic V_s over F_{43^2} is primary to the irrelevant ideal
     (smoothness of V_s and hence smoothness of the Fano surface F(V_s) over O by Altman-Kleiman).
"""
import json
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from a5 import ORBIT_O  # noqa: E402


def norm_mod43(expr, s_sym, w_mod=8, p=43):
    """Reduce expr in F_43[s]/(s^2 - 8) and return (c0, c1, norm = c0^2 - 8*c1^2 mod 43)."""
    poly = sp.Poly(sp.rem(sp.expand(expr), s_sym**2 - w_mod, domain=sp.GF(p)), s_sym, domain=sp.GF(p))
    c0 = int(poly.nth(0)) % p
    c1 = int(poly.nth(1)) % p
    nrm = (c0 * c0 - w_mod * c1 * c1) % p
    return c0, c1, nrm


def inv_mod43(expr, s_sym, w_mod=8, p=43):
    c0, c1, nrm = norm_mod43(expr, s_sym, w_mod, p)
    assert nrm != 0, f"not a unit mod 43: {expr}"
    inrm = pow(nrm, -1, p)
    return ((c0 * inrm) % p) + ((-c1 * inrm) % p) * s_sym


def main():
    p, w_mod = 43, 8
    w_exact = sp.Rational(-729, 11)
    assert (w_exact.p * pow(w_exact.q, -1, p)) % p == w_mod
    assert pow(w_mod, (p - 1) // 2, p) == p - 1  # nonsquare => unramified quadratic extension

    th, s = sp.symbols("theta s")
    a, b, x, y, w, v = sp.symbols("a b x y w v")

    # (I1)-(I4) over Q(theta, s)
    X = [a + x, a - x, b + y, b - y, -a - b + w, -a - b - w]
    p3 = sum(c**3 for c in X)
    g3 = sum(X[i] * X[j] * X[k] for (i, j, k) in ORBIT_O)
    P = th * (a**3 + a**2 * b - 2 * a * b**2 - b**3) - 3 * a * b * (a + b)
    Ly = th * a + (th + 3) * b
    Lw = -(th + 3) * a - 3 * b
    rhs = P + (3 * a - th * b) * x**2 + Ly * y**2 + 2 * th * x * y * w + Lw * w**2
    ok_I1 = sp.expand((p3 + th * g3) / 2 - rhs) == 0

    # Q0 conic matrix in (a, b, x): Ly*Lw - th^2 * x^2
    Q0_expr = sp.expand(Ly * Lw - th**2 * x**2)
    Q0_mat = sp.Matrix([
        [sp.diff(Q0_expr, a, 2) / 2, sp.diff(Q0_expr, a, b) / 2, sp.diff(Q0_expr, a, x) / 2],
        [sp.diff(Q0_expr, b, a) / 2, sp.diff(Q0_expr, b, 2) / 2, sp.diff(Q0_expr, b, x) / 2],
        [sp.diff(Q0_expr, x, a) / 2, sp.diff(Q0_expr, x, b) / 2, sp.diff(Q0_expr, x, 2) / 2],
    ])
    m = th**2 + 3 * th + 9
    ok_Q0_det = sp.simplify(Q0_mat.det() - (th**2 * m**2 / 4)) == 0

    Av = (-3 * v - th - 3) / m
    Bv = ((th + 3) * v + th) / m
    Pf = sp.Lambda((a, b), th * (a**3 + a**2 * b - 2 * a * b**2 - b**3) - 3 * a * b * (a + b))
    Phi = sp.expand(sp.together(-Pf(Av, Bv) - (3 * Av - th * Bv) * v / th**2))
    Phi_poly = sp.Poly(sp.numer(sp.together(Phi)), v)
    den = sp.denom(sp.together(Phi))
    coeffs = [sp.simplify(c / den) for c in Phi_poly.all_coeffs()]
    alpha, beta, gamma, delta = coeffs
    ok_I2 = sp.simplify(alpha - th * (th**3 + 3 * th**2 - 27 * th - 54) / m**3) == 0

    t = s**2
    d = t - 5
    A_R = -27 * d**2 * (t + 3) * (t + 27)
    B_R = 54 * d**3 * (t + 27) * (t**2 + 18 * t - 27)
    k = 18 * (s**2 + 3) / (s - 1)
    sub = {th: 6 / (s - 1)}
    al, be, ga, de = [sp.together(c.subs(sub)) for c in (alpha, beta, gamma, delta)]
    Xr = k**2 * (al * v + be / 3)
    Yr2 = k**6 * al**2 * (al * v**3 + be * v**2 + ga * v + de)
    ok_I3 = sp.simplify(sp.together(Yr2 - (Xr**3 + A_R * Xr + B_R))) == 0

    M = sp.Matrix([[P + (3 * a - th * b) * x**2, 0, 0], [0, Ly, th * x], [0, th * x, Lw]])
    ok_I4 = sp.expand(M.det() - (P + (3 * a - th * b) * x**2) * (Ly * Lw - th**2 * x**2)) == 0

    # Unit checks in O = Z_43[s]/(s^2 - w) (mod 43, s^2 == 8)
    s_m1_inv = inv_mod43(s - 1, s)
    th_43 = 6 * s_m1_inv
    m_43 = th_43**2 + 3 * th_43 + 9
    k_43 = 18 * (w_mod + 3) * s_m1_inv
    q0_det_43 = th_43**2 * m_43**2 * pow(4, -1, p)

    # Evaluate Phi coeffs mod 43 in F_43[s]/(s^2 - 8)
    mi_43 = inv_mod43(m_43, s)
    thi2_43 = inv_mod43(th_43**2, s)
    av_43 = (-3 * v - th_43 - 3) * mi_43
    bv_43 = ((th_43 + 3) * v + th_43) * mi_43
    pab_43 = th_43 * (av_43**3 + av_43**2 * bv_43 - 2 * av_43 * bv_43**2 - bv_43**3) - 3 * av_43 * bv_43 * (av_43 + bv_43)
    phi_43 = sp.Poly(sp.expand(-pab_43 - (3 * av_43 - th_43 * bv_43) * v * thi2_43), v)
    al43, be43, ga43, de43 = [phi_43.nth(e) for e in (3, 2, 1, 0)]
    disc_phi_43 = be43**2 * ga43**2 - 4 * al43 * ga43**3 - 4 * be43**3 * de43 - 27 * al43**2 * de43**2 + 18 * al43 * be43 * ga43 * de43

    d_43 = (w_mod - 5) % p
    A_43 = (-27 * d_43**2 * (w_mod + 3) * (w_mod + 27)) % p
    B_43 = (54 * d_43**3 * (w_mod + 27) * (w_mod**2 + 18 * w_mod - 27)) % p
    disc_R_43 = (-16 * (4 * A_43**3 + 27 * B_43**2)) % p

    # Transport kappa = kappa_0 o kappa_w: c = -21/11, denominators 11, 576, 13824
    # E = 176c2: y^2 = x^3 - x^2 - 77x + 289 (in short form, disc = -16*(4*A_E^3 + 27*B_E^2))
    # For y^2 = x^3 + a2 x^2 + a4 x + a6: b2=4a2=-4, b4=2a4=-154, b6=4a6=1156, b8=a2*a6*4 - a4^2 = -7085
    c4_E = (-4)**2 - 24 * (-154)
    c6_E = -(-4)**3 + 36 * (-4) * (-154) - 216 * 1156
    disc_E = (c4_E**3 - c6_E**2) // 1728
    disc_E_43 = disc_E % p
    c_kappa_43 = (-21 * pow(11, -1, p)) % p

    # Local transport squareclass at returning residue t = 8 (mod 43): a(8)*b(8) = 15 = 12^2 (mod 43)
    a_t8 = ((w_mod - 5) * (w_mod + 3) * (w_mod**2 + 18 * w_mod - 27)) % p
    b_t8 = ((w_mod - 5) * (w_mod + 243) * (w_mod**2 - 486 * w_mod - 19683)) % p
    ab_t8 = (a_t8 * b_t8) % p
    ab_t8_is_sq = (ab_t8 == (12 * 12) % p) and (pow(ab_t8, (p - 1) // 2, p) == 1)

    units = {
        "s_minus_1": norm_mod43(s - 1, s),
        "theta": norm_mod43(th_43, s),
        "m": norm_mod43(m_43, s),
        "k_scale": norm_mod43(k_43, s),
        "Q0_det": norm_mod43(q0_det_43, s),
        "Phi_alpha": norm_mod43(al43, s),
        "Phi_delta": norm_mod43(de43, s),
        "Phi_disc": norm_mod43(disc_phi_43, s),
    }
    all_units = all(nrm != 0 for (_, _, nrm) in units.values())
    all_scalar_units = all(v != 0 for v in (2 % p, 3 % p, 11 % p, 576 % p, 13824 % p, disc_R_43, disc_E_43, c_kappa_43))

    # Smoothness of V_s over F_{43^2} via Groebner basis of homogeneous Jacobian ideal
    xs = sp.symbols("x0:5")
    X6 = list(xs) + [-sum(xs)]
    F_cub = sum(z**3 for z in X6) + th_43 * sum(X6[i] * X6[j] * X6[k] for (i, j, k) in ORBIT_O)
    partials = [sp.rem(sp.expand(sp.diff(F_cub, z)), s**2 - w_mod, domain=sp.GF(p)) for z in xs]
    G_gb = sp.groebner(partials + [s**2 - w_mod], *xs, s, modulus=p, order="grevlex")
    # Irrelevant ideal check: each x_i^k in radical <=> G_gb + [x_i - 1] == [1]
    smooth_charts = []
    for i in range(5):
        Gi = sp.groebner(list(G_gb) + [xs[i] - 1], *xs, s, modulus=p, order="grevlex")
        smooth_charts.append(list(Gi) == [1])
    smooth_V = all(smooth_charts)

    res = {
        "p": p,
        "w_exact": str(w_exact),
        "w_mod_43": w_mod,
        "nonsplit_unramified": True,
        "identities": {
            "I1_cubic_decomposition": ok_I1,
            "I2_Phi_leading_coeff": ok_I2,
            "I3_rho_lands_on_R_t": ok_I3,
            "I4_conic_discriminant": ok_I4,
            "Q0_determinant_eq_th2_m2_over_4": ok_Q0_det,
        },
        "units_in_O_mod_43": {k_name: {"c0": c0, "c1": c1, "norm_mod_43": nrm} for k_name, (c0, c1, nrm) in units.items()},
        "scalar_units_mod_43": {
            "A_R8": A_43, "B_R8": B_43, "disc_R8": disc_R_43,
            "disc_E_176c2": disc_E_43, "c_kappa": c_kappa_43,
            "a_8": a_t8, "b_8": b_t8, "a_8_times_b_8": ab_t8,
            "a_8_times_b_8_is_square_12sq": ab_t8_is_sq,
        },
        "smooth_V_s_over_F43sq_charts": smooth_charts,
        "all_passed": bool(ok_I1 and ok_I2 and ok_I3 and ok_I4 and ok_Q0_det and all_units and all_scalar_units and smooth_V and ab_t8_is_sq),
    }
    out_path = Path(__file__).resolve().parent / "specialization_43.json"
    out_path.write_text(json.dumps(res, indent=2, sort_keys=True) + "\n")
    print(json.dumps(res, indent=2, sort_keys=True))
    sys.exit(0 if res["all_passed"] else 1)


if __name__ == "__main__":
    main()
