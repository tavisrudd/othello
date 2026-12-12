"""Explicit 10-variable convergent theta chart on the Segre R10 Voronoi cone of A_5^Vor."""
from __future__ import annotations

import argparse
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
from typing import Any

import sympy as sp
from sympy.polys.matrices import DomainMatrix

# The 10 R10 vanishing-cycle vectors in Z^5 (standard realization, arXiv:2507.15704v4 Prop 9.3).
R10_VECTORS: list[tuple[int, ...]] = [
    (1, 0, 0, 0, 0),
    (0, 1, 0, 0, 0),
    (0, 0, 1, 0, 0),
    (0, 0, 0, 1, 0),
    (0, 0, 0, 0, 1),
    (-1, 1, 0, 0, 1),
    (1, -1, 1, 0, 0),
    (0, 1, -1, 1, 0),
    (0, 0, 1, -1, 1),
    (1, 0, 0, 1, -1),
]

# Single-triangle binary phase graph D_triangle = {(0,1), (0,3), (1,3)} with odd characteristic a = b = 1_5.
TRIANGLE_EDGES = [(0, 1), (0, 3), (1, 3)]
TRIANGLE_DEG = [2, 2, 0, 2, 0]


def sign_r10(w: tuple[int, ...]) -> int:
    n = [(z - 1) // 2 for z in w]
    e4 = (
        2 * sum(n[i] * n[j] for i, j in TRIANGLE_EDGES)
        + sum(TRIANGLE_DEG[i] * n[i] for i in range(5))
        + 2 * sum(n)
    ) % 4
    assert e4 in (0, 2)
    return 1 if e4 == 0 else -1


def compute() -> dict[str, Any]:
    upper = [(i, j) for i in range(5) for j in range(i, 5)]
    M_sym = sp.Matrix([[v[i] * v[j] for i, j in upper] for v in R10_VECTORS])
    assert int(M_sym.rank()) == 10
    pivs = M_sym.rref()[1]
    free_cols = [k for k in range(15) if k not in pivs]
    assert len(free_cols) == 5

    # Enumerate shell 0 (total s-degree 0) and shell 1 (total s-degree 1) in (2Z+1)^5.
    # For total degree <= 1, |w_i| = |v_i . w| <= 3 for i=0..4, so w in {-3, -1, 1, 3}^5.
    shell0: list[tuple[int, ...]] = []
    shell1: list[list[tuple[int, ...]]] = [[] for _ in range(10)]
    for w in product((-3, -1, 1, 3), repeat=5):
        exps = [(sum(a * b for a, b in zip(v, w)) ** 2 - 1) // 8 for v in R10_VECTORS]
        tot = sum(exps)
        if tot == 0:
            shell0.append(w)
        elif tot == 1:
            shell1[exps.index(1)].append(w)

    assert len(shell0) == 12
    assert [len(s) for s in shell1] == [2] * 10
    pairs = [w for w in shell0 if w[0] == 1]
    assert len(pairs) == 6
    pair_signs = [sign_r10(w) for w in pairs]

    # 1. Verify leading gradient vanishes and leading cubic is the 10-nodal Segre cubic Y_0.
    assert [sum(s * w[i] for s, w in zip(pair_signs, pairs)) for i in range(5)] == [0] * 5
    x = sp.symbols("x:5")
    # Theta_3(x, 0) = (1/48) * sum_{w in shell0} eps(w) * (w . x)^3 = (1/24) * sum_{pairs} eps(w) * (w . x)^3
    F_seg = sp.expand(sum(sp.Rational(s, 24) * sum(a * b for a, b in zip(w, x)) ** 3 for s, w in zip(pair_signs, pairs)))
    expected_F = x[0] * x[1] * x[3] + x[0] * x[2] * x[3] + x[0] * x[2] * x[4] + x[1] * x[2] * x[4] + x[1] * x[3] * x[4]
    assert F_seg == expected_F or F_seg == -expected_F

    grad_seg = [sp.diff(F_seg, z) for z in x]
    hess_seg = sp.Matrix([[sp.diff(F_seg, a, b) for b in x] for a in x])
    for v in R10_VECTORS:
        sub = {x[i]: v[i] for i in range(5)}
        assert F_seg.subs(sub) == 0
        assert all(g.subs(sub) == 0 for g in grad_seg)
        assert int(hess_seg.subs(sub).rank()) == 4

    # 2. Exact 5x5 initial gradient Jacobian on the 5 complementary symmetric phase directions.
    # Varying Omega by dOmega multiplies eps(w) by 1 + c_w where c_w = (pi*i/4) * w^T dOmega w.
    # Parametrize dOmega by the 5 free_cols entries in Sym^2: Q_col(w) = w[a]*w[b] * (2 if a != b else 1).
    J_5x5 = sp.Matrix(
        [
            [
                sum(
                    pair_signs[r]
                    * (pairs[r][upper[col][0]] * pairs[r][upper[col][1]] * (2 if upper[col][0] != upper[col][1] else 1))
                    * pairs[r][i]
                    for r in range(6)
                )
                for col in free_cols
            ]
            for i in range(5)
        ]
    )
    det_J = int(J_5x5.det())
    assert int(J_5x5.rank()) == 5 and abs(det_J) == 32768  # 2^15 -> unit at every odd prime p >= 3!
    J_inv = J_5x5.inv()

    # 3. Compute exact first-order phase lifts delta_P^{(k)} and true first-order cubics G_tilde_k (k=0..9).
    G_tilde: list[sp.Expr] = []
    first_order_phase_lifts: list[list[str]] = []
    for k in range(10):
        # Shell-1 gradient for s_k (using paired w and -w -> factor 2, matching pairs convention in J_5x5)
        w_pos = next(w for w in shell1[k] if sum(a * b for a, b in zip(R10_VECTORS[k], w)) == 3)
        s_pos = sign_r10(w_pos)
        g_shell1 = sp.Matrix([s_pos * w_pos[i] for i in range(5)])
        dP = -J_inv * g_shell1
        first_order_phase_lifts.append([str(sp.Rational(val)) for val in dP])

        # Verify total gradient at order s_k vanishes identically:
        assert J_5x5 * dP + g_shell1 == sp.zeros(5, 1)

        # True first-order cubic derivative dTheta_3/ds_k|_{s=0}:
        # Shell-1 contribution: (s_pos / 24) * (w_pos . x)^3
        # Shell-0 phase-lift contribution: sum_{r=0}^5 (pair_signs[r] / 24) * (sum_m dP[m] * Q_m(pairs[r])) * (pairs[r] . x)^3
        poly = sp.Rational(s_pos, 24) * sum(a * b for a, b in zip(w_pos, x)) ** 3
        for r in range(6):
            q_val = sum(
                dP[m]
                * (
                    pairs[r][upper[free_cols[m]][0]]
                    * pairs[r][upper[free_cols[m]][1]]
                    * (2 if upper[free_cols[m]][0] != upper[free_cols[m]][1] else 1)
                )
                for m in range(5)
            )
            poly += sp.Rational(pair_signs[r], 24) * q_val * sum(a * b for a, b in zip(pairs[r], x)) ** 3
        G_tilde.append(sp.expand(poly))

    # 4. Exact 10x10 node-smoothing matrix M_tilde_{k, m} = G_tilde_k(v_m): MUST BE EXACTLY DIAGONAL WITH +-1!
    M_10 = sp.Matrix([[G_tilde[k].subs({x[i]: R10_VECTORS[m][i] for i in range(5)}) for m in range(10)] for k in range(10)])
    assert M_10.is_diagonal()
    diag_entries = [int(M_10[k, k]) for k in range(10)]
    assert all(v in (-1, 1) for v in diag_entries)

    # 5. Full 10-dimensional Kodaira-Spencer surjectivity in H^0(P^4, O(3)) (dim 35 = 25 + 10):
    mons = [sp.prod(x[i] for i in t) for t in combinations_with_replacement(range(5), 3)]
    assert len(mons) == 35

    def to_vec(p: sp.Expr, scale: int = 1) -> list[int]:
        P = sp.Poly(sp.expand(scale * p), *x)
        return [int(P.coeff_monomial(m)) for m in mons]

    def zz_rank(rows: list[list[int]]) -> int:
        return int(DomainMatrix([[sp.ZZ(v) for v in row] for row in rows], (len(rows), 35), sp.ZZ).rank())

    orbit_vecs = [to_vec(x[a] * sp.diff(F_seg, x[b])) for a in range(5) for b in range(5)]
    # Clear common denominator (24 * 32768 = 786432, actually dP has denom dividing 32, so 768 suffices; compute exact lcm)
    from math import lcm
    from functools import reduce

    smooth_vecs: list[list[int]] = []
    for p in G_tilde:
        P = sp.Poly(p, *x)
        den = reduce(lcm, [int(sp.fraction(c)[1]) for c in P.coeffs()], 1)
        smooth_vecs.append(to_vec(p, scale=den))

    rk_orbit = zz_rank(orbit_vecs)
    rk_full = zz_rank(orbit_vecs + smooth_vecs)
    assert (rk_orbit, rk_full) == (25, 35)

    return {
        "complementary_phase_entries": [list(upper[col]) for col in free_cols],
        "first_order_phase_lifts": first_order_phase_lifts,
        "jacobian_5x5_det": det_J,
        "kodaira_spencer_ranks": {
            "gl5_orbit": rk_orbit,
            "gl5_orbit_plus_10_smoothings": rk_full,
            "total_cubic_space": 35,
        },
        "leading_cubic": str(F_seg),
        "node_smoothing_10x10_diagonal": diag_entries,
        "node_smoothing_10x10_is_diagonal": True,
        "r10_vectors": [list(v) for v in R10_VECTORS],
        "shell0_count": len(shell0),
        "shell1_counts_per_variable": [len(s) for s in shell1],
        "triangle_phase_edges": [list(e) for e in TRIANGLE_EDGES],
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
