"""Level 3 upgrade for C1439: multivariable 10-dim toroidal chart on I_5 subset A_5^Vor at the 6-nodal boundary."""
from __future__ import annotations

import argparse
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path
from typing import Any

import sympy as sp

import theta


def compute() -> dict[str, Any]:
    x = sp.symbols("x:5")
    X = list(x) + [-sum(x)]
    E5 = list(combinations(range(5), 2))
    c_poly = sp.expand(
        sum(
            theta.C(i, j) * theta.C(j, k) * theta.C(k, i) * X[i] * X[j] * X[k]
            for i, j, k in combinations(range(6), 3)
        )
    )

    # 1. Verify all 6 marked points v_m = 6 e_m - 1_6 are ordinary double points (nodes) of c = 0.
    nodes = [{x[k]: (5 if k == m else -1) for k in range(5)} for m in range(6)]
    grad_c = [sp.diff(c_poly, z) for z in x]
    hess_c = sp.Matrix([[sp.diff(c_poly, a, b) for b in x] for a in x])
    node_hess_ranks: list[int] = []
    for m, pt in enumerate(nodes):
        assert c_poly.subs(pt) == 0
        assert all(g.subs(pt) == 0 for g in grad_c)
        # On projective space P^4, Hessian of a homogeneous cubic at a singular point has nullspace spanned by the point itself,
        # so an ordinary double point (nondegenerate tangent quadric cone) has Hessian rank 4.
        rk = int(hess_c.subs(pt).rank())
        assert rk == 4
        node_hess_ranks.append(rk)

    # 2. First-order cubic deformations G_i(x) = (d Theta_3 / d t_i)|_{t=0} for independent t_0,...,t_5.
    # For each i in 0..5, the 5 vectors w = 2u with w_i = 3, w_j = 1 (j != i), others -1
    # contribute (sgn(w)/24) * (w . X)^3 (pairing w and -w).
    G_polys: list[sp.Expr] = []
    G_grads: list[list[int]] = []
    for i in range(6):
        poly = sp.Integer(0)
        grad_vec = [0] * 6
        for j in range(6):
            if j == i:
                continue
            w = tuple(3 if k == i else (1 if k == j else -1) for k in range(6))
            sgn = theta.SIGN[theta.parity(w)]
            poly += sp.Rational(sgn, 24) * sum(a * b for a, b in zip(w, X)) ** 3
            for k in range(6):
                grad_vec[k] += 2 * sgn * w[k]  # twice the gradient vector (paired w and -w)
        G_polys.append(sp.expand(poly))
        G_grads.append(grad_vec)

    # 3. Exact first-order multivariable phase lift over Q: solve g_0(delta_w^{(i)}) + G_grads[i][:5] = 0
    # using the fixed rank-5 initial Jacobian J_k = 2 - 4 * 1_{k in e} (fixing 5 free columns to 0).
    chosen_cols = (0, 1, 2, 3, 4)
    J_mat = sp.Matrix([[2 - 4 * int(r in E5[col]) for col in chosen_cols] for r in range(5)])
    assert int(J_mat.rank()) == 5
    J_inv = J_mat.inv()
    first_order_lifts: list[list[str]] = []
    G_tilde_polys: list[sp.Expr] = []
    for i in range(6):
        rhs = -sp.Matrix(G_grads[i][:5])
        sol = J_inv * rhs
        dw = [sp.Rational(0)] * 10
        for col, val in zip(chosen_cols, sol):
            dw[col] = sp.Rational(val)
        # Verify all 6 gradient coordinates vanish identically at order t_i!
        tot = sum(dw)
        g_lin = [2 * tot - 4 * sum(dw[k] for k, e in enumerate(E5) if r in e) for r in range(5)]
        g_lin.append(-sum(g_lin))
        assert [g_lin[k] + G_grads[i][k] for k in range(6)] == [0] * 6
        first_order_lifts.append([str(val) for val in dw])
        # True first-order cubic tangent cone derivative includes the shell-0 phase-lift correction
        # (dw does NOT have zero row sums, so its shell-0 cubic adjusts node evaluations!).
        corr = sum(-sp.Rational(1, 3) * dw[k] * (X[a] + X[b] + X[5]) ** 3 for k, (a, b) in enumerate(E5))
        G_tilde_polys.append(sp.expand(G_polys[i] + corr))

    # 4. TRUE 6x6 node-smoothing matrix M_tilde_{i,m} = G_tilde_i(v_m) = -1080 * I_6 (EXACTLY DIAGONAL!).
    M_tilde = sp.Matrix([[G_tilde_polys[i].subs(nodes[m]) for m in range(6)] for i in range(6)])
    assert M_tilde == -1080 * sp.eye(6)
    det_M = int(M_tilde.det())
    assert det_M == (-1080) ** 6

    # 5. Full 10-dimensional Kodaira-Spencer rank in H^0(P^4, O(3)) (dim 35) using true G_tilde_polys:
    # gl_5 * c has dim 25; + 4 boundary deformations = 29; + 6 independent smoothings = 35.
    mons = [sp.prod(x[i] for i in t) for t in combinations_with_replacement(range(5), 3)]
    assert len(mons) == 35

    def to_vec(p: sp.Expr, scale: int = 1) -> list[int]:
        P = sp.Poly(sp.expand(scale * p), *x)
        return [int(P.coeff_monomial(m)) for m in mons]

    orbit_vecs = [to_vec(x[a] * sp.diff(c_poly, x[b])) for a in range(5) for b in range(5)]
    R = sp.Matrix(5, 10, lambda i, j: int(i in E5[j]))
    boundary_vecs = [
        to_vec(-sum(a[k] * X[i] * X[j] * (X[i] + X[j] + 2 * X[5]) for k, (i, j) in enumerate(E5)))
        for a in R.nullspace()
    ]
    smooth_vecs = [to_vec(g, scale=24) for g in G_tilde_polys]

    from sympy.polys.matrices import DomainMatrix

    def zz_rank(rows: list[list[int]]) -> int:
        return int(DomainMatrix([[sp.ZZ(v) for v in row] for row in rows], (len(rows), 35), sp.ZZ).rank())

    rk_orbit = zz_rank(orbit_vecs)
    rk_orbit_boundary = zz_rank(orbit_vecs + boundary_vecs)
    rk_full = zz_rank(orbit_vecs + boundary_vecs + smooth_vecs)
    assert (rk_orbit, rk_orbit_boundary, rk_full) == (25, 29, 35)

    return {
        "adjusted_phase_columns": list(chosen_cols),
        "first_order_multivariable_phase_lifts": first_order_lifts,
        "kodaira_spencer_ranks": {
            "gl5_orbit": rk_orbit,
            "gl5_orbit_plus_4_boundary": rk_orbit_boundary,
            "gl5_orbit_plus_4_boundary_plus_6_smoothings": rk_full,
            "total_cubic_space": 35,
        },
        "node_hessian_ranks": node_hess_ranks,
        "node_smoothing_det": det_M,
        "node_smoothing_matrix": [[int(M_tilde[i, j]) for j in range(6)] for i in range(6)],
        "node_smoothing_rank": 6,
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
