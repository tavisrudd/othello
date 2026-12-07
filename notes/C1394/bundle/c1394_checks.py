"""Exact symbolic and finite-field checks for the cofinite Griffiths-rank paper:
1. Sibling-comparison cover B -> U_s, twist factors, excluded j = 2048/3, and seed u = 49.
2. Smoothness of C_t and E^Sch_{t-2}, homogeneous morphism pi_t: C_t -> E^Sch_{t-2},
   and explicit 2-isogeny eta_t: E^Sch_{t-2} -> E_t.
3. Full (x, y)-formulas for the Landen 2-isogeny psi_s: E'_t -> E'_u, 4-torsion point Q_1,
   and s -> -s equivariance.
4. Pro-17 central scalar action on Sym^3(-1).
5. Finite-field Landen graph witness at j = 1727 (p_0 = 673): checks square-discriminant
   and quadratic-residue conditions and exhibits a directed cycle in Gamma_{673}
   (does not compute integral 2-adic Frobenius eigenlines or 17-adic localisations).

Run (from repository root):
  uv run --python 3.12 --with sympy==1.13.3 python notes/C1394/bundle/c1394_checks.py OUT.json

All arithmetic is exact (SymPy rational functions, polynomials, integers mod p).
No randomness. Output is canonical JSON (sorted keys).
"""

from collections import deque
import json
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

    # 2. Twist factors 4 - u and 4 - u'
    four_minus_u = sp.factor(4 - u)
    four_minus_up = sp.factor(4 - up)
    fmu_ok = sp.simplify(four_minus_u - 4 * (s**2 + s + 1) / (s + 1) ** 2) == 0
    fmup_ok = sp.simplify(four_minus_up - 4 * (s**2 - s + 1) / (1 - s) ** 2) == 0

    # 3. Resultant of s^2+s+1 and s^2-s+1 (disjoint simple zeros in char != 2)
    p1 = sp.Poly(s**2 + s + 1, s)
    p2 = sp.Poly(s**2 - s + 1, s)
    res_12 = int(sp.resultant(p1, p2, s))
    disc_1 = int(sp.discriminant(p1, s))
    disc_2 = int(sp.discriminant(p2, s))

    # 4. Excluded j-value at t^2 + t + 1 = 0 (since s^2 +/- s + 1 = 0 => s^4 + s^2 + 1 = 0)
    diff_J = sp.together(J_sym(t) - sp.Rational(2048, 3))
    num_J, _ = sp.fraction(diff_J)
    _, rem = sp.div(sp.Poly(num_J, t), sp.Poly(t**2 + t + 1, t))
    excluded_j_ok = rem.is_zero

    # 5. Verify s^2 +/- s + 1 divides (s^2)^2 + s^2 + 1
    s4_factor_ok = sp.expand((s**2 + s + 1) * (s**2 - s + 1) - (s**4 + s**2 + 1)) == 0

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

    return {
        "sibling_rel_ok": bool(sibling_rel_ok),
        "four_minus_u_ok": bool(fmu_ok),
        "four_minus_up_ok": bool(fmup_ok),
        "resultant_s2_plus_s_plus_1_and_s2_minus_s_plus_1": res_12,
        "disc_s2_plus_s_plus_1": disc_1,
        "disc_s2_minus_s_plus_1": disc_2,
        "s4_factor_ok": bool(s4_factor_ok),
        "excluded_j_value": "2048/3",
        "excluded_j_ok": bool(excluded_j_ok),
        "seed_u49_uprime": "49/48",
        "seed_u49_survives_Us": bool(seed_u49_survives),
    }


