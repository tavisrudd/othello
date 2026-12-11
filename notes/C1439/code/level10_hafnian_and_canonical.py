"""Level 10: 5-Hafnian tangent cone of I_5 at D_5 (DOF 5) and canonical S_5-equivariant multivariable lift (DOF 2)."""
from __future__ import annotations

import argparse
from itertools import combinations
import json
from pathlib import Path
from typing import Any

import sympy as sp

import doors_1_to_4
import theta


def compute_hafnian_tangent_cone() -> dict[str, Any]:
    """Verify the 5 principal 4x4 Hafnians Hf(M^{(r)}) = 0 at M1, Jacobian rank 5, and five A2 points on F_{M1}."""
    d2 = doors_1_to_4.compute_door2_diagonal_tangent()
    M1 = sp.Matrix([[sp.sympify(v) for v in row] for row in d2["tangent_matrix_M1"]])
    E5 = list(combinations(range(5), 2))

    def hafnian4(M: sp.Matrix, drop: int) -> sp.Expr:
        idx = [i for i in range(5) if i != drop]
        a, b, c, d_ = idx
        return M[a, b] * M[c, d_] + M[a, c] * M[b, d_] + M[a, d_] * M[b, c]

    hafs = [sp.expand(hafnian4(M1, r)) for r in range(5)]
    assert all(h == 0 for h in hafs)

    m_syms = sp.symbols("m:10")
    M_gen = sp.zeros(5, 5)
    for k, (i, j) in enumerate(E5):
        M_gen[i, j] = m_syms[k]
        M_gen[j, i] = m_syms[k]
    hf_polys = [hafnian4(M_gen, r) for r in range(5)]
    sub_M1 = {m_syms[k]: M1[i, j] for k, (i, j) in enumerate(E5)}
    J_hf = sp.Matrix(
        [[sp.expand(sp.diff(hf_polys[r], m_syms[k]).subs(sub_M1)) for k in range(10)] for r in range(5)]
    )
    rk_J = int(J_hf.rank())
    assert rk_J == 5

    z = sp.symbols("z:5")
    F_M1 = sp.expand(sum(M1[i, j] * sp.prod(z[k] for k in range(5) if k not in (i, j)) for i, j in E5))
    grad_M1 = [sp.diff(F_M1, v) for v in z]
    hess_M1 = sp.Matrix([[sp.diff(F_M1, a, b) for b in z] for a in z])
    hess_ranks: list[int] = []
    for r in range(5):
        pt = {z[k]: (1 if k == r else 0) for k in range(5)}
        assert F_M1.subs(pt) == 0 and all(g.subs(pt) == 0 for g in grad_M1)
        rk = int(hess_M1.subs(pt).rank())
        assert rk == 3  # A2 singularity (corank 2 on P^4, Hessian rank 3)
        hess_ranks.append(rk)

    return {
        "five_A2_hessian_ranks": hess_ranks,
        "hafnian_equations": [str(p) for p in hf_polys],
        "hafnian_jacobian_rank_at_M1": rk_J,
        "hafnians_at_M1": [0] * 5,
    }


def compute_canonical_s5_equivariant_lift() -> dict[str, Any]:
    """Canonical S_5-equivariant first-order lift on (ker R)^perp = row(R), eliminating arbitrary column choice (DOF 2)."""
    E5 = list(combinations(range(5), 2))
    R = sp.Matrix(5, 10, lambda i, j: int(i in E5[j]))
    # Initial gradient linear map L: R^10 -> R^5 is L_i(w) = 2*sum(w) - 4*sum_{j!=i} w_ij = (2*J_{5,10} - 4*R) * w.
    # Restrict L to the S_5-invariant 5-dim complement row(R) = im(R^T):
    # L * R^T = (2*J_{5,10} - 4*R) * R^T = 8*J_5 - 4*(3*I_5 + J_5) = -12*I_5 + 4*J_5.
    # Exact S_5-equivariant inverse: (-12*I_5 + 4*J_5)^{-1} = -(1/12)*I_5 + (1/24)*J_5.
    L = 2 * sp.ones(5, 10) - 4 * R
    LRt = L * R.T
    assert LRt == -12 * sp.eye(5) + 4 * sp.ones(5, 5)
    LRt_inv = -sp.Rational(1, 12) * sp.eye(5) + sp.Rational(1, 24) * sp.ones(5, 5)
    assert LRt * LRt_inv == sp.eye(5)

    # Therefore, for ANY shell-1 gradient g in Q^5, the UNIQUE canonical S_5-equivariant lift
    # dw in row(R) solving L * dw + g = 0 is:
    #   dw = R^T * ((1/12)*I_5 - (1/24)*J_5) * g,  i.e., dw_{ab} = (g_a + g_b - sum_{r=0}^4 g_r) / 12.
    x = sp.symbols("x:5")
    X = list(x) + [-sum(x)]
    nodes = [{x[k]: (5 if k == m else -1) for k in range(5)} for m in range(6)]
    canonical_lifts: list[list[str]] = []
    G_tilde: list[sp.Expr] = []
    for i in range(6):
        g_vec = [0] * 6
        poly = sp.Integer(0)
        for j in range(6):
            if j == i:
                continue
            w = tuple(3 if k == i else (1 if k == j else -1) for k in range(6))
            sgn = theta.SIGN[theta.parity(w)]
            poly += sp.Rational(sgn, 24) * sum(a * b for a, b in zip(w, X)) ** 3
            for k in range(6):
                g_vec[k] += 2 * sgn * w[k]
        g_sum5 = sum(g_vec[:5])
        dw = [sp.Rational(g_vec[a] + g_vec[b] - g_sum5, 12) for a, b in E5]
        assert L * sp.Matrix(dw) + sp.Matrix(g_vec[:5]) == sp.zeros(5, 1)
        canonical_lifts.append([str(v) for v in dw])
        corr = sum(-sp.Rational(1, 3) * dw[k] * (X[a] + X[b] + X[5]) ** 3 for k, (a, b) in enumerate(E5))
        G_tilde.append(sp.expand(poly + corr))

    M_tilde = sp.Matrix([[G_tilde[i].subs(nodes[m]) for m in range(6)] for i in range(6)])
    assert M_tilde == -1080 * sp.eye(6)

    return {
        "canonical_lifts_in_row_R": canonical_lifts,
        "identity_L_times_RT": "-12 * I_5 + 4 * J_5",
        "inverse_formula": "dw_{ab} = (g_a + g_b - sum_{r=0}^4 g_r) / 12",
        "node_smoothing_matrix_diag": [-1080] * 6,
    }


def compute() -> dict[str, Any]:
    return {
        "canonical_s5_equivariant_lift": compute_canonical_s5_equivariant_lift(),
        "hafnian_tangent_cone_at_D5": compute_hafnian_tangent_cone(),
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
