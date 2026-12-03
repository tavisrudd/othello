#!/usr/bin/env python3
"""Exact computational verification of the General Balancing Lemma.

Checks:
1. Two elliptic curves with multiple isogenies (all multidegrees + disjointness
   of balancing polyhedra for (2,0) and (0,2)).
2. Three non-CM elliptic curves with several isogenies, dim Y = 1 and dim Y = 2,
   across all nonzero multidegrees.
3. CM elliptic curves with unequal conductors (Q(i) and Q(sqrt(-3))) and
   genuinely non-rational CM homomorphisms, verifying J-invariance and balancing
   by purely integer diagonal isogenies across multiple multidegrees.
4. Mixed-dimension product S x E_1 x E_2 (non-split abelian surface S isogenous
   to E^2, plus two elliptic curves) across all nonzero multidegrees.
5. Product of three mutually isogenous simple abelian surfaces S_1 x S_2 x S_3
   with CM by Q(zeta_5) (no elliptic curve factors), dim Y = 2 and dim Y = 4,
   verifying M_{zeta_5}-invariance and balancing across all nonzero multidegrees.
6. Paper A's four-slot trivalent example (ex:trivalent) with unbalanced scalings,
   verifying exact agreement with Paper A's Lemma lem:balancing.
7. Direct local-lemma negative-cycle descent tests (s = 3 and s = 4 cycles with
   competing permutations) and a deterministic sweep of 60 lattice/sublattice
   configurations across block sizes, ranks, primes, and all nonzero multidegrees.

Usage:
  python3 notes/C1324/balancing-general/verify_balancing.py          # write results.json
  python3 notes/C1324/balancing-general/verify_balancing.py --check  # verify against results.json
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


# ---------------------------------------------------------------------------
# Exact integer and rational linear algebra
# ---------------------------------------------------------------------------

def gcd_list(vals: list[int]) -> int:
    g = 0
    for v in vals:
        g = math.gcd(g, abs(v))
    return g


def lcm_list(vals: list[int]) -> int:
    res = 1
    for v in vals:
        v = abs(v)
        if v:
            res = res * v // math.gcd(res, v)
    return res


def prime_factors(n: int) -> list[int]:
    n = abs(n)
    if n <= 1:
        return []
    ps: list[int] = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            ps.append(d)
            while n % d == 0:
                n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        ps.append(n)
    return ps


def vp(x: Fraction | int, p: int) -> int | None:
    fx = Fraction(x)
    if fx == 0:
        return None
    n, d = abs(fx.numerator), fx.denominator
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


def det_int(mat: list[list[int]]) -> int:
    """Exact fraction-free Bareiss determinant for an integer matrix."""
    n = len(mat)
    if n == 0:
        return 1
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    A = [row[:] for row in mat]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap_row = None
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    swap_row = i
                    break
            if swap_row is None:
                return 0
            A[k], A[swap_row] = A[swap_row], A[k]
            sign = -sign
        pivot = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * pivot - A[i][k] * A[k][j]) // prev_pivot
        prev_pivot = pivot
    return sign * A[n - 1][n - 1]


def det_frac(mat: list[list[Fraction]]) -> Fraction:
    n = len(mat)
    if n == 0:
        return Fraction(1)
    # Clear row denominators to use Bareiss det_int
    int_rows: list[list[int]] = []
    denom_prod = 1
    for row in mat:
        d = lcm_list([Fraction(x).denominator for x in row])
        denom_prod *= d
        int_rows.append([int(Fraction(x) * d) for x in row])
    return Fraction(det_int(int_rows), denom_prod)


def inv_frac(mat: list[list[Fraction | int]]) -> list[list[Fraction]]:
    n = len(mat)
    aug = [
        [Fraction(mat[i][j]) for j in range(n)]
        + [Fraction(1 if i == j else 0) for j in range(n)]
        for i in range(n)
    ]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if aug[r][col] != 0:
                piv = r
                break
        if piv is None:
            raise ValueError("Singular matrix in inv_frac")
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        aug[col] = [x / pv for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [aug[r][j] - fac * aug[col][j] for j in range(2 * n)]
    return [row[n:] for row in aug]


def matmul_frac(A: list[list[Fraction | int]], B: list[list[Fraction | int]]) -> list[list[Fraction]]:
    m, k, n = len(A), len(B), len(B[0])
    return [
        [sum(Fraction(A[i][t]) * Fraction(B[t][j]) for t in range(k)) for j in range(n)]
        for i in range(m)
    ]


def matmul_int(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    m, k, n = len(A), len(B), len(B[0])
    return [
        [sum(A[i][t] * B[t][j] for t in range(k)) for j in range(n)]
        for i in range(m)
    ]


def transpose(A: list[list[Any]]) -> list[list[Any]]:
    if not A:
        return []
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def solve_right(U: list[list[Fraction | int]], W: list[list[Fraction | int]]) -> list[list[Fraction]] | None:
    """Solve U * R = W for R (full column rank U), or return None if inconsistent."""
    N, m = len(U), len(U[0])
    k = len(W[0])
    # Find m pivot rows of U
    aug = [[Fraction(U[i][j]) for j in range(m)] + [Fraction(W[i][j]) for j in range(k)] for i in range(N)]
    piv_row = 0
    for col in range(m):
        found = None
        for r in range(piv_row, N):
            if aug[r][col] != 0:
                found = r
                break
        if found is None:
            return None
        aug[piv_row], aug[found] = aug[found], aug[piv_row]
        pv = aug[piv_row][col]
        aug[piv_row] = [x / pv for x in aug[piv_row]]
        for r in range(N):
            if r != piv_row and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [aug[r][j] - fac * aug[piv_row][j] for j in range(m + k)]
        piv_row += 1
    for r in range(m, N):
        if any(aug[r][m + j] != 0 for j in range(k)):
            return None
    return [aug[r][m:] for r in range(m)]


def smith_normal_form(A_in: list[list[int]]) -> tuple[list[list[int]], list[list[int]], list[int]]:
    """Compute P_inv, Q, diag such that A_in * Q = P_inv * S (so P * A_in * Q = S).

    P_inv in GL_N(Z), Q in GL_m(Z), diag = non-negative diagonal entries with d_0 | d_1 | ...
    """
    N = len(A_in)
    m = len(A_in[0])
    A = [row[:] for row in A_in]
    P_inv = [[1 if i == j else 0 for j in range(N)] for i in range(N)]
    Q = [[1 if i == j else 0 for j in range(m)] for i in range(m)]

    def swap_rows(i: int, j: int) -> None:
        if i == j:
            return
        A[i], A[j] = A[j], A[i]
        for r in range(N):
            P_inv[r][i], P_inv[r][j] = P_inv[r][j], P_inv[r][i]

    def swap_cols(i: int, j: int) -> None:
        if i == j:
            return
        for r in range(N):
            A[r][i], A[r][j] = A[r][j], A[r][i]
        for r in range(m):
            Q[r][i], Q[r][j] = Q[r][j], Q[r][i]

    def neg_row(i: int) -> None:
        A[i] = [-x for x in A[i]]
        for r in range(N):
            P_inv[r][i] = -P_inv[r][i]

    def add_row(dst: int, src: int, q: int) -> None:
        # R_dst += q * R_src  =>  P_inv[:, src] -= q * P_inv[:, dst]
        if q == 0:
            return
        for c in range(m):
            A[dst][c] += q * A[src][c]
        for r in range(N):
            P_inv[r][src] -= q * P_inv[r][dst]

    def add_col(dst: int, src: int, q: int) -> None:
        # C_dst += q * C_src  =>  Q[:, dst] += q * Q[:, src]
        if q == 0:
            return
        for r in range(N):
            A[r][dst] += q * A[r][src]
        for r in range(m):
            Q[r][dst] += q * Q[r][src]

    k = 0
    lim = min(N, m)
    while k < lim:
        # Find smallest nonzero abs entry in submatrix [k:, k:]
        best = None
        for i in range(k, N):
            for j in range(k, m):
                val = abs(A[i][j])
                if val > 0 and (best is None or val < best[0]):
                    best = (val, i, j)
        if best is None:
            break
        _, bi, bj = best
        swap_rows(k, bi)
        swap_cols(k, bj)
        if A[k][k] < 0:
            neg_row(k)
        while True:
            # Eliminate col k below k
            changed = False
            for i in range(k + 1, N):
                if A[i][k] != 0:
                    q = A[i][k] // A[k][k]
                    add_row(i, k, -q)
                    if A[i][k] != 0:
                        swap_rows(k, i)
                        if A[k][k] < 0:
                            neg_row(k)
                        changed = True
                        break
            if changed:
                continue
            # Eliminate row k right of k
            for j in range(k + 1, m):
                if A[k][j] != 0:
                    q = A[k][j] // A[k][k]
                    add_col(j, k, -q)
                    if A[k][j] != 0:
                        swap_cols(k, j)
                        if A[k][k] < 0:
                            neg_row(k)
                        changed = True
                        break
            if changed:
                continue
            # Check divisibility of submatrix [k+1:, k+1:]
            bad = None
            piv = A[k][k]
            for i in range(k + 1, N):
                for j in range(k + 1, m):
                    if A[i][j] % piv != 0:
                        bad = (i, j)
                        break
                if bad is not None:
                    break
            if bad is not None:
                add_row(k, bad[0], 1)
                continue
            break
        k += 1

    diag = [A[i][i] for i in range(lim)]
    return P_inv, Q, diag


def saturate_basis(A_rat: list[list[Fraction | int]]) -> tuple[list[list[int]], list[list[Fraction]]]:
    """Given full-column-rank N x m rational matrix A_rat, compute:
    - U: N x m integer matrix whose columns form a Z-basis of (Q-colspan A_rat) cap Z^N
    - M: m x m rational matrix with A_rat = U * M and det(M) > 0.
    """
    N = len(A_rat)
    m = len(A_rat[0])
    denom = lcm_list([Fraction(A_rat[i][j]).denominator for i in range(N) for j in range(m)])
    A_int = [[int(Fraction(A_rat[i][j]) * denom) for j in range(m)] for i in range(N)]
    P_inv, Q, diag = smith_normal_form(A_int)
    assert len(diag) == m and all(d > 0 for d in diag), "Matrix does not have full column rank"
    U = [[P_inv[i][j] for j in range(m)] for i in range(N)]
    M = solve_right(U, A_rat)
    assert M is not None
    dM = det_frac(M)
    assert dM != 0
    if dM < 0:
        for i in range(N):
            U[i][0] = -U[i][0]
        M[0] = [-x for x in M[0]]
    # Verify saturation via SNF of U
    _, _, diag_u = smith_normal_form(U)
    assert diag_u == [1] * m, f"Saturation check failed: {diag_u}"
    return U, M


def lattice_index_cols(mat_int: list[list[int]]) -> int:
    """Given m x N integer matrix of full row rank m, return [Z^m : Z-colspan(mat_int)]."""
    _, _, diag = smith_normal_form(mat_int)
    res = 1
    for d in diag:
        res *= d
    return res


# ---------------------------------------------------------------------------
# Plucker coordinates and Local Lemma (Theorem C)
# ---------------------------------------------------------------------------

def block_ranges(blocks: list[int]) -> list[tuple[int, int]]:
    out = []
    pos = 0
    for b in blocks:
        out.append((pos, pos + b))
        pos += b
    return out


def row_to_block(blocks: list[int]) -> list[int]:
    out = []
    for idx, b in enumerate(blocks):
        out.extend([idx] * b)
    return out


def plucker_coords(U: list[list[int]], blocks: list[int]) -> dict[tuple[int, ...], dict[tuple[int, ...], int]]:
    """Compute all nonzero Plucker coordinates grouped by multidegree d."""
    N = len(U)
    m = len(U[0])
    r = len(blocks)
    r2b = row_to_block(blocks)
    by_deg: dict[tuple[int, ...], dict[tuple[int, ...], int]] = {}
    for J in itertools.combinations(range(N), m):
        sub = [U[row] for row in J]
        val = det_int(sub)
        if val != 0:
            wt = [0] * r
            for row in J:
                wt[r2b[row]] += 1
            wt_t = tuple(wt)
            by_deg.setdefault(wt_t, {})[J] = val
    return by_deg


def local_balancing_at_p(
    U: list[list[int]],
    blocks: list[int],
    d: tuple[int, ...],
    p: int,
    by_deg: dict[tuple[int, ...], dict[tuple[int, ...], int]],
) -> dict[str, Any]:
    """Execute the Local Lemma (valuated Rado with capacities) at prime p."""
    r = len(blocks)
    m = sum(d)
    d_coords = by_deg[d]
    # 1. Pick minimizing basis B of weight d (least p-adic valuation of det)
    best_J: tuple[int, ...] | None = None
    best_val: int | None = None
    for J, val in sorted(d_coords.items()):
        v = vp(val, p)
        assert v is not None
        if best_val is None or v < best_val:
            best_val = v
            best_J = J
    assert best_J is not None and best_val is not None
    m_d = best_val

    # 2. Express all rows of U in the basis B = U[best_J, :]
    #    C = U * B^{-1}, so row a of U = sum_k C[a][k] * row best_J[k] of U
    B_mat = [[Fraction(x) for x in U[row]] for row in best_J]
    B_inv = inv_frac(B_mat)
    C = matmul_frac(U, B_inv)

    ranges = block_ranges(blocks)
    r2b = row_to_block(blocks)
    B_cols_by_block: list[list[int]] = [[] for _ in range(r)]
    for col_idx, row in enumerate(best_J):
        B_cols_by_block[r2b[row]].append(col_idx)

    # 3. Build edge costs c(j -> i)
    edges: list[tuple[int, int, int]] = []
    cost_matrix: list[list[int | None]] = [[None] * r for _ in range(r)]
    for j in range(r):
        a0, a1 = ranges[j]
        for i in range(r):
            if d[i] == 0:
                continue
            min_v: int | None = None
            for a in range(a0, a1):
                for col_idx in B_cols_by_block[i]:
                    v = vp(C[a][col_idx], p)
                    if v is not None and (min_v is None or v < min_v):
                        min_v = v
            if min_v is not None:
                cost_matrix[j][i] = min_v
                edges.append((j, i, min_v))

    # 4. Bellman-Ford from source 0 (edge 0 -> v of cost 0 for all v)
    dist = [0] * r
    for _ in range(r - 1):
        updated = False
        for j, i, c in edges:
            if dist[j] + c < dist[i]:
                dist[i] = dist[j] + c
                updated = True
        if not updated:
            break
    # Verify no negative cycle
    for j, i, c in edges:
        assert dist[j] + c >= dist[i], f"Negative cycle detected at p={p}, d={d}!"

    # Shift to nonnegative with min 0
    min_w = min(dist)
    w = [x - min_w for x in dist]

    # 5. Direct check: p^{w[j] - w[i]} * C[a, b] in Z_p for all j, i, a in block j, b in B_i
    for j in range(r):
        a0, a1 = ranges[j]
        for i in range(r):
            for a in range(a0, a1):
                for col_idx in B_cols_by_block[i]:
                    v = vp(C[a][col_idx], p)
                    if v is not None:
                        assert w[j] - w[i] + v >= 0

    # 6. Tropical Plucker check: v_p(p_J) + <wt(J) - d, w> >= m_d for ALL nonzero J
    for wt_J, coords in by_deg.items():
        shift = sum((wt_J[i] - d[i]) * w[i] for i in range(r))
        for val in coords.values():
            v = vp(val, p)
            assert v is not None and v + shift >= m_d

    return {
        "p": p,
        "m_d": m_d,
        "best_J": list(best_J),
        "w": w,
        "cost_matrix": cost_matrix,
    }


def scale_blocks(U: list[list[int]], blocks: list[int], n: list[int]) -> list[list[int]]:
    r2b = row_to_block(blocks)
    return [[n[r2b[row]] * x for x in U[row]] for row in range(len(U))]


def verify_case(
    name: str,
    U: list[list[int]],
    blocks: list[int],
    multidegrees: list[tuple[int, ...]] | None = None,
    sym_ops: list[tuple[str, list[list[Fraction | int]]]] | None = None,
    record_details: bool = True,
) -> dict[str, Any]:
    """Run full verification of General Balancing Lemma for (U, blocks) on multidegrees."""
    N = len(U)
    m = len(U[0])
    r = len(blocks)
    assert sum(blocks) == N

    # Verify U is saturated
    by_deg = plucker_coords(U, blocks)
    all_minors = [val for coords in by_deg.values() for val in coords.values()]
    assert gcd_list(all_minors) == 1, f"{name}: initial U is not saturated"

    # Verify symmetry / complex-structure operators on U
    if sym_ops:
        for op_name, op_mat in sym_ops:
            prod = matmul_frac(op_mat, U)
            R = solve_right(U, prod)
            assert R is not None, f"{name}: U not invariant under {op_name}"

    if multidegrees is None:
        multidegrees = sorted(by_deg.keys())

    deg_results: list[dict[str, Any]] = []
    for d in multidegrees:
        assert d in by_deg, f"{name}: multidegree {d} has zero projection"
        coords_d = by_deg[d]
        cont_d = gcd_list(list(coords_d.values()))
        sig_primes = prime_factors(cont_d)

        # Solve locally at each p in Sigma
        n = [1] * r
        local_info = []
        for p in sig_primes:
            loc = local_balancing_at_p(U, blocks, d, p, by_deg)
            local_info.append(loc)
            for i in range(r):
                n[i] *= p ** loc["w"][i]

        # Check gcd(n) == 1 and primes of prod(n) subset Sigma
        assert gcd_list(n) == 1
        for ni in n:
            for q in prime_factors(ni):
                assert q in sig_primes

        # Form D_n U and saturate
        DnU = scale_blocks(U, blocks, n)
        U_prime, M_mat = saturate_basis(DnU)
        deg_mu_frac = det_frac(M_mat)
        assert deg_mu_frac.denominator == 1 and deg_mu_frac.numerator > 0
        deg_mu = deg_mu_frac.numerator

        # Independent degree check via index [Z^m : sum n_i N_i]
        idx_cohom = lattice_index_cols(transpose(DnU))
        assert idx_cohom == deg_mu, f"{name} d={d}: index mismatch {idx_cohom} vs {deg_mu}"

        # Independent Plucker verification of U_prime
        by_deg_prime = plucker_coords(U_prime, blocks)
        all_minors_prime = [val for coords in by_deg_prime.values() for val in coords.values()]
        assert gcd_list(all_minors_prime) == 1

        # Exact scaling ratio check
        n_pow_d = 1
        for i in range(r):
            n_pow_d *= n[i] ** d[i]
        assert Fraction(n_pow_d, deg_mu) == Fraction(1, cont_d)

        # Exact coordinate-by-coordinate check: [Y']_d == [Y]_d / cont([Y]_d) with sign +1
        coords_d_prime = by_deg_prime[d]
        assert set(coords_d_prime.keys()) == set(coords_d.keys())
        for J, val in coords_d.items():
            assert val % cont_d == 0
            assert coords_d_prime[J] == val // cont_d
        assert gcd_list(list(coords_d_prime.values())) == 1

        # Verify symmetry / complex-structure operators preserved on U_prime
        if sym_ops:
            for op_name, op_mat in sym_ops:
                prod_p = matmul_frac(op_mat, U_prime)
                R_p = solve_right(U_prime, prod_p)
                assert R_p is not None, f"{name}: U' not invariant under {op_name}"

        # If some d_i is odd, test sign flip realization -[Y']_d
        odd_flip_checked = False
        odd_slots = [i for i in range(r) if d[i] % 2 == 1]
        if odd_slots:
            i0 = odd_slots[0]
            n_neg = n[:]
            n_neg[i0] = -n_neg[i0]
            DnU_neg = scale_blocks(U, blocks, n_neg)
            U_neg, M_neg = saturate_basis(DnU_neg)
            deg_neg = det_frac(M_neg)
            assert deg_neg == deg_mu
            by_deg_neg = plucker_coords(U_neg, blocks)
            coords_d_neg = by_deg_neg[d]
            for J, val in coords_d.items():
                assert coords_d_neg[J] == -(val // cont_d)
            odd_flip_checked = True

        entry: dict[str, Any] = {
            "d": list(d),
            "content": cont_d,
            "primes": sig_primes,
            "n": n,
            "deg_mu": deg_mu,
            "n_pow_d": n_pow_d,
            "odd_flip_checked": odd_flip_checked,
        }
        if record_details:
            entry["local"] = [
                {"p": loc["p"], "m_d": loc["m_d"], "w": loc["w"], "best_J": loc["best_J"]}
                for loc in local_info
            ]
        deg_results.append(entry)

    out: dict[str, Any] = {
        "name": name,
        "blocks": blocks,
        "rank_H1_Y": m,
        "num_nonzero_multidegrees": len(by_deg),
        "checked_multidegrees": len(deg_results),
        "results": deg_results,
    }
    if record_details:
        out["U"] = U
    return out


# ---------------------------------------------------------------------------
# Builders for geometric abelian subvariety examples
# ---------------------------------------------------------------------------

def build_non_cm_product(T_list: list[list[list[Fraction | int]]], V_mat: list[list[Fraction | int]]) -> list[list[int]]:
    """Build saturated H_1(Y, Z) for Y = psi(E^k) in prod_i E_i (E_i = C / T_i(Z^2)).

    V_mat is r x k rational multiplicity matrix; block (i, j) of the map Q^{2k} -> Q^{2r}
    is v_{ij} * T_i^{-1}.
    """
    r = len(T_list)
    k = len(V_mat[0])
    T_invs = [inv_frac(T) for T in T_list]
    A_rat: list[list[Fraction]] = [[Fraction(0)] * (2 * k) for _ in range(2 * r)]
    for i in range(r):
        Ti_inv = T_invs[i]
        for j in range(k):
            vij = Fraction(V_mat[i][j])
            for a in range(2):
                for b in range(2):
                    A_rat[2 * i + a][2 * j + b] = vij * Ti_inv[a][b]
    U, _ = saturate_basis(A_rat)
    return U


def build_cm_elliptic_product(
    J_ref: list[list[int]],
    T_list: list[list[list[Fraction | int]]],
    V_cm: list[list[tuple[Fraction | int, Fraction | int]]],
) -> tuple[list[list[int]], list[list[Fraction]]]:
    """Build saturated H_1(Y, Z) for Y = psi(E^k) in prod_i E_i where E has CM
    with endomorphism J_ref (2x2 integer matrix), E_i = C / T_i(Z^2), and
    V_cm[i][j] = (a, b) represents a*I + b*J_ref in Q[J_ref].
    Also returns the induced complex-structure / CM operator J_A on H_1(A, Q).
    """
    r = len(T_list)
    k = len(V_cm[0])
    T_invs = [inv_frac(T) for T in T_list]
    A_rat: list[list[Fraction]] = [[Fraction(0)] * (2 * k) for _ in range(2 * r)]
    for i in range(r):
        Ti_inv = T_invs[i]
        for j in range(k):
            a_c, b_c = Fraction(V_cm[i][j][0]), Fraction(V_cm[i][j][1])
            alpha_mat = [
                [a_c + b_c * J_ref[0][0], b_c * J_ref[0][1]],
                [b_c * J_ref[1][0], a_c + b_c * J_ref[1][1]],
            ]
            blk = matmul_frac(Ti_inv, alpha_mat)
            for u in range(2):
                for v in range(2):
                    A_rat[2 * i + u][2 * j + v] = blk[u][v]
    U, _ = saturate_basis(A_rat)

    # Induced operator J_A = diag(T_i^{-1} J_ref T_i)
    J_A: list[list[Fraction]] = [[Fraction(0)] * (2 * r) for _ in range(2 * r)]
    for i in range(r):
        Ji = matmul_frac(matmul_frac(T_invs[i], J_ref), T_list[i])
        for u in range(2):
            for v in range(2):
                J_A[2 * i + u][2 * i + v] = Ji[u][v]
    return U, J_A


def build_mixed_surface_elliptic(
    T_S: list[list[Fraction | int]],
    T_E_list: list[list[list[Fraction | int]]],
    psi_S: list[list[Fraction | int]],  # 2x2 over Q acting on E^2 -> C^2
    psi_E: list[list[Fraction | int]],  # r_E x 2 over Q acting on E^2 -> E_i
) -> list[list[int]]:
    """Build Y = psi(E^2) in S x E_1 x ... x E_{r_E}, where S = C^2 / T_S(Z^4)
    is isogenous to E^2 and E_j = C / T_E_list[j](Z^2).
    """
    r_E = len(T_E_list)
    N = 4 + 2 * r_E
    A_rat: list[list[Fraction]] = [[Fraction(0)] * 4 for _ in range(N)]

    # S block: (psi_S kron I_2) maps Q^4 -> Q^4, then T_S^{-1}
    kron_S: list[list[Fraction]] = [[Fraction(0)] * 4 for _ in range(4)]
    for a in range(2):
        for b in range(2):
            c = Fraction(psi_S[a][b])
            kron_S[2 * a][2 * b] = c
            kron_S[2 * a + 1][2 * b + 1] = c
    S_map = matmul_frac(inv_frac(T_S), kron_S)
    for u in range(4):
        for v in range(4):
            A_rat[u][v] = S_map[u][v]

    # E blocks
    for i in range(r_E):
        Ti_inv = inv_frac(T_E_list[i])
        for j in range(2):
            vij = Fraction(psi_E[i][j])
            for a in range(2):
                for b in range(2):
                    A_rat[4 + 2 * i + a][2 * j + b] = vij * Ti_inv[a][b]

    U, _ = saturate_basis(A_rat)
    return U


def build_zeta5_surface_product(
    T_list: list[list[list[Fraction | int]]],
    V_z5: list[list[tuple[Fraction | int, Fraction | int, Fraction | int, Fraction | int]]],
) -> tuple[list[list[int]], list[list[Fraction]]]:
    """Build Y = psi(S_0^k) in prod_{i=1}^r S_i where S_0 = C^2 / Phi(Z[zeta_5])
    is the simple CM abelian surface Jac(y^2 = x^5 - 1), S_i = C^2 / Phi(T_i(Z^4)),
    and V_z5[i][j] = (c0, c1, c2, c3) represents c0 + c1*z + c2*z^2 + c3*z^3 in Q(zeta_5).
    Also returns the induced endomorphism M_A = diag(T_i^{-1} M_{zeta_5} T_i).
    """
    M_z = [
        [0, 0, 0, -1],
        [1, 0, 0, -1],
        [0, 1, 0, -1],
        [0, 0, 1, -1],
    ]
    I4 = [[1 if a == b else 0 for b in range(4)] for a in range(4)]
    M_z2 = matmul_int(M_z, M_z)
    M_z3 = matmul_int(M_z2, M_z)
    powers = [I4, M_z, M_z2, M_z3]

    r = len(T_list)
    k = len(V_z5[0])
    T_invs = [inv_frac(T) for T in T_list]
    A_rat: list[list[Fraction]] = [[Fraction(0)] * (4 * k) for _ in range(4 * r)]
    for i in range(r):
        Ti_inv = T_invs[i]
        for j in range(k):
            coeffs = [Fraction(c) for c in V_z5[i][j]]
            alpha_mat = [
                [sum(coeffs[t] * powers[t][u][v] for t in range(4)) for v in range(4)]
                for u in range(4)
            ]
            blk = matmul_frac(Ti_inv, alpha_mat)
            for u in range(4):
                for v in range(4):
                    A_rat[4 * i + u][4 * j + v] = blk[u][v]

    U, _ = saturate_basis(A_rat)

    M_A: list[list[Fraction]] = [[Fraction(0)] * (4 * r) for _ in range(4 * r)]
    for i in range(r):
        Mi = matmul_frac(matmul_frac(T_invs[i], M_z), T_list[i])
        for u in range(4):
            for v in range(4):
                M_A[4 * i + u][4 * i + v] = Mi[u][v]
    return U, M_A


# ---------------------------------------------------------------------------
# Negative-cycle descent test (exercising the potentials-free uniqueness step)
# ---------------------------------------------------------------------------

def find_min_mean_shortest_cycle(r: int, cost: list[list[int | None]]) -> tuple[Fraction, list[int]] | None:
    """Find a simple directed cycle of minimum mean cost < 0 with fewest vertices."""
    best_mu: Fraction | None = None
    best_cycle: list[int] | None = None
    # Enumerate simple directed cycles by length s = 1..r (canonicalized by min vertex)
    for s in range(1, r + 1):
        for verts in itertools.combinations(range(r), s):
            start = verts[0]
            for perm in itertools.permutations(verts[1:]):
                cyc = [start] + list(perm)
                total = 0
                ok = True
                for idx in range(s):
                    u = cyc[idx]
                    v = cyc[(idx + 1) % s]
                    c = cost[u][v]
                    if c is None:
                        ok = False
                        break
                    total += c
                if ok and total < 0:
                    mu = Fraction(total, s)
                    if best_mu is None or mu < best_mu or (mu == best_mu and s < len(best_cycle)):
                        best_mu = mu
                        best_cycle = cyc
    if best_mu is None or best_cycle is None:
        return None
    return best_mu, best_cycle


def run_negative_cycle_descent_test(
    name: str,
    U: list[list[int]],
    blocks: list[int],
    d: tuple[int, ...],
    p: int,
    start_J: tuple[int, ...],
) -> dict[str, Any]:
    """Start from a NON-optimal basis start_J of weight d, repeatedly locate a
    minimum-mean minimal-length negative cycle tau, verify that tau is the UNIQUE
    minimum-valuation permutation in det(A) (strictly beating every sigma != tau),
    perform the basis replacement B -> B', and verify convergence to optimality."""
    r = len(blocks)
    ranges = block_ranges(blocks)
    r2b = row_to_block(blocks)
    cur_J = list(start_J)
    steps: list[dict[str, Any]] = []

    while True:
        B_mat = [[Fraction(x) for x in U[row]] for row in cur_J]
        det_B = det_frac(B_mat)
        v_det_B = vp(det_B, p)
        assert v_det_B is not None
        C = matmul_frac(U, inv_frac(B_mat))

        B_cols_by_block: list[list[int]] = [[] for _ in range(r)]
        for col_idx, row in enumerate(cur_J):
            B_cols_by_block[r2b[row]].append(col_idx)

        cost: list[list[int | None]] = [[None] * r for _ in range(r)]
        argmin: dict[tuple[int, int], tuple[int, int]] = {}
        for j in range(r):
            a0, a1 = ranges[j]
            for i in range(r):
                if d[i] == 0:
                    continue
                min_v: int | None = None
                best_pair = None
                for a in range(a0, a1):
                    for col_idx in B_cols_by_block[i]:
                        v = vp(C[a][col_idx], p)
                        if v is not None and (min_v is None or v < min_v):
                            min_v = v
                            best_pair = (a, col_idx)
                if min_v is not None and best_pair is not None:
                    cost[j][i] = min_v
                    argmin[(j, i)] = best_pair

        res = find_min_mean_shortest_cycle(r, cost)
        if res is None:
            # Verify this matches the global minimum m_d
            by_deg = plucker_coords(U, blocks)
            m_d = min(vp(val, p) for val in by_deg[d].values() if val != 0)
            assert v_det_B == m_d
            return {
                "name": name,
                "p": p,
                "d": list(d),
                "start_J": list(start_J),
                "final_J": sorted(cur_J),
                "final_val": v_det_B,
                "steps": steps,
            }

        mu, cyc = res
        s = len(cyc)
        # tau maps cyc[idx] -> cyc[(idx+1)%s]
        tau_map = {cyc[idx]: cyc[(idx + 1) % s] for idx in range(s)}
        y_row: dict[int, int] = {}
        b_col: dict[int, int] = {}
        for j in cyc:
            i = tau_map[j]
            a_j, col_i = argmin[(j, i)]
            y_row[j] = a_j
            b_col[i] = col_i

        # Build s x s matrix A indexed by cyc x cyc: A[u][v] = C[y_row[cyc[v]]][b_col[cyc[u]]]
        A_mat = [[C[y_row[cyc[v]]][b_col[cyc[u]]] for v in range(s)] for u in range(s)]
        # Check EVERY permutation sigma of {0..s-1}
        tau_perm = tuple((idx + 1) % s for idx in range(s))
        target_val = int(mu * s)
        num_nonzero_perms = 0
        min_other_val: int | None = None
        for perm in itertools.permutations(range(s)):
            prod = Fraction(1)
            for j_idx in range(s):
                prod *= A_mat[perm[j_idx]][j_idx]
            v_perm = vp(prod, p)
            if v_perm is not None:
                num_nonzero_perms += 1
                if perm == tau_perm:
                    assert v_perm == target_val
                else:
                    assert v_perm > target_val, (
                        f"Competing perm {perm} achieved {v_perm} <= {target_val}"
                    )
                    if min_other_val is None or v_perm < min_other_val:
                        min_other_val = v_perm

        det_A = det_frac(A_mat)
        assert vp(det_A, p) == target_val

        # Perform replacement: for each i in cyc, replace cur_J[b_col[i]] by y_row[i]
        new_J = cur_J[:]
        for i in cyc:
            new_J[b_col[i]] = y_row[i]
        new_det = det_frac([[Fraction(x) for x in U[row]] for row in new_J])
        assert vp(new_det, p) == v_det_B + target_val

        steps.append({
            "cur_val": v_det_B,
            "cycle_vertices": cyc,
            "cycle_length": s,
            "cycle_cost": target_val,
            "num_nonzero_perms_in_detA": num_nonzero_perms,
            "min_other_perm_val": min_other_val,
            "new_val": v_det_B + target_val,
        })
        cur_J = new_J