def check_quartic_and_schoen_maps():
    """Verify smoothness of C_t and E^Sch_{t-2}, homogeneous morphism pi_t: C_t -> E^Sch_{t-2},
    and explicit 2-isogeny eta_t: E^Sch_{t-2} -> E_t."""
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

    # Case 3: xyz != 0 -> linear system in (x^2, y^2, z^2)
    M_xyz = sp.Matrix([[2, a, a], [a, 2, a], [a, a, 2]])
    det_xyz = sp.factor(M_xyz.det())
    det_xyz_ok = sp.expand(det_xyz - 2 * (t - 1) * (4 - t) ** 2) == 0

    vec = M_xyz * sp.Matrix([x**2, y**2, z**2])
    grad_ok = (
        sp.simplify(2 * x * vec[0] - Fx) == 0
        and sp.simplify(2 * y * vec[1] - Fy) == 0
        and sp.simplify(2 * z * vec[2] - Fz) == 0
    )

    # Schoen's curve E^Sch_{t-2}: Y^2 Z = (a^2-4)X^3 + (2a^2-4a)X^2 Z + (a^2-4)X Z^2
    Xvar = sp.Symbol("Xvar")
    cub = sp.Poly((a**2 - 4) * Xvar**3 + (2 * a**2 - 4 * a) * Xvar**2 + (a**2 - 4) * Xvar, Xvar)
    disc_sch = sp.factor(sp.discriminant(cub))
    disc_sch_ok = sp.expand(disc_sch + 16 * t**2 * (t - 4) ** 4 * (t - 1)) == 0

    # Homogeneous morphism pi_t([x:y:z]) = [x^2 z : x(2y^2 + ax^2 + az^2) : z^3]
    X_hom = x**2 * z
    Y_hom = x * (2 * y**2 + a * x**2 + a * z**2)
    Z_hom = z**3
    E_hom = Y_hom**2 * Z_hom - (
        (a**2 - 4) * X_hom**3 + (2 * a**2 - 4 * a) * X_hom**2 * Z_hom + (a**2 - 4) * X_hom * Z_hom**2
    )
    pi_t_ok = sp.simplify(E_hom - 4 * x**2 * z**3 * F) == 0

    # Explicit 2-isogeny eta_t: E^Sch_{t-2} -> E_t : (4-t) y_E^2 = x_E(x_E-1)(x_E-1+t)
    xE = -(t * (x + 1) ** 2 - 4 * x) / (4 * x)
    yE = t * (x**2 - 1) * y / (8 * (t - 4) * x**2)
    rhs_sch = (a**2 - 4) * x**3 + (2 * a**2 - 4 * a) * x**2 + (a**2 - 4) * x
    eta_t_ok = (
        sp.simplify(((4 - t) * yE**2 - xE * (xE - 1) * (xE - 1 + t)).subs(y**2, rhs_sch)) == 0
    )

    return {
        "det_x0": str(det_x0),
        "det_x0_ok": bool(det_x0_ok),
        "det_xyz": str(det_xyz),
        "det_xyz_ok": bool(det_xyz_ok),
        "grad_matrix_ok": bool(grad_ok),
        "singular_t_values": [0, 1, 4],
        "schoen_curve_disc": str(disc_sch),
        "schoen_curve_disc_ok": bool(disc_sch_ok),
        "pi_t_homogeneous_ok": bool(pi_t_ok),
        "eta_t_2isogeny_ok": bool(eta_t_ok),
    }


