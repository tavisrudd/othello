"""C1394 exact checks: sibling-comparison cover B -> U_s, smoothness of C_t,
4-torsion point Q_1 and Landen isogeny equivariance, pro-17 scalar action,
and finite-field periodic return on a j = 1728 - v^2 example (j = 1727).

Run (from ~/src/othello):
  uv run --python 3.12 --with sympy==1.13.3 python notes/C1394/bundle/c1394_checks.py OUT.json

All arithmetic is exact (SymPy rational functions, polynomials, integers mod p).
No randomness. Output is canonical JSON (sorted keys).
"""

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
    # Check J(t) - 2048/3 has numerator divisible by t^2 + t + 1.
    diff_J = sp.together(J_sym(t) - sp.Rational(2048, 3))
    num_J, den_J = sp.fraction(diff_J)
    quo, rem = sp.div(sp.Poly(num_J, t), sp.Poly(t**2 + t + 1, t))
    excluded_j_ok = rem.is_zero

    # Also verify s^2 +/- s + 1 divides (s^2)^2 + s^2 + 1
    s4_factor_ok = sp.expand((s**2 + s + 1) * (s**2 - s + 1) - (s**4 + s**2 + 1)) == 0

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
    }


def check_quartic_smoothness():
    """Verify smoothness locus of C_t: x^4 + y^4 + z^4 + (t-2)(x^2y^2 + x^2z^2 + y^2z^2) = 0."""
    x, y, z, t = sp.symbols("x y z t")
    F = x**4 + y**4 + z**4 + (t - 2) * (x**2 * y**2 + x**2 * z**2 + y**2 * z**2)
    Fx = sp.diff(F, x)
    Fy = sp.diff(F, y)
    Fz = sp.diff(F, z)

    # Case 1: x = 0, yz != 0 -> linear system in (y^2, z^2) from Fy/(2y), Fz/(2z)
    M_x0 = sp.Matrix([[2, t - 2], [t - 2, 2]])
    det_x0 = sp.factor(M_x0.det())
    det_x0_ok = sp.expand(det_x0 - t * (4 - t)) == 0

    # Case 2: x = y = 0 -> F = z^4 = 0 -> z = 0 (no projective point).
    # Case 3: xyz != 0 -> linear system in (x^2, y^2, z^2) from Fx/(2x), Fy/(2y), Fz/(2z)
    M_xyz = sp.Matrix([[2, t - 2, t - 2], [t - 2, 2, t - 2], [t - 2, t - 2, 2]])
    det_xyz = sp.factor(M_xyz.det())
    det_xyz_ok = sp.expand(det_xyz - 2 * (t - 1) * (4 - t) ** 2) == 0

    # Verify M_xyz * [x^2, y^2, z^2]^T == [Fx/(2x), Fy/(2y), Fz/(2z)]^T
    vec = M_xyz * sp.Matrix([x**2, y**2, z**2])
    grad_ok = (
        sp.simplify(2 * x * vec[0] - Fx) == 0
        and sp.simplify(2 * y * vec[1] - Fy) == 0
        and sp.simplify(2 * z * vec[2] - Fz) == 0
    )

    return {
        "det_x0": str(det_x0),
        "det_x0_ok": bool(det_x0_ok),
        "det_xyz": str(det_xyz),
        "det_xyz_ok": bool(det_xyz_ok),
        "grad_matrix_ok": bool(grad_ok),
        "singular_t_values": [0, 1, 4],
    }


def check_4torsion_and_landen():
    """Verify Q_1 = (1+s, s(s+1)) on E'_t, 2*Q_1 = (1,0), and images under psi_s, psi_{-s}."""
    s = sp.Symbol("s")
    t = s**2
    lam = 1 - t

    # Curve E'_t : y^2 = x(x-1)(x-lam) = x^3 - (1+lam)x^2 + lam*x
    def on_curve(px, py):
        return sp.simplify(py**2 - px * (px - 1) * (px - lam)) == 0

    def x_double(px, py):
        # Tangent slope m = (3x^2 - 2(1+lam)x + lam) / (2y)
        # x(2P) = m^2 + (1+lam) - 2x
        m = (3 * px**2 - 2 * (1 + lam) * px + lam) / (2 * py)
        return sp.simplify(m**2 + (1 + lam) - 2 * px)

    def y_double(px, py):
        m = (3 * px**2 - 2 * (1 + lam) * px + lam) / (2 * py)
        x2 = m**2 + (1 + lam) - 2 * px
        return sp.simplify(-(m * (x2 - px) + py))

    Q1x, Q1y = 1 + s, s * (s + 1)
    # Q1 + P0 where P0 = (0,0): line through (0,0) and (1+s, s(s+1)) has slope s
    # x(Q1+P0) = s^2 + (1+lam) - (1+s) - 0 = s^2 + 2 - s^2 - 1 - s = 1 - s
    Q1P0x, Q1P0y = 1 - s, -s * (1 - s)

    q1_on = on_curve(Q1x, Q1y)
    q1p0_on = on_curve(Q1P0x, Q1P0y)

    # Verify Q1 + P0 directly via chord law from (0,0) and Q1
    slope_p0 = sp.simplify(Q1y / Q1x)
    x_sum = sp.simplify(slope_p0**2 + (1 + lam) - Q1x)
    y_sum = sp.simplify(-(slope_p0 * (x_sum - 0) + 0))
    add_p0_ok = sp.simplify(x_sum - Q1P0x) == 0 and sp.simplify(y_sum - Q1P0y) == 0

    # Verify 2*Q1 = (1,0) and 2*(Q1+P0) = (1,0)
    dbl_q1_ok = sp.simplify(x_double(Q1x, Q1y) - 1) == 0 and sp.simplify(y_double(Q1x, Q1y)) == 0
    dbl_q1p0_ok = sp.simplify(x_double(Q1P0x, Q1P0y) - 1) == 0 and sp.simplify(y_double(Q1P0x, Q1P0y)) == 0

    # Velu map psi_s: x' = y^2 / ((1+s)^2 (x-1)^2)
    def psi_x(px, py, param):
        return sp.simplify(py**2 / ((1 + param) ** 2 * (px - 1) ** 2))

    lam_u = sp.simplify(1 - f_sym(s))
    lam_up = sp.simplify(1 - f_sym(-s))

    psi_s_q1 = sp.simplify(psi_x(Q1x, Q1y, s) - 1) == 0
    psi_s_q1p0 = sp.simplify(psi_x(Q1P0x, Q1P0y, s) - lam_u) == 0
    psi_ms_q1 = sp.simplify(psi_x(Q1x, Q1y, -s) - lam_up) == 0
    psi_ms_q1p0 = sp.simplify(psi_x(Q1P0x, Q1P0y, -s) - 1) == 0

    return {
        "Q1_on_curve": bool(q1_on),
        "Q1_plus_P0_on_curve": bool(q1p0_on),
        "Q1_plus_P0_chord_ok": bool(add_p0_ok),
        "double_Q1_is_P1": bool(dbl_q1_ok),
        "double_Q1_plus_P0_is_P1": bool(dbl_q1p0_ok),
        "psi_s_Q1_is_P1": bool(psi_s_q1),
        "psi_s_Q1P0_is_P2": bool(psi_s_q1p0),
        "psi_minus_s_Q1_is_P2": bool(psi_ms_q1),
        "psi_minus_s_Q1P0_is_P1": bool(psi_ms_q1p0),
    }