# ---------------------------------------------------------------------------
# Main suite
# ---------------------------------------------------------------------------

def run_all() -> dict[str, Any]:
    featured: list[dict[str, Any]] = []

    # -----------------------------------------------------------------------
    # Example 1: Two elliptic curves E_1 x E_2 with multiple isogenies (2, 3, 5)
    # -----------------------------------------------------------------------
    # E_1 = C / <1, tau>, E_2 = C / <6, 5*tau> (isogeny of degree 30; plus non-diagonal shear)
    T_ex1 = [
        [[1, 0], [0, 1]],
        [[6, 2], [0, 5]],
    ]
    # Y = image of E -> E_1 x E_2 with multiplicity matrix [[4], [3]]
    U_ex1 = build_non_cm_product(T_ex1, [[4], [3]])
    featured.append(verify_case("ex1_two_elliptic_isogenies", U_ex1, [2, 2]))

    # Explicit check of disjointness of balancing polyhedra for (2,0) vs (0,2)
    # on E_1 x E_2 with p=2: N_1 = <e_1, e_2>, N_2 = <2 e_1, e_2>, Y = graph of 2-isogeny
    T_disj = [[[2, 0], [0, 1]], [[1, 0], [0, 1]]]
    U_disj = build_non_cm_product(T_disj, [[1], [1]])
    by_deg_disj = plucker_coords(U_disj, [2, 2])
    loc_20 = local_balancing_at_p(U_disj, [2, 2], (2, 0), 2, by_deg_disj)
    loc_11 = local_balancing_at_p(U_disj, [2, 2], (1, 1), 2, by_deg_disj)
    loc_02 = local_balancing_at_p(U_disj, [2, 2], (0, 2), 2, by_deg_disj)
    # Check intervals of w_1 - w_2 for each multidegree:
    # (2,0): w_1 - w_2 <= 0; (1,1): 0 <= w_1 - w_2 <= 1; (0,2): w_1 - w_2 >= 1
    assert loc_20["cost_matrix"][1][0] == 0  # w_0 - w_1 <= 0
    assert loc_02["cost_matrix"][0][1] == -1  # w_1 - w_0 <= -1, i.e. w_0 - w_1 >= 1
    disjoint_check = {
        "name": "ex1b_disjoint_balancing_polyhedra",
        "U": U_disj,
        "p": 2,
        "d_20_ineq_w0_minus_w1_le": loc_20["cost_matrix"][1][0],
        "d_02_ineq_w1_minus_w0_le": loc_02["cost_matrix"][0][1],
        "d_11_bounds": {
            "w0_minus_w1_le": loc_11["cost_matrix"][1][0],
            "w1_minus_w0_le": loc_11["cost_matrix"][0][1],
        },
        "simultaneous_20_02_possible": False,
    }

    # -----------------------------------------------------------------------
    # Example 2: Three non-CM elliptic curves with several isogenies
    #            (dim Y = 1 and dim Y = 2, all nonzero multidegrees)
    # -----------------------------------------------------------------------
    T_ex2 = [
        [[2, 0], [0, 1]],
        [[1, 1], [0, 3]],
        [[5, 2], [0, 2]],
    ]
    U_ex2a = build_non_cm_product(T_ex2, [[6], [10], [15]])
    featured.append(verify_case("ex2a_three_elliptic_dim1", U_ex2a, [2, 2, 2]))

    U_ex2b = build_non_cm_product(T_ex2, [[2, 1], [3, -1], [1, 5]])
    featured.append(verify_case("ex2b_three_elliptic_dim2", U_ex2b, [2, 2, 2]))

    # -----------------------------------------------------------------------
    # Example 3: CM elliptic curves with unequal conductors and genuine CM maps
    # -----------------------------------------------------------------------
    # 3a: CM by Q(i), J = [[0, -1], [1, 0]], unequal conductors 1, 2, 3, 6
    J_i = [[0, -1], [1, 0]]
    T_ex3a = [
        [[1, 0], [0, 1]],   # Z[i], conductor 1
        [[1, 0], [0, 2]],   # Z[2i], conductor 2
        [[1, 0], [0, 3]],   # Z[3i], conductor 3
        [[1, 0], [0, 6]],   # Z[6i], conductor 6
    ]
    # 4 x 2 matrix over Q(i) with genuinely non-rational entries and nontrivial
    # content even in the multilinear multidegree (1, 1, 1, 1)
    V_ex3a = [
        [(2, 0), (0, 0)],     # 2
        [(0, 0), (3, 0)],     # 3
        [(5, 5), (0, 10)],    # 5(1 + i), 10i
        [(3, -1), (2, 1)],    # 3 - i, 2 + i
    ]
    U_ex3a, J_A_3a = build_cm_elliptic_product(J_i, T_ex3a, V_ex3a)
    featured.append(verify_case(
        "ex3a_cm_Qi_four_curves_dim2",
        U_ex3a,
        [2, 2, 2, 2],
        multidegrees=[(1, 1, 1, 1), (2, 1, 1, 0), (2, 2, 0, 0), (2, 0, 1, 1), (0, 2, 1, 1), (0, 0, 2, 2)],
        sym_ops=[("J_Qi", J_A_3a)],
    ))

    # 3b: CM by Q(sqrt(-3)) = Q(omega), omega^2 + omega + 1 = 0, unequal conductors
    #     exercising ramified prime 3 and split prime 7
    J_w = [[0, -1], [1, -1]]
    T_ex3b = [
        [[1, 0], [0, 1]],   # Z[w], conductor 1
        [[1, 0], [0, 3]],   # Z[3w], conductor 3 (ramified)
        [[1, 0], [0, 7]],   # Z[7w], conductor 7 (split)
    ]
    V_ex3b = [
        [(2, 1)],      # 2 + w (norm 3)
        [(3, -1)],     # 3 - w (norm 13)
        [(1, 2)],      # 1 + 2w (norm 3)
    ]
    U_ex3b, J_A_3b = build_cm_elliptic_product(J_w, T_ex3b, V_ex3b)
    featured.append(verify_case(
        "ex3b_cm_Qsqrtm3_three_curves_dim1",
        U_ex3b,
        [2, 2, 2],
        sym_ops=[("J_Qsqrtm3", J_A_3b)],
    ))

    # -----------------------------------------------------------------------
    # Example 4: Mixed-dimension product S x E_1 x E_2 (abelian surface + 2 elliptic curves)
    # -----------------------------------------------------------------------
    # Non-split abelian surface S = C^2 / T_S(Z^4) isogenous to E^2 (T_S couples both factors!)
    T_S_ex4 = [
        [2, 1, 0, 1],
        [0, 3, 1, 0],
        [0, 0, 2, 1],
        [0, 0, 0, 5],
    ]
    T_E_ex4 = [
        [[3, 1], [0, 2]],
        [[5, 0], [0, 4]],
    ]
    psi_S_ex4 = [[3, 6], [9, -3]]
    psi_E_ex4 = [[4, 6], [5, 1]]
    U_ex4 = build_mixed_surface_elliptic(T_S_ex4, T_E_ex4, psi_S_ex4, psi_E_ex4)
    featured.append(verify_case("ex4_mixed_surface_and_two_elliptic", U_ex4, [4, 2, 2]))

    # -----------------------------------------------------------------------
    # Example 5: Product of three mutually isogenous SIMPLE abelian surfaces
    #            S_1 x S_2 x S_3 with CM by Q(zeta_5) (no elliptic curve factors)
    # -----------------------------------------------------------------------
    T_z5 = [
        [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
        [[2, 1, 0, 0], [0, 2, 1, 0], [0, 0, 1, 0], [0, 0, 0, 3]],
        [[1, 0, 1, 0], [0, 5, 0, 2], [0, 0, 2, 0], [0, 0, 0, 1]],
    ]
    # 5a: dim Y = 2 (H_1(Y) of rank 4) inside S_1 x S_2 x S_3 (rank 12)
    V_z5_a = [
        [(3, 3, 0, 0)],    # 3(1 + zeta_5)
        [(4, 0, -2, 2)],   # 2(2 - zeta_5^2 + zeta_5^3)
        [(0, 3, 1, -2)],   # 3*zeta_5 + zeta_5^2 - 2*zeta_5^3
    ]
    U_ex5a, M_z5_a = build_zeta5_surface_product(T_z5, V_z5_a)
    featured.append(verify_case(
        "ex5a_three_simple_surfaces_Qzeta5_dim2",
        U_ex5a,
        [4, 4, 4],
        sym_ops=[("M_zeta5", M_z5_a)],
    ))

    # 5b: dim Y = 4 (H_1(Y) of rank 8) inside S_1 x S_2 x S_3 (rank 12)
    V_z5_b = [
        [(2, 0, 0, 0), (0, 2, 0, 0)],
        [(0, 0, 3, 0), (6, -3, 0, 3)],
        [(5, 5, 5, 0), (0, 10, -5, 15)],
    ]
    U_ex5b, M_z5_b = build_zeta5_surface_product(T_z5, V_z5_b)
    featured.append(verify_case(
        "ex5b_three_simple_surfaces_Qzeta5_dim4",
        U_ex5b,
        [4, 4, 4],
        sym_ops=[("M_zeta5", M_z5_b)],
    ))

    # -----------------------------------------------------------------------
    # Example 6: Paper A's ex:trivalent (four curves, unbalanced scaling)
    # -----------------------------------------------------------------------
    # In Paper A ex:trivalent, the slot cohomology lattices L_i = phi_i^* H^1(E_i, Z) are:
    # L_1 = <2e, f>, L_2 = <e+f, 2f>, L_3 = <e, 4f>, L_4 = <e+2f, 4f>.
    # Dualizing (H_1(E_i, Z) -> H_1(E, Q)): the dual basis matrices T_i = (L_i^T)^{-1}.
    L_triv = [
        [[2, 0], [0, 1]],
        [[1, 0], [1, 2]],
        [[1, 0], [0, 4]],
        [[1, 0], [2, 4]],
    ]
    T_triv = [inv_frac(transpose(L)) for L in L_triv]
    # Paper A's balanced matrix v has rows (1,1),(1,-1),(1,0),(0,1);
    # we deliberately unbalance it by scaling rows by (6, 4, 15, 2) so content is nontrivial!
    V_triv_unbal = [[6, 6], [4, -4], [15, 0], [0, 2]]
    U_ex6 = build_non_cm_product(T_triv, V_triv_unbal)
    res_ex6 = verify_case(
        "ex6_paper_a_trivalent_unbalanced",
        U_ex6,
        [2, 2, 2, 2],
        multidegrees=[(1, 1, 1, 1), (2, 1, 1, 0), (2, 2, 0, 0)],
    )
    # Also verify directly that balancing (1,1,1,1) yields the exact same primitive class
    # as Paper A's balanced matrix v_0 = [(1,1),(1,-1),(1,0),(0,1)]!
    U_triv_bal = build_non_cm_product(T_triv, [[1, 1], [1, -1], [1, 0], [0, 1]])
    coords_bal = plucker_coords(U_triv_bal, [2, 2, 2, 2])[(1, 1, 1, 1)]
    assert gcd_list(list(coords_bal.values())) == 1
    n_ex6 = res_ex6["results"][0]["n"]
    U_ex6_bal, _ = saturate_basis(scale_blocks(U_ex6, [2, 2, 2, 2], n_ex6))
    coords_ex6_bal = plucker_coords(U_ex6_bal, [2, 2, 2, 2])[(1, 1, 1, 1)]
    assert coords_ex6_bal == coords_bal
    featured.append(res_ex6)

    # -----------------------------------------------------------------------
    # Example 7: Negative-cycle descent tests (s = 3 and s = 4 with competing perms)
    # -----------------------------------------------------------------------
    descent_tests: list[dict[str, Any]] = []

    # 7a: s = 3 negative cycle on 3 blocks (r = 3, d = (1, 1, 1), m = 3)
    # Construct a 6 x 3 saturated integer matrix U where rows (0, 2, 4) form a non-optimal
    # basis B with partner matrix M having a 3-cycle 0 -> 1 -> 2 -> 0 of cost -2 at p=2
    # AND nonzero off-cycle entries creating competing permutations in det(A).
    # Specifically, rows 0,2,4 are e1, e2, e3; partner rows 1,3,5 are:
    # row 1 (in block 0): (2, 1, 0)  -> coeff on b_1 is 1/2? Let's make B have det p^3 so
    # entries of M = B^{-1} * P have negative p-adic valuations!
    # Put B = diag(4, 4, 4) in rows 0, 2, 4; put partner rows 1, 3, 5 =
    #   block 0 (row 1): (4, 2, 4)   => in B-coords: (1, 1/2, 1)  -> c(0->1) = -1
    #   block 1 (row 3): (4, 4, 2)   => in B-coords: (1, 1, 1/2)  -> c(1->2) = -1
    #   block 2 (row 5): (2, 4, 4)   => in B-coords: (1/2, 1, 1)  -> c(2->0) = -1
    # All 6 entries of M off-cycle are 1 (val 0), so ALL 6 permutations in S_3 are NONZERO!
    # The 3-cycle 0->1->2->0 has cost -3 (mean -1), while the reverse 3-cycle 0->2->1->0
    # has cost 0, every 2-cycle has cost -1 (mean -1/2 > -1), and identity has cost 0!
    U_cyc3_raw = [
        [4, 0, 0],  # block 0, row 0 (b_0)
        [4, 2, 4],  # block 0, row 1 (y_0)
        [0, 4, 0],  # block 1, row 2 (b_1)
        [4, 4, 2],  # block 1, row 3 (y_1)
        [0, 0, 4],  # block 2, row 4 (b_2)
        [2, 4, 4],  # block 2, row 5 (y_2)
    ]
    U_cyc3, _ = saturate_basis(U_cyc3_raw)
    dt3 = run_negative_cycle_descent_test("descent_s3_all_perms_nonzero", U_cyc3, [2, 2, 2], (1, 1, 1), 2, (0, 2, 4))
    assert dt3["steps"][0]["cycle_length"] == 3
    assert dt3["steps"][0]["num_nonzero_perms_in_detA"] == 6
    descent_tests.append(dt3)

    # 7b: s = 4 negative cycle on 4 blocks (r = 4, d = (2, 1, 1, 1), m = 5) — capacity d_0 = 2!
    # Start basis rows: block 0 picks rows 0, 1; blocks 1, 2, 3 pick rows 3, 5, 7.
    # Make B = diag(4, 4, 4, 4, 4) on those 5 rows; partner rows 2 (blk 0), 4 (blk 1),
    # 6 (blk 2), 8 (blk 3) form a 4-cycle 0 -> 1 -> 2 -> 3 -> 0 with cost -1 per edge
    # and all other entries 1 (val 0) so all 24 permutations of S_4 are nonzero!
    U_cyc4_raw = [
        [4, 0, 0, 0, 0],  # blk 0, row 0 (in B_0)
        [0, 4, 0, 0, 0],  # blk 0, row 1 (in B_0)
        [4, 4, 2, 4, 4],  # blk 0, row 2 (partner: coeff 1/2 on b_1)
        [0, 0, 4, 0, 0],  # blk 1, row 3 (in B_1)
        [4, 4, 4, 2, 4],  # blk 1, row 4 (partner: coeff 1/2 on b_2)
        [0, 0, 0, 4, 0],  # blk 2, row 5 (in B_2)
        [4, 4, 4, 4, 2],  # blk 2, row 6 (partner: coeff 1/2 on b_3)
        [0, 0, 0, 0, 4],  # blk 3, row 7 (in B_3)
        [2, 4, 4, 4, 4],  # blk 3, row 8 (partner: coeff 1/2 on b_0[0])
    ]
    U_cyc4, _ = saturate_basis(U_cyc4_raw)
    dt4 = run_negative_cycle_descent_test("descent_s4_capacity2_all24_perms", U_cyc4, [3, 2, 2, 2], (2, 1, 1, 1), 2, (0, 1, 3, 5, 7))
    assert dt4["steps"][0]["cycle_length"] == 4
    assert dt4["steps"][0]["num_nonzero_perms_in_detA"] == 24
    descent_tests.append(dt4)

    # -----------------------------------------------------------------------
    # Deterministic sweep over 60 varied configurations (all nonzero multidegrees)
    # -----------------------------------------------------------------------
    sweep_stats = {
        "configs_checked": 0,
        "multidegree_instances_checked": 0,
        "nontrivial_content_instances": 0,
        "max_content": 1,
        "max_primes_in_content": 0,
        "zero_slot_instances": 0,
        "capacity_ge_2_instances": 0,
        "odd_flip_instances_checked": 0,
        "all_even_instances": 0,
    }

    # Deterministic LCG generator (no dependence on Python hash/random version)
    seed = 20261203
    def next_int(lo: int, hi: int) -> int:
        nonlocal seed
        seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
        return lo + (seed % (hi - lo + 1))

    sweep_specs = [
        # (blocks, rank_m, count)
        ([2, 2], 2, 10),
        ([2, 2, 2], 2, 10),
        ([2, 2, 2], 4, 10),
        ([4, 2], 2, 8),
        ([4, 2, 2], 4, 8),
        ([2, 2, 2, 2], 4, 8),
        ([3, 3, 2], 4, 6),  # odd block sizes (pure lattice form, no complex structure)
    ]
    primes_pool = [1, 2, 3, 5, 6, 4, 9, 10]
    for blocks, m, count in sweep_specs:
        N = sum(blocks)
        r = len(blocks)
        for idx in range(count):
            while True:
                # Build an N x m integer matrix with deliberate prime powers per block
                raw = []
                for bi, bsize in enumerate(blocks):
                    scale = primes_pool[next_int(0, len(primes_pool) - 1)]
                    for _ in range(bsize):
                        row = [scale * next_int(-3, 3) for _ in range(m)]
                        raw.append(row)
                # Ensure full rank
                _, _, diag = smith_normal_form(raw)
                if len(diag) == m and all(x > 0 for x in diag):
                    break
            U_sw, _ = saturate_basis(raw)
            res = verify_case(f"sweep_{blocks}_m{m}_{idx}", U_sw, blocks, record_details=False)
            sweep_stats["configs_checked"] += 1
            for item in res["results"]:
                sweep_stats["multidegree_instances_checked"] += 1
                c = item["content"]
                if c > 1:
                    sweep_stats["nontrivial_content_instances"] += 1
                if c > sweep_stats["max_content"]:
                    sweep_stats["max_content"] = c
                if len(item["primes"]) > sweep_stats["max_primes_in_content"]:
                    sweep_stats["max_primes_in_content"] = len(item["primes"])
                if any(di == 0 for di in item["d"]):
                    sweep_stats["zero_slot_instances"] += 1
                if any(di >= 2 for di in item["d"]):
                    sweep_stats["capacity_ge_2_instances"] += 1
                if item["odd_flip_checked"]:
                    sweep_stats["odd_flip_instances_checked"] += 1
                else:
                    sweep_stats["all_even_instances"] += 1

    return {
        "schema_version": 1,
        "featured_examples": featured,
        "disjoint_polyhedra_example": disjoint_check,
        "negative_cycle_descent_tests": descent_tests,
        "sweep_summary": sweep_stats,
    }


def format_gp_matrix(mat: list[list[int]]) -> str:
    rows = [",".join(str(x) for x in row) for row in mat]
    return "[" + "; ".join(rows) + "]"


def build_gp_witnesses(data: dict[str, Any]) -> str:
    lines = [
        "/* Auto-generated by verify_balancing.py; checked by --check and replay_check.gp */",
        "CASES = [\\",
    ]
    entries = []
    for ex in data["featured_examples"]:
        u_str = format_gp_matrix(ex["U"])
        blk_str = "[" + ",".join(str(x) for x in ex["blocks"]) + "]"
        recs = []
        for r in ex["results"]:
            d_s = "[" + ",".join(str(x) for x in r["d"]) + "]"
            n_s = "[" + ",".join(str(x) for x in r["n"]) + "]"
            recs.append(f"[{d_s}, {r['content']}, {n_s}, {r['deg_mu']}]")
        recs_str = "[" + ", ".join(recs) + "]"
        entries.append(f'  ["{ex["name"]}", {blk_str}, {u_str}, {recs_str}]')
    lines.append(",\\\n".join(entries) + "\\")
    lines.append("];")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify the General Balancing Lemma on exact examples.")
    parser.add_argument("--check", action="store_true", help="Verify regenerated outputs match files on disk")
    args = parser.parse_args()

    out_dir = Path(__file__).resolve().parent
    out_path = out_dir / "results.json"
    gp_path = out_dir / "featured_witnesses.gp"
    data = run_all()
    payload = json.dumps(data, indent=2, sort_keys=True) + "\n"
    gp_payload = build_gp_witnesses(data)

    if args.check:
        for path, expected in [(out_path, payload), (gp_path, gp_payload)]:
            if not path.exists():
                print(f"ERROR: {path} does not exist", file=sys.stderr)
                return 1
            if path.read_text(encoding="utf-8") != expected:
                print(f"ERROR: regenerated {path.name} differs from file on disk", file=sys.stderr)
                return 1
        h = hashlib.sha256(payload.encode("utf-8")).hexdigest()
        hg = hashlib.sha256(gp_payload.encode("utf-8")).hexdigest()
        print(
            f"OK: results.json (sha256={h[:16]}..., {len(payload)} B) and "
            f"featured_witnesses.gp (sha256={hg[:16]}..., {len(gp_payload)} B) match exact regeneration"
        )
        return 0

    out_path.write_text(payload, encoding="utf-8")
    gp_path.write_text(gp_payload, encoding="utf-8")
    h = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    sw = data["sweep_summary"]
    feat_cnt = sum(ex["checked_multidegrees"] for ex in data["featured_examples"])
    print(
        f"PASS: {len(data['featured_examples'])} featured examples ({feat_cnt} multidegrees), "
        f"{len(data['negative_cycle_descent_tests'])} descent tests, "
        f"{sw['configs_checked']} sweep configs ({sw['multidegree_instances_checked']} multidegrees, "
        f"{sw['nontrivial_content_instances']} nontrivial content). "
        f"Wrote results.json ({len(payload)} B, sha256={h[:16]}...) and featured_witnesses.gp ({len(gp_payload)} B)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