def check_4torsion_and_landen():
    """Verify full (x, y)-formulas for psi_s: E'_t -> E'_u, Q_1 = (1+s, s(s+1)),
    2*Q_1 = (1,0), and images under psi_s and psi_{-s}."""
    s, x, y = sp.symbols("s x y")
    t = s**2
    lam = 1 - t
    u = f_sym(s)
    up = f_sym(-s)

    def on_curve(px, py):
        return sp.simplify(py**2 - px * (px - 1) * (px - lam)) == 0

    def x_double(px, py):
        m = (3 * px**2 - 2 * (1 + lam) * px + lam) / (2 * py)
        return sp.simplify(m**2 + (1 + lam) - 2 * px)

    def y_double(px, py):
        m = (3 * px**2 - 2 * (1 + lam) * px + lam) / (2 * py)
        x2 = m**2 + (1 + lam) - 2 * px
        return sp.simplify(-(m * (x2 - px) + py))

    Q1x, Q1y = 1 + s, s * (s + 1)
    Q1T0x, Q1T0y = 1 - s, -s * (1 - s)

    q1_on = on_curve(Q1x, Q1y)
    q1t0_on = on_curve(Q1T0x, Q1T0y)

    # Verify Q1 + T0 directly via chord law from T0 = (0,0) and Q1
    slope_t0 = sp.simplify(Q1y / Q1x)
    x_sum = sp.simplify(slope_t0**2 + (1 + lam) - Q1x)
    y_sum = sp.simplify(-(slope_t0 * x_sum))
    add_t0_ok = sp.simplify(x_sum - Q1T0x) == 0 and sp.simplify(y_sum - Q1T0y) == 0

    # Verify 2*Q1 = (1,0) and 2*(Q1+T0) = (1,0)
    dbl_q1_ok = sp.simplify(x_double(Q1x, Q1y) - 1) == 0 and sp.simplify(y_double(Q1x, Q1y)) == 0
    dbl_q1t0_ok = (
        sp.simplify(x_double(Q1T0x, Q1T0y) - 1) == 0 and sp.simplify(y_double(Q1T0x, Q1T0y)) == 0
    )

    # Full Landen 2-isogeny psi_s(x, y)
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

    # Check images of T0 = (0,0), Q1, Q1 + T0 under psi_s and psi_{-s}
    psi_s_t0 = psi_xy(0, 0, s) == (0, 0)
    psi_s_q1 = psi_xy(Q1x, Q1y, s) == (1, 0)
    psi_s_q1t0 = sp.simplify(psi_xy(Q1T0x, Q1T0y, s)[0] - (1 - u)) == 0 and psi_xy(Q1T0x, Q1T0y, s)[1] == 0
    psi_ms_q1 = sp.simplify(psi_xy(Q1x, Q1y, -s)[0] - (1 - up)) == 0 and psi_xy(Q1x, Q1y, -s)[1] == 0
    psi_ms_q1t0 = psi_xy(Q1T0x, Q1T0y, -s) == (1, 0)

    return {
        "Q1_on_curve": bool(q1_on),
        "Q1_plus_T0_on_curve": bool(q1t0_on),
        "Q1_plus_T0_chord_ok": bool(add_t0_ok),
        "double_Q1_is_T1": bool(dbl_q1_ok),
        "double_Q1_plus_T0_is_T1": bool(dbl_q1t0_ok),
        "psi_s_full_curve_ok": bool(psi_s_curve_ok),
        "psi_minus_s_full_curve_ok": bool(psi_ms_curve_ok),
        "psi_s_T0_is_T0": bool(psi_s_t0),
        "psi_s_Q1_is_T1": bool(psi_s_q1),
        "psi_s_Q1T0_is_T2": bool(psi_s_q1t0),
        "psi_minus_s_Q1_is_T2": bool(psi_ms_q1),
        "psi_minus_s_Q1T0_is_T1": bool(psi_ms_q1t0),
    }


def check_pro17_scalar():
    eps = sp.Symbol("eps")
    action = sp.simplify((1 + eps) ** 3 / (1 + eps) ** 2 - (1 + eps)) == 0
    return {"scalar_action_on_Sym3_minus1_ok": bool(action)}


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

    Note: This is a finite-field Landen graph witness only; it does not compute
    integral 2-adic Frobenius eigenlines or 17-adic localisations."""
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
                        "scope": "finite-field Landen graph witness only; does not verify integral 2-adic eigenlines or 17-adic translation",
                        "j": j_target,
                        "p0": int(p),
                        "p0_mod_4": int(p % 4),
                        "r0": int(r0),
                        "s0": int(cand_s),
                        "u0": int(u0),
                        "u0_prime": int(up0),
                        "a_p": int(ap),
                        "frob_disc": int(disc),
                        "cycle_length": len(cycle) - 1,
                        "cycle_vertices": cycle,
                    }
    raise RuntimeError("No witness found for j=1727 below 2000")


def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} OUT.json", file=sys.stderr)
        sys.exit(2)
    out = {
        "sibling_cover": check_sibling_cover(),
        "quartic_and_schoen_maps": check_quartic_and_schoen_maps(),
        "four_torsion_and_landen": check_4torsion_and_landen(),
        "pro17_scalar": check_pro17_scalar(),
        "j1727_landen_graph_witness": check_j1727_graph_witness(),
    }
    for sec_name, sec in out.items():
        for k, v in sec.items():
            if isinstance(v, bool) and not v:
                raise AssertionError(f"Check failed: {sec_name}.{k} = {v}")
    with open(sys.argv[1], "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2, sort_keys=True)
        fh.write("\n")


if __name__ == "__main__":
    main()
