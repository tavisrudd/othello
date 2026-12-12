"""Certify the full Sp_10(Z) lifts of S_6 = Aut(Y_0) on the 15-dim (s, alpha) R10 Voronoi chart,
preserving BOTH halves of the odd characteristic (a, b) = (1_5, 1_5) mod 2, fixing (s, alpha) = (0, 0),
and giving the exact action on all 10 smoothing and 5 transverse coordinates.
"""
from __future__ import annotations

import argparse
from itertools import product
import json
from pathlib import Path
from typing import Any

import sympy as sp

import level20_fricke_r10_duality as L20
import segre_r10_voronoi_chart as R10


def compute() -> dict[str, Any]:
    V = R10.R10_VECTORS
    shell0 = [w for w in product((-1, 1), repeat=5) if all(abs(sum(a * b for a, b in zip(v, w))) == 1 for v in V)]
    pairs = [w for w in shell0 if w[0] == 1]
    signs = [L20.eps_D5(w) for w in pairs]
    assert signs == [R10.sign_r10(w) for w in pairs]
    U6 = [tuple(s * z for z in w) for s, w in zip(signs, pairs)]
    assert [sum(u[i] for u in U6) for i in range(5)] == [0] * 5

    B5 = sp.Matrix(U6[:5])
    assert int(B5.det()) == 16

    V_lookup: dict[tuple[int, ...], int] = {}
    for k, v in enumerate(V):
        V_lookup[v] = k
        V_lookup[tuple(-a for a in v)] = k

    # Unimodular Z-basis B15 of Sym^2(Z^5) = Span(v_k v_k^T) + Span(E_1..E_5)
    upper = [(i, j) for i in range(5) for j in range(i, 5)]
    M_r10 = sp.Matrix([[v[i] * v[j] for i, j in upper] for v in V])
    _, pivots = M_r10.rref()
    free_cols = [c for c in range(15) if c not in pivots]
    assert len(free_cols) == 5

    cols = [[v[i] * v[j] for i, j in upper] for v in V]
    for fc in free_cols:
        col = [0] * 15
        col[fc] = 1
        cols.append(col)
    B15 = sp.Matrix(cols).T
    assert int(B15.det()) in (-1, 1)
    B15_inv = B15.inv()

    D5 = sp.Matrix(5, 5, lambda i, j: 1 if (i, j) in L20.D5 or (j, i) in L20.D5 else 0)
    J10 = sp.BlockMatrix([[sp.zeros(5, 5), sp.eye(5)], [-sp.eye(5), sp.zeros(5, 5)]]).as_explicit()
    one = sp.ones(5, 1)

    gens = {
        "transposition_01": [1, 0, 2, 3, 4, 5],
        "six_cycle_012345": [1, 2, 3, 4, 5, 0],
    }

    gen_certs: dict[str, Any] = {}
    for name, pi in gens.items():
        B5_pi = sp.Matrix([U6[pi[i]] for i in range(5)])
        M = B5.inv() * B5_pi
        assert all(x.is_integer for x in M)
        det_M = int(M.det())
        assert det_M in (-1, 1)
        for j in range(6):
            assert tuple(int(x) for x in (sp.Matrix([U6[j]]) * M)) == U6[pi[j]]

        perm: list[int] = []
        for v in V:
            mv = tuple(int(x) for x in (M * sp.Matrix(v)))
            assert mv in V_lookup
            perm.append(V_lookup[mv])
        assert sorted(perm) == list(range(10))

        # Construct explicit compensating symmetric integer translation S_M so that:
        # (1) gamma_M = [[M, S_M M^{-T}], [0, M^{-T}]] in Sp_10(Z) preserves BOTH a=1_5 and b=1_5 mod 2;
        # (2) (1/2)(M D_5 M^T - D_5) + S_M = sum_{k=1}^{10} delta_k v_k v_k^T with delta_k in {0, 1/2} (fixing alpha=0!).
        diff_half = sp.Rational(1, 2) * (M * D5 * M.T - D5)
        found: tuple[tuple[int, ...], sp.Matrix] | None = None
        for bits in product((0, 1), repeat=10):
            S_cand = (
                sum((sp.Rational(bits[k], 2) * sp.Matrix(V[k]) * sp.Matrix(V[k]).T for k in range(10)), sp.zeros(5, 5))
                - diff_half
            )
            if all(x.is_integer for x in S_cand):
                diag_S = sp.Matrix([int(S_cand[i, i]) for i in range(5)])
                b_new = (M * one + diag_S - S_cand * one).applyfunc(lambda x: int(x) % 2)
                if list(b_new) == [1, 1, 1, 1, 1]:
                    found = (bits, S_cand)
                    break
        assert found is not None
        delta_bits, S_M = found

        A, B, C, D = M, S_M * M.inv().T, sp.zeros(5, 5), M.inv().T
        gamma_M = sp.BlockMatrix([[A, B], [C, D]]).as_explicit()
        assert all(x.is_integer for x in gamma_M)
        assert gamma_M.T * J10 * gamma_M == J10

        # Exact Igusa characteristic check for BOTH a and b:
        diag_CDT = sp.Matrix([int((C * D.T)[i, i]) for i in range(5)])
        diag_ABT = sp.Matrix([int((A * B.T)[i, i]) for i in range(5)])
        a_new = [int(x) % 2 for x in (D * one - C * one + diag_CDT)]
        b_new = [int(x) % 2 for x in (-B * one + A * one + diag_ABT)]
        assert a_new == [1, 1, 1, 1, 1] and b_new == [1, 1, 1, 1, 1]

        # Exact action of M on the 5 transverse coordinates: M E_m M^T = sum_k ell_{k,m} v_k v_k^T + sum_r L_{r,m} E_r
        ell_mat = sp.zeros(10, 5)
        L_M = sp.zeros(5, 5)
        for m, fc in enumerate(free_cols):
            i0, j0 = upper[fc]
            E = sp.zeros(5, 5)
            E[i0, j0] = 1
            E[j0, i0] = 1
            img = M * E * M.T
            coords = B15_inv * sp.Matrix([img[i, j] for i, j in upper])
            for k in range(10):
                ell_mat[k, m] = coords[k]
            for r in range(5):
                L_M[r, m] = coords[10 + r]
        assert all(x.is_integer for x in L_M) and int(L_M.det()) in (-1, 1)
        assert all(x.is_integer for x in ell_mat)

        gen_certs[name] = {
            "det_M": det_M,
            "matrix_M_in_GL5_Z": [[int(M[i, j]) for j in range(5)] for i in range(5)],
            "compensating_translation_S_M": [[int(S_M[i, j]) for j in range(5)] for i in range(5)],
            "gamma_M_in_Sp10_Z": True,
            "preserves_both_a_and_b_eq_1_5": True,
            "origin_shift_2delta_bits": list(delta_bits),
            "transverse_linear_map_L_M": [[int(L_M[i, j]) for j in range(5)] for i in range(5)],
            "det_L_M": int(L_M.det()),
            "smoothing_unit_exponent_matrix_ell_M": [[int(ell_mat[i, j]) for j in range(5)] for i in range(10)],
            "perm_on_10_nodes": perm,
            "perm_on_6_linear_forms": pi,
        }

    # Verify the two permutations on 10 nodes generate S_6 (order 720)
    p1 = gen_certs["transposition_01"]["perm_on_10_nodes"]
    p2 = gen_certs["six_cycle_012345"]["perm_on_10_nodes"]
    group: set[tuple[int, ...]] = {tuple(range(10))}
    frontier = [tuple(range(10))]
    while frontier:
        cur = frontier.pop()
        for g in (p1, p2):
            nxt = tuple(g[cur[i]] for i in range(10))
            if nxt not in group:
                group.add(nxt)
                frontier.append(nxt)
    assert len(group) == 720

    return {
        "det_B15_Sym2_Z_basis": int(B15.det()),
        "free_cols_Sym2": free_cols,
        "generators": gen_certs,
        "group_order_on_10_nodes": len(group),
        "signed_shell0_vectors": [list(u) for u in U6],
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