def check_pro17_scalar():
    eps = sp.Symbol("eps")
    # z = (1 + eps)*I on Sym^3(V) tensor det^{-1} acts by (1+eps)^3 / (1+eps)^2 = 1 + eps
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
    # Factor p - 1 = q * 2^s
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
    cnt = 1  # point at infinity
    for x in range(p):
        rhs = (x * (x - 1) * (x - lam)) % p
        if rhs == 0:
            cnt += 1
        elif legendre_symbol(rhs, p) == 1:
            cnt += 2
    return cnt


def check_j1727_return():
    """Find smallest p = 1 mod 4 (p not in {2,3,17}) and r0 in F_p with
    J(r0) = 1727 mod p, Frobenius admissible (distinct Z_2 eigenvalues),
    4 - u0 and 4 - u0' nonzero squares mod p, and trace the periodic F-cycle."""
    j_target = 1727
    for p in sp.primerange(5, 2000):
        if p % 4 != 1 or p == 17:
            continue
        for r0 in range(2, p):
            if r0 == 4:
                continue
            num = (256 * pow((r0 * r0 - r0 + 1) % p, 3, p)) % p
            den = (r0 * r0 * (1 - r0) * (1 - r0)) % p
            if den == 0:
                continue
            jval = (num * pow(den, -1, p)) % p
            if jval != j_target % p:
                continue
            # Check admissibility: E'_{r0}(F_p) has Frobenius char poly X^2 - a_p X + p.
            # Admissible requires both roots in Z_2 distinct, i.e. v_2(a_p^2 - 4p) even and
            # (a_p^2 - 4p) / 2^v2 == 1 mod 8, AND r0, 1-r0 squares mod p (necessary for F-step).
            if legendre_symbol(r0, p) != 1 or legendre_symbol(1 - r0, p) != 1:
                continue
            npts = ec_point_count_legendre((1 - r0) % p, p)
            ap = p + 1 - npts
            disc = ap * ap - 4 * p
            if disc == 0:
                continue
            # Check disc is a square in Z_2
            v2 = 0
            d = disc
            while d % 2 == 0:
                d //= 2
                v2 += 1
            if v2 % 2 != 0 or d % 8 != 1:
                continue
            # Pick a square root s0 of r0 where f(s0) also has 1-f(s0) square and 4-u0, 4-u0' squares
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
                # Check that E'_{r0} has a valid periodic cycle in Gamma_p starting with cand_s:
                # For each step, check whether there is a unique periodic outgoing edge?
                # Better: build the full graph Gamma_p and check if r0 -> u0 lies on a directed cycle!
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
                # BFS/DFS to find shortest directed cycle starting with edge r0 -> u0
                # (with exact s-edge cand_s).
                from collections import deque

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
                        "cycle_start_r0_u0": cycle[:5] if len(cycle) > 5 else cycle,
                    }
    raise RuntimeError("No witness found for j=1727 below 2000")


def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} OUT.json", file=sys.stderr)
        sys.exit(2)
    out = {
        "sibling_cover": check_sibling_cover(),
        "quartic_smoothness": check_quartic_smoothness(),
        "four_torsion_and_landen": check_4torsion_and_landen(),
        "pro17_scalar": check_pro17_scalar(),
        "j1727_return_example": check_j1727_return(),
    }
    # Assert all boolean checks are True
    for sec_name, sec in out.items():
        for k, v in sec.items():
            if isinstance(v, bool) and not v:
                raise AssertionError(f"Check failed: {sec_name}.{k} = {v}")
    with open(sys.argv[1], "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2, sort_keys=True)
        fh.write("\n")


if __name__ == "__main__":
    main()
