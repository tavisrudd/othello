"""Doors 1-4 for C1439: Paley A_q (q=5 mod 8), Segre R10 boundary, E_{zeta_3}^5 tangent, and order-2 multivariable lift."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path
from typing import Any

import sympy as sp
from sympy.polys.matrices import DomainMatrix

import level1_modular_global as L1
import theta


def compute_door4_paley_higher_genus() -> dict[str, Any]:
    """Verify forced odd theta triple points in A_q for q = 5 mod 8 (q=13, 29) and even contrast at q=9."""
    # 1. q = 13: exact shell 0 (3432 vectors) and shell 1 (36036 vectors)
    q = 13
    QR13 = {pow(a, 2, q) for a in range(1, q)}
    C13 = lambda i, j: 0 if i == j else (1 if q in (i, j) or (i - j) % q in QR13 else -1)
    edges13 = [(i, j) for i in range(q) for j in range(i + 1, q) if (j - i) % q in QR13]
    assert len(edges13) == 39 and len(edges13) % 2 == 1

    tests = [
        [1] * 7 + [-1] * 7,
        [2, -1, -1] + [0] * 11,
    ]
    cs = [
        (
            sum(C13(i, j) * C13(j, k) * C13(k, i) * x[i] * x[j] * x[k] for i, j, k in combinations(range(14), 3)),
            sum(t**3 for t in x),
        )
        for x in tests
    ]
    (ca, sb), (cc, sd) = cs
    det = 6 * (ca * sd - sb * cc)
    assert det != 0

    # Shell 0
    grad0 = [0] * 14
    moms0 = [0, 0]
    for S in combinations(range(14), 7):
        Sset = set(S)
        e_in = sum(1 for a, b in edges13 if a in Sset and b in Sset)
        sgn = -1 if e_in % 2 else 1
        for k in range(14):
            grad0[k] += sgn * (-1 if k in Sset else 1)
        for idx, x in enumerate(tests):
            dot = -sum(x[k] for k in S)
            moms0[idx] += sgn * (dot**3)
    assert all(g == 0 for g in grad0)
    A0 = Fraction(sd * moms0[0] - sb * moms0[1], det)
    B0 = Fraction(ca * moms0[1] - cc * moms0[0], det)
    assert A0 == 14 and B0 == 0

    # Shell 1
    grad1 = [0] * 14
    moms1 = [0, 0]
    for i in range(14):
        others = [j for j in range(14) if j != i]
        for neg in combinations(others, 8):
            Sset = set(neg) | {i}
            e_in = sum(1 for a, b in edges13 if a in Sset and b in Sset)
            sgn = -1 if e_in % 2 else 1
            for k in range(14):
                wk = 3 if k == i else (-1 if k in Sset else 1)
                grad1[k] += 2 * sgn * wk
            for idx, x in enumerate(tests):
                dot = 2 * x[i] - sum(x[k] for k in neg)
                moms1[idx] += 2 * sgn * (dot**3)
    assert all(g == 0 for g in grad1)
    A1 = Fraction(sd * moms1[0] - sb * moms1[1], det)
    B1 = Fraction(ca * moms1[1] - cc * moms1[0], det)
    assert A1 == 0 and B1 == -648

    # 2. q = 9 (q = 1 mod 8) even-characteristic contrast
    elems9 = [(a, b) for a in range(3) for b in range(3)]
    mul9 = lambda u, v: ((u[0] * v[0] - u[1] * v[1]) % 3, (u[0] * v[1] + u[1] * v[0]) % 3)
    sub9 = lambda u, v: ((u[0] - v[0]) % 3, (u[1] - v[1]) % 3)
    QR9 = {mul9(u, u) for u in elems9 if u != (0, 0)}
    edges9 = [(i, j) for i in range(9) for j in range(i + 1, 9) if sub9(elems9[j], elems9[i]) in QR9]
    assert len(edges9) == 18 and len(edges9) % 2 == 0
    val0_9 = sum(
        -1 if sum(1 for a, b in edges9 if a in Sset and b in Sset) % 2 else 1
        for S in combinations(range(10), 5)
        for Sset in (set(S),)
    )
    assert val0_9 == 108

    # 3. Order-2 outer-automorphism involution g(x) = nu / x on P^1(F_q) for q in (5, 13, 29)
    outer_checks: dict[str, Any] = {}
    for p in (5, 13, 29):
        QR = {pow(a, 2, p) for a in range(1, p)}
        nu = next(a for a in range(2, p) if a not in QR)
        g = [p] + [nu * pow(a, -1, p) % p for a in range(1, p)] + [0]
        assert [g[g[i]] for i in range(p + 1)] == list(range(p + 1))

        def bvec(a: int, b: int, p_val: int = p) -> list[int]:
            vec = [0] * p_val
            if a < p_val:
                vec[a] += 1
            if b < p_val:
                vec[b] -= 1
            return vec

        M_g = sp.Matrix([bvec(g[i], g[p]) for i in range(p)]).T
        assert M_g * M_g == sp.eye(p)
        Q_p = sp.eye(p) + sp.ones(p, p)
        assert M_g.T * Q_p * M_g == Q_p
        D_p = sp.Matrix(p, p, lambda i, j: 1 if i != j and (i - j) % p in QR else 0)
        K_p = sp.ones(p, p) - sp.eye(p)
        MDM = (M_g.T * D_p * M_g).applyfunc(lambda v: int(v) % 2)
        comp = (K_p - D_p).applyfunc(lambda v: int(v) % 2)
        assert MDM == comp and all(int(MDM[i, i]) == 0 for i in range(p))
        outer_checks[str(p)] = {"edge_count": p * (p - 1) // 4, "nonsquare_nu": nu, "outer_involution_verified": True}

    return {
        "outer_involution_parity_checks": outer_checks,
        "q13_odd_triple_point": {
            "A0": int(A0),
            "A1": int(A1),
            "B0": int(B0),
            "B1": int(B1),
            "edge_count": 39,
            "grad0_zero": True,
            "grad1_zero": True,
        },
        "q9_even_contrast": {
            "edge_count": 18,
            "leading_theta_constant": val0_9,
        },
    }


def compute_door1_segre_r10() -> dict[str, Any]:
    """Verify 10-nodal Segre cubic R10 inside F_w, its 4 extra nodes, 4x4 smoothing rank, and 10-dim KS rank."""
    E5 = list(combinations(range(5), 2))
    x = sp.symbols("x:5")
    X = list(x) + [-sum(x)]
    w_segre = [-1, 0, 0, 1, 0, 0, 1, 1, -1, -1]
    assert all(sum(w_segre[k] for k, e in enumerate(E5) if i in e) == 0 for i in range(5))
    F_seg = sp.expand(-sum(w_segre[k] * X[i] * X[j] * (X[i] + X[j] + 2 * X[5]) for k, (i, j) in enumerate(E5)))

    marked6 = [tuple(5 if k == m else -1 for k in range(5)) for m in range(6)]
    extra4 = [
        (1, -1, -1, 1, -1),
        (1, -1, 1, -1, -1),
        (-1, 1, -1, 1, -1),
        (-1, 1, 1, -1, -1),
    ]
    grad_s = [sp.diff(F_seg, z) for z in x]
    hess_s = sp.Matrix([[sp.diff(F_seg, a, b) for b in x] for a in x])
    for pt in marked6 + extra4:
        sub = {x[k]: pt[k] for k in range(5)}
        assert F_seg.subs(sub) == 0
        assert all(g.subs(sub) == 0 for g in grad_s)
        assert int(hess_s.subs(sub).rank()) == 4

    R = sp.Matrix(5, 10, lambda i, j: int(i in E5[j]))
    B_polys = [
        sp.expand(-sum(a[k] * X[i] * X[j] * (X[i] + X[j] + 2 * X[5]) for k, (i, j) in enumerate(E5)))
        for a in R.nullspace()
    ]
    M4 = sp.Matrix([[p.subs({x[k]: pt[k] for k in range(5)}) for pt in extra4] for p in B_polys])
    assert int(M4.rank()) == 4

    mons = [sp.prod(x[i] for i in t) for t in combinations_with_replacement(range(5), 3)]
    assert len(mons) == 35

    def to_vec(p: sp.Expr) -> list[int]:
        P = sp.Poly(sp.expand(p), *x)
        return [int(P.coeff_monomial(m)) for m in mons]

    def zz_rank(rows: list[list[int]]) -> int:
        return int(DomainMatrix([[sp.ZZ(v) for v in row] for row in rows], (len(rows), 35), sp.ZZ).rank())

    orbit_vecs = [to_vec(x[a] * sp.diff(F_seg, x[b])) for a in range(5) for b in range(5)]
    b_vecs = [to_vec(p) for p in B_polys]
    s_polys = [sp.expand(sum((2 * X[i] + X[j]) ** 3 for j in range(6) if j != i)) for i in range(6)]
    s_vecs = [to_vec(p) for p in s_polys]

    rk_orbit = zz_rank(orbit_vecs)
    rk_ob = zz_rank(orbit_vecs + b_vecs)
    rk_full = zz_rank(orbit_vecs + b_vecs + s_vecs)
    assert (rk_orbit, rk_ob, rk_full) == (25, 29, 35)

    return {
        "boundary_eval_matrix_at_extra4": [[int(M4[i, j]) for j in range(4)] for i in range(5)],
        "boundary_eval_rank_at_extra4": 4,
        "extra4_nodes": [list(pt) for pt in extra4],
        "kodaira_spencer_ranks": {
            "gl5_orbit": rk_orbit,
            "gl5_orbit_plus_4_boundary": rk_ob,
            "gl5_orbit_plus_4_boundary_plus_6_smoothings": rk_full,
        },
        "total_ordinary_nodes_verified": 10,
        "vanishing_edge_indices": [k for k, v in enumerate(w_segre) if v == 0],
        "w_segre": w_segre,
    }


def compute_door2_diagonal_tangent() -> dict[str, Any]:
    """Compute exact tangent direction M1 of gamma(Omega(z1/2 + eps)) at E_{zeta_3}^5 in D_5."""
    Q = sp.eye(5) + sp.ones(5, 5)
    D_cyc = sp.Matrix(5, 5, lambda i, j: 1 if (i - j) % 5 in (1, 4) else 0)
    z1 = (-3 + sp.I * sp.sqrt(3)) / 6
    Om0 = (z1 / 2) * Q + D_cyc / 2
    A = sp.Matrix(L1.SP10_A)
    C_m = sp.Matrix(L1.SP10_C)
    D_m = sp.Matrix(L1.SP10_D)
    V0 = C_m * Om0 + D_m
    zeta6 = (1 + sp.I * sp.sqrt(3)) / 2
    M1 = sp.expand_complex((A * Q - zeta6 * C_m * Q) * V0.inv())

    assert M1 == M1.T
    assert all(M1[i, i] == 0 for i in range(5))
    # Verify every off-diagonal entry has |M1[i,j]|^2 == 9 and (M1[i,j]/3)^6 == 1
    for i in range(5):
        for j in range(5):
            if i == j:
                continue
            val = sp.simplify(M1[i, j] / 3)
            assert sp.simplify(val * sp.conjugate(val)) == 1
            assert sp.simplify(val**6) == 1

    return {
        "diagonal_all_zero": True,
        "off_diagonal_all_modulus_3_sixth_roots": True,
        "symmetric": True,
        "tangent_matrix_M1": [[str(sp.simplify(M1[i, j])) for j in range(5)] for i in range(5)],
    }


def compute_door3_order2_multivariable_lift() -> dict[str, Any]:
    """Exact rational order-2 multivariable phase lift w_ab(t_0..t_5) killing all 6 gradients through deg 2."""
    E5 = list(combinations(range(5), 2))
    # Truncated polynomial ring Q[t_0..t_5] / (t)^3: 1 + 6 + 21 = 28 monomials.
    monoms: list[tuple[int, ...]] = [()]
    for i in range(6):
        monoms.append((i,))
    for i in range(6):
        for j in range(i, 6):
            monoms.append((i, j))
    idx_of = {m: k for k, m in enumerate(monoms)}
    M_DIM = len(monoms)
    assert M_DIM == 28
    ZERO = tuple(Fraction(0) for _ in range(M_DIM))
    ONE = (Fraction(1),) + tuple(Fraction(0) for _ in range(M_DIM - 1))

    # Precompute multiplication table for monoms of total degree <= 2
    mul_pairs: list[list[tuple[int, int]]] = [[] for _ in range(M_DIM)]
    for i, mi in enumerate(monoms):
        for j, mj in enumerate(monoms):
            if len(mi) + len(mj) <= 2:
                m_prod = tuple(sorted(mi + mj))
                mul_pairs[idx_of[m_prod]].append((i, j))

    def add(a: tuple[Fraction, ...], b: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
        return tuple(x + y for x, y in zip(a, b))

    def scale(a: tuple[Fraction, ...], c: Fraction) -> tuple[Fraction, ...]:
        return tuple(x * c for x in a)

    def mul(a: tuple[Fraction, ...], b: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
        return tuple(sum((a[i] * b[j] for i, j in mul_pairs[k]), Fraction(0)) for k in range(M_DIM))

    def inv_series(a: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
        c0 = a[0]
        assert c0 != 0
        # a = c0 * (1 + u), a^{-1} = c0^{-1} * (1 - u + u^2) mod deg 3
        u = (Fraction(0),) + tuple(x / c0 for x in a[1:])
        u2 = mul(u, u)
        return tuple((ONE[k] - u[k] + u2[k]) / c0 for k in range(M_DIM))

    def pow_series(a: tuple[Fraction, ...], e: int) -> tuple[Fraction, ...]:
        if e == 0:
            return ONE
        if e < 0:
            return pow_series(inv_series(a), -e)
        res = ONE
        base = a
        while e:
            if e & 1:
                res = mul(res, base)
            base = mul(base, base)
            e //= 2
        return res

    def prod_series(args: list[tuple[Fraction, ...]]) -> tuple[Fraction, ...]:
        res = ONE
        for a in args:
            res = mul(res, a)
        return res

    def cube_root_series(a: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
        # At pentagon, prod(w_0) = (-1)^5 = -1, so -prod(w_0) = +1 => R_0 = 1!
        assert a[0] == 1
        # (1 + u)^{1/3} = 1 + (1/3)u - (1/9)u^2 mod deg 3
        u = (Fraction(0),) + a[1:]
        u2 = mul(u, u)
        return tuple(ONE[k] + Fraction(1, 3) * u[k] - Fraction(1, 9) * u2[k] for k in range(M_DIM))

    # Collect all vectors w = 2u in shells 0, 1, 2 (total degree <= 2 in t_0..t_5)
    shell_vecs: list[tuple[tuple[int, ...], tuple[int, ...], int]] = []
    for w in theta.points(6, 0, 22):
        exps = tuple((z * z - 1) // 8 for z in w)
        deg = sum(exps)
        assert deg <= 2
        m_list: list[int] = []
        for k, e in enumerate(exps):
            m_list.extend([k] * e)
        n = tuple((z - 1) // 2 for z in w[:5])
        shell_vecs.append((w, n, idx_of[tuple(m_list)]))
    assert len(shell_vecs) == 20 + 60 + 180

    def gradient_series(W: list[tuple[Fraction, ...]]) -> list[tuple[Fraction, ...]]:
        R = cube_root_series(scale(prod_series(W), Fraction(-1)))
        R_inv = inv_series(R)
        rho = [mul(prod_series([W[k] for k, e in enumerate(E5) if i in e]), R_inv) for i in range(5)]
        phases = [mul(W[k], inv_series(mul(rho[i], rho[j]))) for k, (i, j) in enumerate(E5)]
        g = [ZERO] * 6
        for w, n, m_idx in shell_vecs:
            # Multiply phase factors (note: exponent n_i*n_j can be 0, +-1, +-2)
            factors = [pow_series(phases[k], n[i] * n[j]) for k, (i, j) in enumerate(E5) if n[i] * n[j] != 0]
            factors += [pow_series(rho[i], -n[i]) for i in range(5) if n[i] != 0]
            u = prod_series(factors) if factors else ONE
            # Shift u by monomial monoms[m_idx]
            if m_idx != 0:
                m_vec = [Fraction(0)] * M_DIM
                m_vec[m_idx] = Fraction(1)
                u = mul(u, tuple(m_vec))
            for coord in range(6):
                if w[coord]:
                    g[coord] = add(g[coord], scale(u, Fraction(w[coord])))
        return g

    # Fixed rank-5 Jacobian inverse on columns (0, 1, 2, 3, 4)
    chosen_cols = (0, 1, 2, 3, 4)
    J_mat = sp.Matrix([[2 - 4 * int(r in E5[col]) for col in chosen_cols] for r in range(5)])
    J_inv = [[Fraction(int(v.p), int(v.q)) for v in J_mat.inv().row(r)] for r in range(5)]

    # Start at pentagon: w_0 = [-C(i,j)]
    W = [(Fraction(-theta.C(i, j)),) + tuple(Fraction(0) for _ in range(M_DIM - 1)) for i, j in E5]

    # Step 1: solve degree-1 terms (indices 1..6)
    g1 = gradient_series(W)
    assert all(g1[c][0] == 0 for c in range(6))
    for m_idx in range(1, 7):
        delta = [-sum(J_inv[r][c] * g1[c][m_idx] for c in range(5)) for r in range(5)]
        for col, d_val in zip(chosen_cols, delta):
            W_list = list(W[col])
            W_list[m_idx] = d_val
            W[col] = tuple(W_list)

    # Step 2: solve degree-2 terms (indices 7..27)
    g2 = gradient_series(W)
    assert all(g2[c][m_idx] == 0 for c in range(6) for m_idx in range(7))
    for m_idx in range(7, M_DIM):
        delta = [-sum(J_inv[r][c] * g2[c][m_idx] for c in range(5)) for r in range(5)]
        for col, d_val in zip(chosen_cols, delta):
            W_list = list(W[col])
            W_list[m_idx] = d_val
            W[col] = tuple(W_list)

    # Final exact verification: all 6 gradient coordinates vanish identically through deg 2 (all 28 monomials)!
    g_final = gradient_series(W)
    assert all(g_final[c][m_idx] == 0 for c in range(6) for m_idx in range(M_DIM))

    return {
        "adjusted_columns": list(chosen_cols),
        "monomials": [list(m) for m in monoms],
        "nonzero_deg2_entries_count": sum(1 for col in chosen_cols for k in range(7, M_DIM) if W[col][k] != 0),
        "shells_verified_vector_count": len(shell_vecs),
        "weights_rational_series": [[str(v) for v in W[k]] for k in range(10)],
    }


def compute() -> dict[str, Any]:
    return {
        "door1_segre_r10": compute_door1_segre_r10(),
        "door2_diagonal_tangent": compute_door2_diagonal_tangent(),
        "door3_order2_multivariable_lift": compute_door3_order2_multivariable_lift(),
        "door4_paley_higher_genus": compute_door4_paley_higher_genus(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="Output JSON path")
    args = parser.parse_args()
    data = compute()
    text = json.dumps(data, sort_keys=True, indent=2) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
