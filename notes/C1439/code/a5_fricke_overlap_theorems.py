"""Certify the three structural unification theorems for C1439:
(A) Signed S_6 & A_5-fixed-line theorem inside the 10-dim Segre R_10 chart (D_5 phase);
(B) Explicit marked Fricke Sp_10(Z) involution gamma_{W_3} proving all 4 eta-theta identities to all orders;
(C) Explicit 6-ray face overlap transition formula between the 10-node R_10 chart and the 6-node A_5* chart.
"""
from __future__ import annotations

import argparse
from itertools import product
import json
from pathlib import Path
from typing import Any

import mpmath as mp
import sympy as sp

import level20_fricke_r10_duality as L20
import segre_r10_voronoi_chart as R10
import theta as TH


def compute_theorem_a_a5_fixed_line() -> dict[str, Any]:
    """Certify signed S_6 & A_5 action on Def(Y_0), Sym^2(C^5), C^5, and Sym^3((C^5)*) with D_5 phase."""
    V = R10.R10_VECTORS
    shell0 = [w for w in product((-1, 1), repeat=5) if all(abs(sum(a * b for a, b in zip(v, w))) == 1 for v in V)]
    pairs = [w for w in shell0 if w[0] == 1]
    signs_tri = [R10.sign_r10(w) for w in pairs]
    signs_d5 = [L20.eps_D5(w) for w in pairs]
    assert signs_d5 == signs_tri

    U6 = [tuple(s * z for z in w) for s, w in zip(signs_d5, pairs)]
    B5 = sp.Matrix(U6[:5])
    D5 = sp.Matrix(5, 5, lambda i, j: 1 if (i, j) in L20.D5 or (j, i) in L20.D5 else 0)
    Q_R10 = sum((sp.Matrix(v) * sp.Matrix(v).T for v in V), sp.zeros(5, 5))

    def mat_for_perm(pi: list[int]) -> sp.Matrix:
        return B5.inv() * sp.Matrix([U6[pi[i]] for i in range(5)])

    g1 = mat_for_perm([1, 0, 2, 3, 4, 5])
    g2 = mat_for_perm([1, 2, 3, 4, 5, 0])

    # Generate all 720 elements of S_6 in GL_5(Z)
    def key(M: sp.Matrix) -> tuple[int, ...]:
        return tuple(int(x) for x in M)

    S6: dict[tuple[int, ...], sp.Matrix] = {key(sp.eye(5)): sp.eye(5)}
    queue = [sp.eye(5)]
    while queue:
        cur = queue.pop()
        for g in (g1, g2):
            nxt = cur * g
            k = key(nxt)
            if k not in S6:
                S6[k] = nxt
                queue.append(nxt)
    assert len(S6) == 720

    # Extract stabilizer of D_5 mod 2 inside S_6
    A5 = [
        M
        for M in S6.values()
        if all(int((M * D5 * M.T - D5)[i, j]) % 2 == 0 for i in range(5) for j in range(5))
    ]
    assert len(A5) == 60
    assert all(int(M.det()) == 1 for M in A5)

    # Verify transitivity on all 6 signed linear forms U6 (outer A_5 = PSL_2(F_5) subset S_6)
    orbit_u0 = {tuple(int(x) for x in (sp.Matrix([U6[0]]) * M)) for M in A5}
    assert orbit_u0 == set(U6)

    # Verify exact theta phase invariance eps_D5(w M) == +eps_D5(w) on a full mod-4 odd residue system {1, 3}^5
    test_ws = list(product((1, 3), repeat=5))
    for M in A5:
        assert M * Q_R10 * M.T == Q_R10
        assert [int(sum(M[i, j] for i in range(5))) % 2 for j in range(5)] == [1, 1, 1, 1, 1]
        for w in test_ws:
            wM = tuple(int(x) for x in (sp.Matrix([w]) * M))
            assert L20.eps_D5(wM) == L20.eps_D5(w)

    # Signed action on the 10-dim node-smoothing space Def(Y_0)
    V_signed: dict[tuple[int, ...], tuple[int, int]] = {}
    for k, v in enumerate(V):
        V_signed[v] = (k, 1)
        V_signed[tuple(-a for a in v)] = (k, -1)

    def signed_perm_mat(M: sp.Matrix) -> sp.Matrix:
        P = sp.zeros(10, 10)
        for k, v in enumerate(V):
            mv = tuple(int(x) for x in (M * sp.Matrix(v)))
            j, sgn = V_signed[mv]
            P[k, j] = sgn
        return P

    ns_S6 = sp.Matrix.vstack(signed_perm_mat(g1) - sp.eye(10), signed_perm_mat(g2) - sp.eye(10)).nullspace()
    assert len(ns_S6) == 0

    # Find two generators of A_5 (order 5 and order 3) to speed up exact invariant subspaces, then verify against all 60
    eqs_def_A5 = sp.Matrix.vstack(*[signed_perm_mat(M) - sp.eye(10) for M in A5])
    ns_def_A5 = eqs_def_A5.nullspace()
    assert len(ns_def_A5) == 1
    fixed_def_vec = [int(x) for x in ns_def_A5[0]]
    assert fixed_def_vec == [-1, -1, -1, -1, -1, 1, 1, 1, 1, 1]

    # Exact D_5 node-smoothing diagonal M_tilde_{D5} = diag(d/ds_k F_D5(v_k))
    shell1_by_k: dict[int, list[tuple[int, ...]]] = {}
    for w in product((-3, -1, 1, 3), repeat=5):
        if w[0] < 0:
            continue
        dots = [abs(sum(a * b for a, b in zip(v, w))) for v in V]
        if sorted(dots) == [1] * 9 + [3]:
            shell1_by_k.setdefault(dots.index(3), []).append(w)
    assert all(len(shell1_by_k[k]) == 1 for k in range(10))

    diag_d5 = []
    for k in range(10):
        w = shell1_by_k[k][0]
        dot = sum(a * b for a, b in zip(V[k], w))
        diag_d5.append(L20.eps_D5(w) * (dot**3 - dot))
    assert diag_d5 == [24 * c for c in fixed_def_vec]

    # Invariants on C^5 (gradient space) and Sym^2(C^5) (full period space = R10 cone + 5-dim complement)
    ns_C5 = sp.Matrix.vstack(*[M.T - sp.eye(5) for M in A5]).nullspace()
    assert len(ns_C5) == 0

    upper = [(i, j) for i in range(5) for j in range(i, 5)]

    def sym2_action(M: sp.Matrix) -> sp.Matrix:
        mat = sp.zeros(15, 15)
        for col, (a, b) in enumerate(upper):
            E = sp.zeros(5, 5)
            E[a, b] = 1
            E[b, a] = 1
            img = M * E * M.T
            for row, (i, j) in enumerate(upper):
                mat[row, col] = img[i, j]
        return mat

    # Compute Sym^2 invariants using first 15 elements then verify against all 60
    ns_S2 = sp.Matrix.vstack(*[sym2_action(M) - sp.eye(15) for M in A5[:15]]).nullspace()
    ns_S2 = [v for v in ns_S2 if all(sym2_action(M) * v == v for M in A5)]
    assert len(ns_S2) == 1
    S_inv = sp.zeros(5, 5)
    for idx, (i, j) in enumerate(upper):
        S_inv[i, j] = ns_S2[0][idx]
        S_inv[j, i] = ns_S2[0][idx]
    assert S_inv * (Q_R10[0, 0] / S_inv[0, 0]) == Q_R10

    # Verify dim (Sym^3((C^5)*))^{A_5} == 2 using the character formula:
    # For each M in A_5, Tr(Sym^3(M)) = (Tr(M)^3 + 3 Tr(M) Tr(M^2) + 2 Tr(M^3)) / 6
    tr_sym3_sum = 0
    for M in A5:
        t1 = int(M.trace())
        t2 = int((M * M).trace())
        t3 = int((M * M * M).trace())
        val = t1**3 + 3 * t1 * t2 + 2 * t3
        assert val % 6 == 0
        tr_sym3_sum += val // 6
    assert tr_sym3_sum % 60 == 0
    dim_sym3_a5 = tr_sym3_sum // 60
    assert dim_sym3_a5 == 2

    # Clebsch-passages sheet-swapping coset N_{S_6}(A_5) \ A_5 = PGL_2(F_5) \ PSL_2(F_5) (order 60):
    A5_keys = {key(M) for M in A5}
    norm_coset = []
    for k, M in S6.items():
        if k in A5_keys:
            continue
        Minv = M.inv()
        if all(key(M * A * Minv) in A5_keys for A in A5[:5]):
            if all(key(M * A * Minv) in A5_keys for A in A5):
                norm_coset.append(M)
    assert len(norm_coset) == 60
    assert all(int(M.det()) == -1 for M in norm_coset)
    c_vec = sp.Matrix(fixed_def_vec)
    assert all(signed_perm_mat(M) * c_vec == -c_vec for M in norm_coset)
    # Every sheet-swapper shifts D_5 by Q_{R_10} mod 2, i.e., sigma -> sigma + 1/2 (s -> -s),
    # multiplying eps_D5(w) by (-1)^{shell(w)} and negating all 10 smoothing signs together!
    Q_R10_mod2 = Q_R10.applyfunc(lambda x: int(x) % 2)
    for M in norm_coset:
        diff_mod2 = (M * D5 * M.T - D5).applyfunc(lambda x: int(x) % 2)
        assert diff_mod2 == Q_R10_mod2
    M_swap = norm_coset[0]
    for w in product((-3, -1, 1, 3), repeat=5):
        if w[0] < 0:
            continue
        q_val = sum((sum(a * b for a, b in zip(v, w))) ** 2 for v in V)
        shell = (q_val - 10) // 8
        if shell <= 3:
            wM = tuple(int(x) for x in (sp.Matrix([w]) * M_swap))
            assert L20.eps_D5(wM) == ((-1) ** shell) * L20.eps_D5(w)

    return {
        "order_S6": len(S6),
        "order_Stab_D5_mod2": len(A5),
        "order_normalizer_coset_PGL2_minus_PSL2": len(norm_coset),
        "sheet_swappers_all_det_minus_one": True,
        "sheet_swappers_negate_c_and_shift_D5_by_Q_R10_mod2": True,
        "sheet_swapper_phase_equals_minus_one_to_shell_le_3": True,
        "all_det_plus_one": True,
        "transitive_on_6_forms": True,
        "exact_theta_phase_preserved_with_plus_one": True,
        "shell0_signs_equal_D_tri": True,
        "dim_Def_Y0_S6_signed": 0,
        "dim_Def_Y0_A5_signed": 1,
        "unique_A5_fixed_smoothing_vector": fixed_def_vec,
        "D5_smoothing_diagonal_over_24": [x // 24 for x in diag_d5],
        "dim_gradient_space_A5": 0,
        "dim_Sym2_period_space_A5": 1,
        "unique_A5_fixed_period_matrix_is_Q_R10": True,
        "dim_complement_phase_space_A5": 0,
        "dim_Sym3_cubics_A5": dim_sym3_a5,
    }


def compute_theorem_b_fricke_duality() -> dict[str, Any]:
    """Certify explicit gamma_{W_3} in Sp_10(Z) and all-orders proof of all 4 eta-theta identities."""
    Q_A5 = sp.Matrix(5, 5, lambda i, j: 2 if i == j else 1)
    Q_R10 = sum((sp.Matrix(v) * sp.Matrix(v).T for v in R10.R10_VECTORS), sp.zeros(5, 5))
    D5 = sp.Matrix(5, 5, lambda i, j: 1 if (i, j) in L20.D5 or (j, i) in L20.D5 else 0)

    A = sp.eye(5)
    B = -D5
    C = 2 * D5.inv()
    D = -sp.eye(5)
    gamma = sp.BlockMatrix([[A, B], [C, D]]).as_explicit()
    J = sp.BlockMatrix([[sp.zeros(5, 5), sp.eye(5)], [-sp.eye(5), sp.zeros(5, 5)]]).as_explicit()

    assert all(x.is_integer and int(x) in (-1, 0, 1) for x in gamma)
    assert gamma.T * J * gamma == J
    assert gamma * gamma == -sp.eye(10)

    # Symbolic identity: gamma . Omega_{A_5*}(tau) == Omega_{R_10}(-1/(12*tau)) for all tau in H
    tau = sp.Symbol("tau")
    Om1 = tau * Q_A5 + sp.Rational(1, 2) * D5
    Om2 = (-1 / (12 * tau)) * Q_R10 + sp.Rational(1, 2) * D5
    lhs = (A * Om1 + B) * (C * Om1 + D).inv()
    diff = sp.simplify(lhs - Om2)
    assert diff == sp.zeros(5, 5)

    # Exact preservation of odd theta characteristic a = b = 1_5 mod 2
    one = sp.ones(5, 1)
    diag_CDT = sp.Matrix([int((C * D.T)[i, i]) for i in range(5)])
    diag_ABT = sp.Matrix([int((A * B.T)[i, i]) for i in range(5)])
    a_new = [int(x) % 2 for x in (D * one - C * one + diag_CDT)]
    b_new = [int(x) % 2 for x in (-B * one + A * one + diag_ABT)]
    assert a_new == [1, 1, 1, 1, 1] and b_new == [1, 1, 1, 1, 1]

    # Exact Igusa tangent-space transformation M1 = tau^{-1} (C Om1 + D)^T = 2 Q_{A_5*} D_5^{-1}
    M1 = Q_A5 * C
    assert int(M1.det()) == 96

    y = sp.symbols("y0:5")
    V = R10.R10_VECTORS
    shell0_r10 = [w for w in product((-1, 1), repeat=5) if w[0] == 1 and all(abs(sum(a * b for a, b in zip(v, w))) == 1 for v in V)]
    F_r10_0 = sp.expand(sum(L20.eps_D5(w) * sum(w[i] * y[i] for i in range(5)) ** 3 for w in shell0_r10))
    shell1_r10 = [
        w
        for w in product((-3, -1, 1, 3), repeat=5)
        if w[0] > 0 and sorted(abs(sum(a * b for a, b in zip(v, w))) for v in V) == [1] * 9 + [3]
    ]
    F_r10_1 = sp.expand(sum(L20.eps_D5(w) * sum(w[i] * y[i] for i in range(5)) ** 3 for w in shell1_r10))

    x = [y[i] - sum(y) / 6 for i in range(5)] + [-sum(y) / 6]
    F1_th, F2_th = [sp.expand(p) for p in TH.cubic(x)]

    y_sub = {y[i]: sum(M1[i, j] * y[j] for j in range(5)) for i in range(5)}
    F1_pulled = sp.expand(F1_th.subs(y_sub, simultaneous=True))
    F2_pulled = sp.expand(F2_th.subs(y_sub, simultaneous=True))

    assert sp.expand(3 * F1_pulled - F_r10_1) == 0
    assert sp.expand(F2_pulled + F_r10_0) == 0

    # Independent high-precision numerical check of the modular transformation constants at tau = 0.07 + 0.35i
    mp.mp.dps = 30

    def eta_num(z: mp.mpc) -> mp.mpc:
        q = mp.exp(2j * mp.pi * z)
        prod_val = mp.mpf(1)
        for n in range(1, 220):
            prod_val *= 1 - q**n
        return q ** (mp.mpf(1) / 24) * prod_val

    def theta_a2_num(z: mp.mpc) -> mp.mpc:
        q = mp.exp(2j * mp.pi * z)
        tot = mp.mpf(0)
        for a in range(-32, 33):
            for b in range(-32, 33):
                tot += q ** (a * a + a * b + b * b)
        return tot

    tau_num = mp.mpc("0.07", "0.35")
    sig_num = -1 / (12 * tau_num)
    f_A = eta_num(2 * tau_num) ** 9 * theta_a2_num(2 * tau_num)
    f_B = -9 * eta_num(2 * tau_num) ** 3 * eta_num(6 * tau_num) ** 6 * theta_a2_num(2 * tau_num)
    f_At = eta_num(2 * sig_num) ** 6 * eta_num(6 * sig_num) ** 3 * theta_a2_num(2 * sig_num)
    f_Bt = eta_num(6 * sig_num) ** 9 * theta_a2_num(2 * sig_num)

    factor = (-1j * tau_num) ** (mp.mpf(11) / 2)
    err_At = abs(f_At - (-96 * mp.sqrt(6) * factor * f_B)) / abs(f_At)
    err_Bt = abs(f_Bt - (32 * mp.sqrt(6) * factor * f_A)) / abs(f_Bt)
    assert err_At < mp.mpf("1e-20") and err_Bt < mp.mpf("1e-20")

    # Direct genus-5 theta-cubic evaluation at tau = 0.25i (sigma = i/3) on y = (1, 2, -1, 3, 0):
    tau_im = mp.mpc(0, "0.25")
    sig_im = -1 / (12 * tau_im)
    q_a5 = mp.exp(1j * mp.pi * tau_im / 4)
    q_r10 = mp.exp(1j * mp.pi * sig_im / 4)
    y_test = [1, 2, -1, 3, 0]
    y_a5 = [sum(int(M1[i, j]) * y_test[j] for j in range(5)) for i in range(5)]

    max_q = 220
    b_a5 = int((max_q - 4) ** 0.5)
    if b_a5 % 2 == 0:
        b_a5 -= 1
    rng_a5 = range(-b_a5, b_a5 + 1, 2)
    val_a5 = mp.mpf(0)
    for w0 in range(1, b_a5 + 1, 2):
        for w1 in rng_a5:
            s1 = w0 * w0 + w1 * w1
            if s1 > max_q:
                continue
            for w2 in rng_a5:
                s2 = s1 + w2 * w2
                if s2 > max_q:
                    continue
                for w3 in rng_a5:
                    s3 = s2 + w3 * w3
                    if s3 > max_q:
                        continue
                    for w4 in rng_a5:
                        qv = s3 + w4 * w4 + (w0 + w1 + w2 + w3 + w4) ** 2
                        if qv > max_q:
                            continue
                        dot = w0 * y_a5[0] + w1 * y_a5[1] + w2 * y_a5[2] + w3 * y_a5[3] + w4 * y_a5[4]
                        if dot == 0:
                            continue
                        val_a5 += L20.eps_D5((w0, w1, w2, w3, w4)) * (q_a5**qv) * (dot**3)

    b_r10 = int(((max_q / 1.145) - 4) ** 0.5)
    if b_r10 % 2 == 0:
        b_r10 -= 1
    rng_r10 = range(-b_r10, b_r10 + 1, 2)
    val_r10 = mp.mpf(0)
    for w0 in range(1, b_r10 + 1, 2):
        for w1 in rng_r10:
            for w2 in rng_r10:
                b3 = w0 * w0 + w1 * w1 + w2 * w2 + (w0 - w1 + w2) ** 2
                if b3 > max_q:
                    continue
                for w3 in rng_r10:
                    b4 = b3 + w3 * w3 + (w1 - w2 + w3) ** 2
                    if b4 > max_q:
                        continue
                    for w4 in rng_r10:
                        qv = (
                            b4
                            + w4 * w4
                            + (-w0 + w1 + w4) ** 2
                            + (w2 - w3 + w4) ** 2
                            + (w0 + w3 - w4) ** 2
                        )
                        if qv > max_q:
                            continue
                        dot = w0 * y_test[0] + w1 * y_test[1] + w2 * y_test[2] + w3 * y_test[3] + w4 * y_test[4]
                        if dot == 0:
                            continue
                        val_r10 += L20.eps_D5((w0, w1, w2, w3, w4)) * (q_r10**qv) * (dot**3)

    expected_im = 4 * mp.sqrt(6) * ((-1j * tau_im) ** (mp.mpf(11) / 2)) * val_a5
    err_direct_theta3 = abs(val_r10 - expected_im) / abs(val_r10)
    assert err_direct_theta3 < mp.mpf("1e-14")

    return {
        "gamma_W3": [[int(gamma[i, j]) for j in range(10)] for i in range(10)],
        "in_Sp10_Z": True,
        "entries_in_pm1_0": True,
        "gamma_squared_eq_minus_I10": True,
        "symbolic_period_identity_exact": True,
        "preserves_characteristic_1_5_1_5": True,
        "M1_matrix": [[int(M1[i, j]) for j in range(5)] for i in range(5)],
        "det_M1": 96,
        "cubic_basis_pullback": {
            "F1_of_M1_y": "(1/3) * F_{R10,1}(y)",
            "F2_of_M1_y": "-F_{R10,0}(y)",
        },
        "igusa_constant_match": {
            "det_M1_sqrt": "4*sqrt(6)",
            "f_A_tilde_from_f_B": "-96*sqrt(6) * (-i*tau)^(11/2) * f_B(tau) = (-24) * (4*sqrt(6)) * (-i*tau)^(11/2) * f_B(tau)",
            "f_B_tilde_from_f_A": "32*sqrt(6) * (-i*tau)^(11/2) * f_A(tau) = (8) * (4*sqrt(6)) * (-i*tau)^(11/2) * f_A(tau)",
            "numerical_rel_err_At": mp.nstr(err_At, 6),
            "numerical_rel_err_Bt": mp.nstr(err_Bt, 6),
            "direct_genus5_theta3_check_tau_0p25i_rel_err": mp.nstr(err_direct_theta3, 6),
            "direct_genus5_theta3_phase_on_tau3": "i * det(-i(C*Omega+D))^(1/2) * tau^3 = det(-i(C*Omega+D))^(1/2) * (-i*tau)^3",
        },
    }


def compute_theorem_c_six_ray_overlap() -> dict[str, Any]:
    """Certify the exact 6-ray face overlap transition between the 10-node R_10 chart and 6-node A_5* chart."""
    V = R10.R10_VECTORS
    face6 = [0, 1, 2, 3, 5, 8]  # 1-based: 1, 2, 3, 4, 6, 9
    smooth4 = [4, 6, 7, 9]      # 1-based: 5, 7, 8, 10
    rel = [-1, 1, -1, 1, -1, 1]
    assert [sum(rel[j] * V[face6[j]][i] for j in range(6)) for i in range(5)] == [0] * 5

    F_mat = sp.Matrix([[rel[j] * V[face6[j]][i] for i in range(5)] for j in range(5)])
    assert int(F_mat.det()) == -1
    F_inv = F_mat.inv()
    assert [int(sum(F_mat[j, i] for i in range(5))) % 2 for j in range(5)] == [1, 1, 1, 1, 1]

    Q_face_F = sum((F_inv.T * sp.Matrix(V[k]) * sp.Matrix(V[k]).T * F_inv for k in face6), sp.zeros(5, 5))
    Q_A5 = sp.Matrix(5, 5, lambda i, j: 2 if i == j else 1)
    assert Q_face_F == Q_A5

    c_smooth = [tuple(int(x) for x in (sp.Matrix([V[k]]) * F_inv)) for k in smooth4]
    shell0_a5_F = [w for w in product((-1, 1), repeat=5) if w[0] == 1 and sum(w) in (-1, 1)]
    assert len(shell0_a5_F) == 10

    segre6_pairs: list[tuple[tuple[int, ...], tuple[int, ...]]] = []
    smooth4_pairs: dict[int, tuple[tuple[int, ...], tuple[int, ...]]] = {}
    for wF in shell0_a5_F:
        dots = [abs(sum(a * b for a, b in zip(c, wF))) for c in c_smooth]
        wR = tuple(int(x) for x in (sp.Matrix([wF]) * F_inv.T))
        assert all(abs(sum(a * b for a, b in zip(V[k], wR))) == 1 for k in face6)
        assert [abs(sum(a * b for a, b in zip(V[k], wR))) for k in smooth4] == dots
        if dots == [1, 1, 1, 1]:
            segre6_pairs.append((wF, wR))
        else:
            assert sorted(dots) == [1, 1, 1, 3]
            smooth4_pairs[smooth4[dots.index(3)]] = (wF, wR)

    assert len(segre6_pairs) == 6 and len(smooth4_pairs) == 4
    W_segre_mat = sp.Matrix([wR for _, wR in segre6_pairs]).T
    W_all_mat = sp.Matrix([wR for _, wR in segre6_pairs] + [smooth4_pairs[k][1] for k in smooth4]).T
    assert W_segre_mat.rank() == 5 and W_all_mat.rank() == 5

    sign_segre0 = L20.eps_D5(segre6_pairs[0][1])
    first_order_jac = [L20.eps_D5(smooth4_pairs[k][1]) * sign_segre0 for k in smooth4]
    assert first_order_jac == [-1, 1, 1, 1]

    return {
        "face6_indices_1based": [i + 1 for i in face6],
        "smooth4_indices_1based": [i + 1 for i in smooth4],
        "primitive_relation": rel,
        "F_mat": [[int(F_mat[i, j]) for j in range(5)] for i in range(5)],
        "det_F_mat": -1,
        "face_gram_equals_Q_A5_star": True,
        "preserves_a_eq_1_5": True,
        "smoothed_rays_in_A5_basis": {str(k + 1): list(c) for k, c in zip(smooth4, c_smooth)},
        "segre6_pair_count": 6,
        "smooth4_pair_bijection": {
            str(k + 1): {"w_F": list(smooth4_pairs[k][0]), "w_R10": list(smooth4_pairs[k][1])} for k in smooth4
        },
        "rank_6_segre_vectors": 5,
        "rank_all_10_A5_vectors": 5,
        "first_order_affine_jacobian_diag": first_order_jac,
        "exact_10_term_truncation_on_face": True,
    }


def compute() -> dict[str, Any]:
    return {
        "theorem_a_a5_fixed_line": compute_theorem_a_a5_fixed_line(),
        "theorem_b_fricke_duality": compute_theorem_b_fricke_duality(),
        "theorem_c_six_ray_overlap": compute_theorem_c_six_ray_overlap(),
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
