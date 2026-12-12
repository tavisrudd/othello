"""Level 20: Fricke-dual R10 Segre cusp eta-theta progression (k=0,1,2,3) and order-2 10-var R10 lift over Z[1/2]."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product
import json
from math import comb, isqrt
from pathlib import Path
from typing import Any

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

import level1_modular_global as L1
import segre_r10_voronoi_chart as R10

D5 = [(0, 1), (0, 4), (1, 2), (2, 3), (3, 4)]


def eps_D5(w: tuple[int, ...]) -> int:
    n = [(z - 1) // 2 for z in w]
    # a = b = 1_5, deg_D5(i) = 2 for all i => 2*sum(n_i n_j) + 2*sum(n) + 2*sum(n) = 2*sum(n_i n_j) mod 4
    return -1 if sum(n[i] * n[j] for i, j in D5) % 2 else 1


def compute_fricke_r10_cusp(max_deg: int = 12) -> dict[str, Any]:
    """Certify s^{5/4} A_tilde(s) = eta(2*sigma)^6 eta(6*sigma)^3 theta_{A_2}(2*sigma) and s^{5/4} B_tilde(s) = eta(6*sigma)^9 theta_{A_2}(2*sigma)."""
    V = R10.R10_VECTORS
    Q_R10 = sum((sp.Matrix(v) * sp.Matrix(v).T for v in V), sp.zeros(5, 5))
    S_Q = smith_normal_form(Q_R10, domain=sp.ZZ)
    smith_Q = sorted(abs(int(S_Q[i, i])) for i in range(5))
    assert int(Q_R10.det()) == 162 and smith_Q == [1, 3, 3, 3, 6]

    # Exact bound on |w_i| for w^T Q_R10 w <= 10 + 8 * max_deg:
    # min eigenvalue of Q_R10 is (9 - 3*sqrt(5))/2 > 1.1458, so ||w||^2 < (10 + 8*max_deg) / 1.145.
    # Since all other 4 coordinates are odd (>= 1), w_i^2 <= (10 + 8*max_deg)/1.145 - 4.
    max_norm = int((10 + 8 * max_deg) / 1.145) + 1
    bound = isqrt(max(1, max_norm - 4))
    if bound % 2 == 0:
        bound += 1

    t1 = (1, 1, 1, 1, 1)
    t2 = (1, 0, 0, 0, 0)
    m1 = [0] * (max_deg + 1)
    m2 = [0] * (max_deg + 1)
    counts = [0] * (max_deg + 1)
    grads = [[0] * 5 for _ in range(max_deg + 1)]
    odd_range = list(range(-bound, bound + 1, 2))
    pos_odd = [z for z in odd_range if z > 0]

    for w0 in pos_odd:
        for w1 in odd_range:
            for w2 in odd_range:
                # Quick partial lower bound on (v_6..v_10) + w0^2+w1^2+w2^2
                base3 = (w0 * w0 + w1 * w1 + w2 * w2 - 3) // 8 + ((w0 - w1 + w2) ** 2 - 1) // 8
                if base3 > max_deg:
                    continue
                for w3 in odd_range:
                    base4 = base3 + (w3 * w3 - 1) // 8 + ((w1 - w2 + w3) ** 2 - 1) // 8
                    if base4 > max_deg:
                        continue
                    for w4 in odd_range:
                        tot = (
                            base4
                            + (w4 * w4 - 1) // 8
                            + ((-w0 + w1 + w4) ** 2 - 1) // 8
                            + ((w2 - w3 + w4) ** 2 - 1) // 8
                            + ((w0 + w3 - w4) ** 2 - 1) // 8
                        )
                        if tot > max_deg:
                            continue
                        w = (w0, w1, w2, w3, w4)
                        sgn = eps_D5(w)
                        counts[tot] += 1
                        for i in range(5):
                            grads[tot][i] += sgn * w[i]
                        m1[tot] += sgn * (w0 + w1 + w2 + w3 + w4) ** 3
                        m2[tot] += sgn * (w0**3)

    assert all(not any(g) for g in grads)
    assert m1[0] == 120 and m2[1] != 0
    assert all(v % 120 == 0 for v in m1)
    assert all(v % m2[1] == 0 for v in m2)
    A_tilde = [v // 120 for v in m1]
    B_tilde = [v // m2[1] for v in m2]
    assert not any(A_tilde[1::2]) and not any(B_tilde[::2])

    # Compare against exact eta-theta progression:
    # A_tilde(s) = prod(1 - s^{2n})^6 * prod(1 - s^{6n})^3 * theta_{A_2}(s^2)
    # B_tilde(s) = s * prod(1 - s^{6n})^9 * theta_{A_2}(s^2)
    a2_t = L1.theta_a2_series(max_deg // 2)
    a2_s = [a2_t[k // 2] if k % 2 == 0 else 0 for k in range(max_deg + 1)]
    e2_6 = L1.euler_power(2, 6, max_deg)
    e6_3 = L1.euler_power(6, 3, max_deg)
    e6_9 = L1.euler_power(6, 9, max_deg)

    A_pred = L1.mul_series(L1.mul_series(e2_6, e6_3, max_deg), a2_s, max_deg)
    B_pred_unshifted = L1.mul_series(e6_9, a2_s, max_deg)
    B_pred = [0] + B_pred_unshifted[:-1]
    assert A_tilde == A_pred
    assert B_tilde == B_pred

    return {
        "A_tilde": A_tilde,
        "A_tilde_formula": "s^{5/4} A_tilde(s) = eta(2*sigma)^6 * eta(6*sigma)^3 * theta_{A_2}(2*sigma)",
        "B_tilde": B_tilde,
        "B_tilde_formula": "s^{5/4} B_tilde(s) = eta(6*sigma)^9 * theta_{A_2}(2*sigma)",
        "max_deg": max_deg,
        "pair_counts": counts,
        "q_r10_det": 162,
        "q_r10_smith": smith_Q,
    }


def compute_order2_r10_lift() -> dict[str, Any]:
    """Exact order-2 10-variable Segre R10 theta lift over Z[1/2] across all 66 monomials."""
    V = R10.R10_VECTORS
    upper = [(i, j) for i in range(5) for j in range(i, 5)]
    M_sym = sp.Matrix([[v[i] * v[j] for i, j in upper] for v in V])
    pivs = M_sym.rref()[1]
    free_cols = [k for k in range(15) if k not in pivs]

    monoms: list[tuple[int, ...]] = [()] + [(k,) for k in range(10)] + [(a, b) for a in range(10) for b in range(a, 10)]
    idx_of = {m: i for i, m in enumerate(monoms)}
    MD = len(monoms)
    assert MD == 66

    shell_vecs: list[tuple[tuple[int, ...], int, int]] = []
    for w in product((-3, -1, 1, 3), repeat=5):
        if w[0] < 0:
            continue
        exps = [(sum(a * b for a, b in zip(v, w)) ** 2 - 1) // 8 for v in V]
        tot = sum(exps)
        if tot <= 2:
            ml: list[int] = []
            for k, e in enumerate(exps):
                ml.extend([k] * e)
            shell_vecs.append((w, R10.sign_r10(w), idx_of[tuple(ml)]))
    assert len(shell_vecs) == 16  # 6 at deg 0, 10 at deg 1, 0 at deg 2!

    Q_vals = {
        w: [w[upper[col][0]] * w[upper[col][1]] * (2 if upper[col][0] != upper[col][1] else 1) for col in free_cols]
        for w, _, _ in shell_vecs
    }
    pairs0 = [(w, s) for w, s, mi in shell_vecs if mi == 0]
    J_5x5 = sp.Matrix([[sum(s * Q_vals[w][m] * w[i] for w, s in pairs0) for m in range(5)] for i in range(5)])
    J_inv = [[Fraction(int(v.p), int(v.q)) for v in J_5x5.inv().row(r)] for r in range(5)]
    P = [[Fraction(0)] * MD for _ in range(5)]

    def eval_grad() -> list[list[Fraction]]:
        g = [[Fraction(0)] * MD for _ in range(5)]
        for w, s, mi in shell_vecs:
            qv = Q_vals[w]
            X = [sum(P[m][k] * qv[m] for m in range(5)) for k in range(MD)]
            E = [Fraction(0)] * MD
            E[0] = Fraction(1)
            for k in range(1, MD):
                E[k] = X[k]
            for a in range(10):
                xa = X[1 + a]
                if xa == 0:
                    continue
                for b in range(a, 10):
                    xb = X[1 + b]
                    if xb == 0:
                        continue
                    E[idx_of[(a, b)]] += xa * xb * (Fraction(1, 2) if a == b else Fraction(1))
            m_shift = monoms[mi]
            for k in range(MD):
                ek = E[k]
                if ek == 0:
                    continue
                mk = monoms[k]
                if len(mk) + len(m_shift) > 2:
                    continue
                tgt = idx_of[tuple(sorted(mk + m_shift))]
                coeff = s * ek
                for i in range(5):
                    g[i][tgt] += coeff * w[i]
        return g

    g1 = eval_grad()
    assert all(g1[i][0] == 0 for i in range(5))
    for k in range(1, 11):
        dP = [-sum(J_inv[m][i] * g1[i][k] for i in range(5)) for m in range(5)]
        for m in range(5):
            P[m][k] = dP[m]

    g2 = eval_grad()
    assert all(g2[i][k] == 0 for i in range(5) for k in range(11))
    for k in range(11, MD):
        dP = [-sum(J_inv[m][i] * g2[i][k] for i in range(5)) for m in range(5)]
        for m in range(5):
            P[m][k] = dP[m]

    g_final = eval_grad()
    assert all(g_final[i][k] == 0 for i in range(5) for k in range(MD))
    denoms = sorted(set(v.denominator for row in P for v in row if v))
    assert all((d & (d - 1)) == 0 for d in denoms)  # strictly powers of 2 -> Z[1/2]-integral!

    return {
        "distinct_denominators": denoms,
        "monomial_count": MD,
        "nonzero_deg2_terms": sum(1 for row in P for v in row[11:] if v != 0),
        "r10_pairs_through_deg2": len(shell_vecs),
        "z_half_integral": True,
    }


def compute() -> dict[str, Any]:
    return {
        "fricke_r10_cusp": compute_fricke_r10_cusp(max_deg=12),
        "order2_r10_lift": compute_order2_r10_lift(),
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
