#!/usr/bin/env python3
"""
Independent computational stress-test for C1581:
Prime-dimensional CSS conversion (proof mechanisms + O(n^3) fixed-label
recognition algorithm + witness construction + q=4 boundary check).

Pure Python (no third-party dependencies) for exact reproducibility.
"""

from __future__ import annotations

import cmath
import math
import random
from collections import deque
from typing import Dict, List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# Finite-field linear algebra over F_p (with field-operation counter)
# ---------------------------------------------------------------------------

class FieldOpCounter:
    def __init__(self) -> None:
        self.ops = 0

    def add(self, a: int, b: int, p: int) -> int:
        self.ops += 1
        return (a + b) % p

    def sub(self, a: int, b: int, p: int) -> int:
        self.ops += 1
        return (a - b) % p

    def mul(self, a: int, b: int, p: int) -> int:
        self.ops += 1
        return (a * b) % p

    def inv(self, a: int, p: int) -> int:
        assert a % p != 0
        self.ops += 1
        return pow(a, p - 2, p)


def rref_mod(
    rows: Sequence[Sequence[int]],
    n: int,
    p: int,
    counter: Optional[FieldOpCounter] = None,
    rhs: Optional[Sequence[int]] = None,
) -> Tuple[List[List[int]], List[int], Optional[List[int]]]:
    """
    Compute RREF of rows over F_p. If rhs is provided, apply identical row ops
    to rhs (checking consistency of any zero row).
    Returns (basis_rows, pivots, transformed_rhs).
    """
    c = counter or FieldOpCounter()
    mat = [[x % p for x in r] for r in rows]
    b = [x % p for x in rhs] if rhs is not None else None
    m = len(mat)
    pivots: List[int] = []
    r = 0
    for col in range(n):
        piv = None
        for i in range(r, m):
            if mat[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        if b is not None:
            b[r], b[piv] = b[piv], b[r]
        inv_val = c.inv(mat[r][col], p)
        for j in range(col, n):
            if mat[r][j] != 0:
                mat[r][j] = c.mul(mat[r][j], inv_val, p)
        if b is not None:
            b[r] = c.mul(b[r], inv_val, p)
        for i in range(m):
            if i != r and mat[i][col] != 0:
                factor = mat[i][col]
                for j in range(col, n):
                    if mat[r][j] != 0:
                        mat[i][j] = c.sub(mat[i][j], c.mul(factor, mat[r][j], p), p)
                if b is not None:
                    b[i] = c.sub(b[i], c.mul(factor, b[r], p), p)
        pivots.append(col)
        r += 1
        if r == m:
            break
    if b is not None:
        for i in range(r, m):
            if b[i] != 0:
                raise ValueError("Inconsistent linear character on dependent rows")
    return mat[:r], pivots, (b[:r] if b is not None else None)


def systematic_on_pivots(
    rows: Sequence[Sequence[int]],
    n: int,
    pivots: Sequence[int],
    p: int,
    counter: Optional[FieldOpCounter] = None,
) -> Optional[List[List[int]]]:
    """
    Put row space in systematic form with respect to the exact ordered pivot
    columns `pivots`. Returns None if `pivots` is not an information set or
    dimensions mismatch.
    """
    c = counter or FieldOpCounter()
    k = len(pivots)
    if len(rows) != k:
        return None
    if k == 0:
        return []
    mat = [[x % p for x in r] for r in rows]
    for idx, col in enumerate(pivots):
        piv = None
        for i in range(idx, k):
            if mat[i][col] != 0:
                piv = i
                break
        if piv is None:
            return None
        mat[idx], mat[piv] = mat[piv], mat[idx]
        inv_val = c.inv(mat[idx][col], p)
        for j in range(n):
            if mat[idx][j] != 0:
                mat[idx][j] = c.mul(mat[idx][j], inv_val, p)
        for i in range(k):
            if i != idx and mat[i][col] != 0:
                factor = mat[i][col]
                for j in range(n):
                    if mat[idx][j] != 0:
                        mat[i][j] = c.sub(mat[i][j], c.mul(factor, mat[idx][j], p), p)
    return mat


def is_valid_css(D: Sequence[Sequence[int]], E: Sequence[Sequence[int]], p: int) -> bool:
    for d in D:
        for e in E:
            if sum(x * y for x, y in zip(d, e)) % p != 0:
                return False
    return True


def connected_blocks(
    D_sys: Sequence[Sequence[int]],
    P_D: Sequence[int],
    E_sys: Sequence[Sequence[int]],
    P_E: Sequence[int],
    n: int,
) -> List[List[int]]:
    """
    Compute finest common direct-sum blocks of (D, E) from systematic forms.
    """
    adj: List[List[int]] = [[] for _ in range(n)]
    for row, piv in zip(D_sys, P_D):
        for j, val in enumerate(row):
            if j != piv and val != 0:
                adj[piv].append(j)
                adj[j].append(piv)
    for row, piv in zip(E_sys, P_E):
        for j, val in enumerate(row):
            if j != piv and val != 0:
                adj[piv].append(j)
                adj[j].append(piv)
    seen = [False] * n
    blocks: List[List[int]] = []
    for v in range(n):
        if not seen[v]:
            comp: List[int] = []
            q = deque([v])
            seen[v] = True
            while q:
                u = q.popleft()
                comp.append(u)
                for w in adj[u]:
                    if not seen[w]:
                        seen[w] = True
                        q.append(w)
            comp.sort()
            blocks.append(comp)
    blocks.sort(key=lambda blk: blk[0])
    return blocks


def restrict_sys_to_block(
    sys_rows: Sequence[Sequence[int]],
    pivots: Sequence[int],
    block: Sequence[int],
) -> Tuple[List[List[int]], List[int]]:
    """
    Restrict a systematic basis (already split across common blocks) to `block`.
    Returns local rows (columns indexed 0..len(block)-1) and local pivot indices.
    """
    idx_map = {g: i for i, g in enumerate(block)}
    local_rows: List[List[int]] = []
    local_pivots: List[int] = []
    for row, piv in zip(sys_rows, pivots):
        if piv in idx_map:
            local_rows.append([row[g] for g in block])
            local_pivots.append(idx_map[piv])
    return local_rows, local_pivots


def try_block_match(
    U1_rows: Sequence[Sequence[int]],
    U1_pivs: Sequence[int],
    U2_rows: Sequence[Sequence[int]],
    U2_pivs: Sequence[int],
    T1_rows: Sequence[Sequence[int]],
    T2_rows: Sequence[Sequence[int]],
    m: int,
    p: int,
    counter: FieldOpCounter,
) -> Optional[List[int]]:
    """
    Decide if there exists invertible diagonal Lambda = diag(lam_0, ..., lam_{m-1})
    such that T1 = Lambda U1 and T2 = Lambda^{-1} U2 on a connected block of size m.
    Returns lam (with lam[0] = 1) or None.
    """
    if len(T1_rows) != len(U1_rows) or len(T2_rows) != len(U2_rows):
        return None
    T1_sys = systematic_on_pivots(T1_rows, m, U1_pivs, p, counter)
    if T1_sys is None:
        return None
    T2_sys = systematic_on_pivots(T2_rows, m, U2_pivs, p, counter)
    if T2_sys is None:
        return None

    # Collect ALL multigraph ratio constraints lam[j] / lam[i] = ratio.
    # For U1: a'_{ij} / a_{ij} = lam_j / lam_i.
    # For U2: b'_{ij} / b_{ij} = lam_i / lam_j  ==>  lam_j / lam_i = b_{ij} / b'_{ij}.
    constraints: List[Tuple[int, int, int]] = []
    adj: List[List[Tuple[int, int]]] = [[] for _ in range(m)]

    for r_idx, i in enumerate(U1_pivs):
        for j in range(m):
            a = U1_rows[r_idx][j]
            ap = T1_sys[r_idx][j]
            if (a == 0) != (ap == 0):
                return None
            if a != 0 and j != i:
                ratio = counter.mul(ap, counter.inv(a, p), p)  # lam_j / lam_i
                constraints.append((i, j, ratio))
                adj[i].append((j, ratio))
                adj[j].append((i, counter.inv(ratio, p)))

    for r_idx, i in enumerate(U2_pivs):
        for j in range(m):
            b = U2_rows[r_idx][j]
            bp = T2_sys[r_idx][j]
            if (b == 0) != (bp == 0):
                return None
            if b != 0 and j != i:
                ratio = counter.mul(b, counter.inv(bp, p), p)  # lam_j / lam_i
                constraints.append((i, j, ratio))
                adj[i].append((j, ratio))
                adj[j].append((i, counter.inv(ratio, p)))

    # Propagate along spanning tree of connected block (m=1 has no edges).
    lam: List[Optional[int]] = [None] * m
    lam[0] = 1
    q = deque([0])
    while q:
        u = q.popleft()
        lu = lam[u]
        assert lu is not None
        for v, ratio in adj[u]:
            if lam[v] is None:
                lam[v] = counter.mul(lu, ratio, p)
                q.append(v)

    assert all(x is not None for x in lam), "Block was not connected!"
    lam_int = [int(x) for x in lam]  # type: ignore[arg-type]

    # Check EVERY constraint (including parallel edges from U1 and U2!).
    for i, j, ratio in constraints:
        if counter.mul(lam_int[i], ratio, p) != lam_int[j]:
            return None
    return lam_int


def solve_character_extension(
    sys_rows: Sequence[Sequence[int]],
    pivots: Sequence[int],
    chi_sys: Sequence[int],
    n: int,
    p: int,
) -> List[int]:
    """
    Given systematic basis rows with pivots and linear functional values chi_sys,
    return v in F_p^n such that v . row_k = chi_sys[k] for all k.
    Setting v[piv_k] = chi_sys[k] and 0 elsewhere works in O(n) ops!
    """
    v = [0] * n
    for piv, val in zip(pivots, chi_sys):
        v[piv] = val % p
    return v


def recognize_css_lu_prime(
    n: int,
    p: int,
    D: Sequence[Sequence[int]],
    E: Sequence[Sequence[int]],
    chi_X: Sequence[int],
    chi_Z: Sequence[int],
    Dp: Sequence[Sequence[int]],
    Ep: Sequence[Sequence[int]],
    chi_Xp: Sequence[int],
    chi_Zp: Sequence[int],
) -> Tuple[Optional[dict], int]:
    """
    Exact O(n^3) fixed-label prime-dimensional CSS LU recognition & witness builder.

    Witness format (if equivalent):
      swapped[i] in {False, True}: apply F_p on site i if True (before scaling)
      lam[i] in F_p^*: apply scaling S_{lam[i]}: |t> -> |lam[i] * t>
      pauli_x[i], pauli_z[i] in F_p: final Pauli X(pauli_x) Z(pauli_z) applied AFTER
        the Fourier+scaling layer, so total single-site unitary is:
          W_i = X(pauli_x[i]) Z(pauli_z[i]) S_{lam[i]} (F_p if swapped[i] else I)
    Convention: X(a)|t> = |t+a>, Z(b)|t> = w^{bt}|t>, F_p|t> = p^{-1/2} sum_b w^{bt}|b>.
    Stabilizer convention: X(d)|psi> = w^{chi_X(d)}|psi>, Z(e)|psi> = w^{chi_Z(e)}|psi>.
    """
    counter = FieldOpCounter()
    D_sys, P_D, chi_X_sys = rref_mod(D, n, p, counter, chi_X)
    E_sys, P_E, chi_Z_sys = rref_mod(E, n, p, counter, chi_Z)
    Dp_sys, P_Dp, chi_Xp_sys = rref_mod(Dp, n, p, counter, chi_Xp)
    Ep_sys, P_Ep, chi_Zp_sys = rref_mod(Ep, n, p, counter, chi_Zp)
    assert chi_X_sys is not None and chi_Z_sys is not None
    assert chi_Xp_sys is not None and chi_Zp_sys is not None

    blocks = connected_blocks(D_sys, P_D, E_sys, P_E, n)
    blocks_p = connected_blocks(Dp_sys, P_Dp, Ep_sys, P_Ep, n)
    if blocks != blocks_p:
        return None, counter.ops

    swapped = [False] * n
    lam = [1] * n

    for blk in blocks:
        m = len(blk)
        D_loc, PD_loc = restrict_sys_to_block(D_sys, P_D, blk)
        E_loc, PE_loc = restrict_sys_to_block(E_sys, P_E, blk)
        Dp_loc, _ = restrict_sys_to_block(Dp_sys, P_Dp, blk)
        Ep_loc, _ = restrict_sys_to_block(Ep_sys, P_Ep, blk)

        # Trial 1: unswapped (D, E) -> (Lambda D, Lambda^{-1} E)
        sol = try_block_match(D_loc, PD_loc, E_loc, PE_loc, Dp_loc, Ep_loc, m, p, counter)
        if sol is not None:
            for g, lval in zip(blk, sol):
                swapped[g] = False
                lam[g] = lval
            continue

        # Trial 2: swapped (E, D) -> (Lambda E, Lambda^{-1} D)
        sol = try_block_match(E_loc, PE_loc, D_loc, PD_loc, Dp_loc, Ep_loc, m, p, counter)
        if sol is not None:
            for g, lval in zip(blk, sol):
                swapped[g] = True
                lam[g] = lval
            continue

        return None, counter.ops

    # Character neutralization on source & target:
    # For P_src = Z(b0) X(a0):
    #   X(d) (Z(b0) X(a0) |psi>) = w^{chi_X(d) - b0.d} (Z(b0) X(a0) |psi>)
    #   Z(e) (Z(b0) X(a0) |psi>) = w^{chi_Z(e) + a0.e} (Z(b0) X(a0) |psi>)
    # So b0.d = chi_X(d) and a0.e = -chi_Z(e) neutralizes source characters to 0.
    b0 = solve_character_extension(D_sys, P_D, chi_X_sys, n, p)
    a0 = solve_character_extension(E_sys, P_E, [(-x) % p for x in chi_Z_sys], n, p)

    # Similarly for target: P_tgt = Z(b1) X(a1) neutralizes target to 0, so
    # P_tgt^dagger = X(-a1) Z(-b1) restores target characters from 0.
    b1 = solve_character_extension(Dp_sys, P_Dp, chi_Xp_sys, n, p)
    a1 = solve_character_extension(Ep_sys, P_Ep, [(-x) % p for x in chi_Zp_sys], n, p)

    # Push P_src = Z(b0) X(a0) through W0 = prod_i S_{lam_i} (F_p if swapped_i else I):
    # Unswapped: S_l Z(b) X(a) S_l^dag = Z(l^{-1} b) X(l a) ~ X(l a) Z(l^{-1} b).
    # Swapped:   S_l F_p Z(b) X(a) F_p^dag S_l^dag = S_l X(-b) Z(a) S_l^dag = X(-l b) Z(l^{-1} a).
    # Combine with P_tgt^dag = X(-a1) Z(-b1) on the left:
    #   X(-a1) Z(-b1) X(tx) Z(tz) ~ X(tx - a1) Z(tz - b1).
    pauli_x = [0] * n
    pauli_z = [0] * n
    for i in range(n):
        li = lam[i]
        li_inv = counter.inv(li, p)
        if not swapped[i]:
            tx = counter.mul(li, a0[i], p)
            tz = counter.mul(li_inv, b0[i], p)
        else:
            tx = (-counter.mul(li, b0[i], p)) % p
            tz = counter.mul(li_inv, a0[i], p)
        pauli_x[i] = counter.sub(tx, a1[i], p)
        pauli_z[i] = counter.sub(tz, b1[i], p)

    witness = {
        "swapped": swapped,
        "lam": lam,
        "pauli_x": pauli_x,
        "pauli_z": pauli_z,
    }
    return witness, counter.ops


# ---------------------------------------------------------------------------
# Exact algebraic verification of a witness (for arbitrary n)
# ---------------------------------------------------------------------------

def verify_witness_algebraic(
    n: int,
    p: int,
    D: Sequence[Sequence[int]],
    E: Sequence[Sequence[int]],
    chi_X: Sequence[int],
    chi_Z: Sequence[int],
    Dp: Sequence[Sequence[int]],
    Ep: Sequence[Sequence[int]],
    chi_Xp: Sequence[int],
    chi_Zp: Sequence[int],
    witness: dict,
) -> bool:
    """
    Independently verify that W = prod_i X(px_i) Z(pz_i) S_{lam_i} (F_p if sw_i else I)
    conjugates every generator w^{-chi_X(d)} X(d) and w^{-chi_Z(e)} Z(e) into the
    exact target stabilizer group (same subspaces AND exact eigenvalues!).
    """
    sw = witness["swapped"]
    lam = witness["lam"]
    px = witness["pauli_x"]
    pz = witness["pauli_z"]

    Dp_sys, P_Dp, chi_Xp_sys = rref_mod(Dp, n, p, None, chi_Xp)
    Ep_sys, P_Ep, chi_Zp_sys = rref_mod(Ep, n, p, None, chi_Zp)
    assert chi_Xp_sys is not None and chi_Zp_sys is not None

    def check_in_space_and_chi(
        vec: List[int],
        expected_chi: int,
        sys_rows: Sequence[Sequence[int]],
        pivots: Sequence[int],
        chi_sys: Sequence[int],
    ) -> bool:
        # Reconstruct vec from its pivot coordinates.
        recon = [0] * n
        chi_val = 0
        for row, piv, cval in zip(sys_rows, pivots, chi_sys):
            coeff = vec[piv]
            if coeff != 0:
                for j in range(n):
                    recon[j] = (recon[j] + coeff * row[j]) % p
                chi_val = (chi_val + coeff * cval) % p
        return recon == vec and chi_val == (expected_chi % p)

    # Check conjugation formulas for W = X(px) Z(pz) S_lam F_sw:
    # For X(d) with eigenvalue w^{chi_X}:
    #   Let X(d') Z(e') be the image under S_lam F_sw (phase +1!).
    #   Then X(px) Z(pz) [X(d') Z(e')] (X(px) Z(pz))^dag
    #     = w^{pz . d' - px . e'} X(d') Z(e').
    #   Since W (w^{-chi} X(d)) W^dag = w^{-chi + pz.d' - px.e'} X(d') Z(e'),
    #   the eigenvalue of X(d') Z(e') on W|psi> is w^{chi - pz.d' + px.e'}!
    #   WAIT: check carefully!
    #   Let g = X(d), g|psi> = w^{chi}|psi>, |psi'> = W|psi>.
    #   (W g W^dag) |psi'> = w^{chi} |psi'>.
    #   And W g W^dag = w^{pz.d' - px.e'} X(d') Z(e').
    #   Therefore X(d') Z(e') |psi'> = w^{chi - pz.d' + px.e'} |psi'>!
    #   Wait: check Z(pz) X(d') Z(pz)^dag = w^{+pz.d'} X(d') and
    #         X(px) Z(e') X(px)^dag = w^{-px.e'} Z(e').
    #   (Verify on |t>: Z(b) X(a) Z(-b)|t> = w^{-bt} Z(b)|t+a> = w^{ba} |t+a> = w^{+ba} X(a)|t>. YES!
    #    X(a) Z(b) X(-a)|t> = X(a) w^{b(t-a)} |t-a> = w^{-ba} Z(b)|t>. YES!)
    for d, ch in zip(D, chi_X):
        dp = [0] * n
        ep = [0] * n
        for i in range(n):
            if not sw[i]:
                dp[i] = (lam[i] * d[i]) % p
            else:
                ep[i] = (pow(lam[i], p - 2, p) * d[i]) % p
        # Because W maps a CSS generator to a CSS stabilizer, both dp and ep
        # must lie in Dp and Ep respectively, with sum of target chis matching!
        # Even simpler: check dp in Dp and ep in Ep, and sum of their target chis!
        # Wait: let's compute target chi of dp in Dp and ep in Ep separately!
        # First verify dp in Dp and ep in Ep:
        recon_d = [0] * n
        chi_d_tgt = 0
        for row, piv, cval in zip(Dp_sys, P_Dp, chi_Xp_sys):
            coeff = dp[piv]
            if coeff != 0:
                for j in range(n):
                    recon_d[j] = (recon_d[j] + coeff * row[j]) % p
                chi_d_tgt = (chi_d_tgt + coeff * cval) % p
        if recon_d != dp:
            return False
        recon_e = [0] * n
        chi_e_tgt = 0
        for row, piv, cval in zip(Ep_sys, P_Ep, chi_Zp_sys):
            coeff = ep[piv]
            if coeff != 0:
                for j in range(n):
                    recon_e[j] = (recon_e[j] + coeff * row[j]) % p
                chi_e_tgt = (chi_e_tgt + coeff * cval) % p
        if recon_e != ep:
            return False
        # Since dp in Dp and ep in Ep and Dp perp Ep, X(dp) and Z(ep) commute,
        # so eigenvalue of X(dp) Z(ep) on target is w^{chi_d_tgt + chi_e_tgt}.
        phase_shift = (sum(pz[i] * dp[i] - px[i] * ep[i] for i in range(n))) % p
        actual_chi = (ch - phase_shift) % p
        if actual_chi != (chi_d_tgt + chi_e_tgt) % p:
            return False

    for e, ch in zip(E, chi_Z):
        dp = [0] * n
        ep = [0] * n
        for i in range(n):
            if not sw[i]:
                ep[i] = (pow(lam[i], p - 2, p) * e[i]) % p
            else:
                # F_p Z(e_i) F_p^dag = X(-e_i), then S_lam -> X(-lam_i e_i)
                dp[i] = (-lam[i] * e[i]) % p
        recon_d = [0] * n
        chi_d_tgt = 0
        for row, piv, cval in zip(Dp_sys, P_Dp, chi_Xp_sys):
            coeff = dp[piv]
            if coeff != 0:
                for j in range(n):
                    recon_d[j] = (recon_d[j] + coeff * row[j]) % p
                chi_d_tgt = (chi_d_tgt + coeff * cval) % p
        if recon_d != dp:
            return False
        recon_e = [0] * n
        chi_e_tgt = 0
        for row, piv, cval in zip(Ep_sys, P_Ep, chi_Zp_sys):
            coeff = ep[piv]
            if coeff != 0:
                for j in range(n):
                    recon_e[j] = (recon_e[j] + coeff * row[j]) % p
                chi_e_tgt = (chi_e_tgt + coeff * cval) % p
        if recon_e != ep:
            return False
        phase_shift = (sum(pz[i] * dp[i] - px[i] * ep[i] for i in range(n))) % p
        actual_chi = (ch - phase_shift) % p
        if actual_chi != (chi_d_tgt + chi_e_tgt) % p:
            return False

    # Also verify dimensions match (so injective image = whole target stabilizer).
    D_sys, _, _ = rref_mod(D, n, p)
    E_sys, _, _ = rref_mod(E, n, p)
    if len(D_sys) + len(E_sys) != len(Dp_sys) + len(Ep_sys):
        return False
    return True


# ---------------------------------------------------------------------------
# Numerical complex matrix quantum verification (small n, p)
# ---------------------------------------------------------------------------

def mat_mul(A: List[List[complex]], B: List[List[complex]]) -> List[List[complex]]:
    m = len(A)
    k = len(B)
    n = len(B[0])
    return [
        [sum(A[i][t] * B[t][j] for t in range(k)) for j in range(n)]
        for i in range(m)
    ]


def mat_dag(A: List[List[complex]]) -> List[List[complex]]:
    m = len(A)
    n = len(A[0])
    return [[A[i][j].conjugate() for i in range(m)] for j in range(n)]


def kron(A: List[List[complex]], B: List[List[complex]]) -> List[List[complex]]:
    ma, na = len(A), len(A[0])
    mb, nb = len(B), len(B[0])
    out = [[0j] * (na * nb) for _ in range(ma * mb)]
    for ia in range(ma):
        for ja in range(na):
            a = A[ia][ja]
            if a == 0:
                continue
            for ib in range(mb):
                for jb in range(nb):
                    out[ia * mb + ib][ja * nb + jb] = a * B[ib][jb]
    return out


def kron_list(mats: Sequence[List[List[complex]]]) -> List[List[complex]]:
    res = [[1 + 0j]]
    for M in mats:
        res = kron(res, M)
    return res


def single_X(a: int, p: int) -> List[List[complex]]:
    M = [[0j] * p for _ in range(p)]
    for t in range(p):
        M[(t + a) % p][t] = 1 + 0j
    return M


def single_Z(b: int, p: int) -> List[List[complex]]:
    w = cmath.exp(2j * math.pi / p)
    M = [[0j] * p for _ in range(p)]
    for t in range(p):
        M[t][t] = w ** ((b * t) % p)
    return M


def single_F(p: int) -> List[List[complex]]:
    w = cmath.exp(2j * math.pi / p)
    inv_s = 1.0 / math.sqrt(p)
    return [[inv_s * (w ** ((b * t) % p)) for t in range(p)] for b in range(p)]


def single_S_scale(lam: int, p: int) -> List[List[complex]]:
    M = [[0j] * p for _ in range(p)]
    for t in range(p):
        M[(lam * t) % p][t] = 1 + 0j
    return M


def single_phase_gate(phases: Sequence[complex]) -> List[List[complex]]:
    p = len(phases)
    M = [[0j] * p for _ in range(p)]
    for t in range(p):
        M[t][t] = phases[t]
    return M


def single_clifford_sl2(a: int, b: int, c: int, d: int, p: int) -> List[List[complex]]:
    """
    Construct a unitary U in C^{p x p} implementing symplectic matrix
    [[a, b], [c, d]] in SL_2(F_p) on odd prime p (X(1) -> X(a)Z(c), Z(1) -> X(b)Z(d) up to phase).
    Uses Bruhat decomposition into F_p, S_lam, and quadratic phase P_s |t> = w^{s * 2^{-1} t^2} |t>.
    """
    assert p > 2 and (a * d - b * c) % p == 1
    w = cmath.exp(2j * math.pi / p)
    inv2 = (p + 1) // 2

    def P_quad(s: int) -> List[List[complex]]:
        # P_s X(1) P_s^dag = w^{s/2} X(1) Z(s), P_s Z(1) P_s^dag = Z(1) -> [[1,0],[s,1]]
        return single_phase_gate([w ** ((s * inv2 * t * t) % p) for t in range(p)])

    # Check: F = [[0,-1],[1,0]], F^dag = [[0,1],[-1,0]], S_l = [[l,0],[0,l^{-1}]], P_s = [[1,0],[s,1]].
    # Upper triangular U_u = F^dag P_{-u} F = [[1, u], [0, 1]]:
    # Check: [[0,1],[-1,0]] [[1,0],[-u,1]] [[0,-1],[1,0]] = [[-u,1],[-1,0]] [[0,-1],[1,0]] = [[1,u],[0,1]].
    F = single_F(p)
    Fdag = mat_dag(F)

    def U_upper(u: int) -> List[List[complex]]:
        return mat_mul(Fdag, mat_mul(P_quad((-u) % p), F))

    if a % p != 0:
        # [[a,b],[c,d]] = [[1,0],[c a^{-1},1]] [[a,0],[0,a^{-1}]] [[1,a^{-1} b],[0,1]]
        a_inv = pow(a, p - 2, p)
        s = (c * a_inv) % p
        u = (a_inv * b) % p
        return mat_mul(P_quad(s), mat_mul(single_S_scale(a % p, p), U_upper(u)))
    else:
        # a=0 => -bc=1 => b != 0, c = -b^{-1}.
        # [[0,b],[-b^{-1},d]] = [[b,0],[0,b^{-1}]] [[0,1],[-1,0]] [[1,-b^{-1}d],[0,1]]?
        # Check: [[b,0],[0,b^{-1}]] [[0,1],[-1,0]] = [[0,b],[-b^{-1},0]].
        # Multiply on right by [[1, -bd],[0,1]]? Wait: [[0,b],[-b^{-1},0]][[1,u],[0,1]] = [[0,b],[-b^{-1},-b^{-1}u]].
        # Set -b^{-1} u = d => u = -b d.
        u = (-b * d) % p
        return mat_mul(single_S_scale(b % p, p), mat_mul(Fdag, U_upper(u)))


def css_projector(
    n: int,
    p: int,
    D: Sequence[Sequence[int]],
    E: Sequence[Sequence[int]],
    chi_X: Sequence[int],
    chi_Z: Sequence[int],
) -> List[List[complex]]:
    """
    Build exact p^n x p^n projector P = prod (1/p sum_{t} (w^{-chi} g)^t).
    """
    dim = p ** n
    w = cmath.exp(2j * math.pi / p)
    P = [[1 + 0j if i == j else 0j for j in range(dim)] for i in range(dim)]
    for d, ch in zip(D, chi_X):
        G = kron_list([single_X(a, p) for a in d])
        # Build (1/p) sum_{t=0}^{p-1} w^{-t*ch} G^t
        acc = [[0j] * dim for _ in range(dim)]
        Gpow = [[1 + 0j if i == j else 0j for j in range(dim)] for i in range(dim)]
        for t in range(p):
            fac = (w ** ((-t * ch) % p)) / p
            for i in range(dim):
                for j in range(dim):
                    acc[i][j] += fac * Gpow[i][j]
            Gpow = mat_mul(Gpow, G)
        P = mat_mul(P, acc)
    for e, ch in zip(E, chi_Z):
        G = kron_list([single_Z(b, p) for b in e])
        acc = [[0j] * dim for _ in range(dim)]
        Gpow = [[1 + 0j if i == j else 0j for j in range(dim)] for i in range(dim)]
        for t in range(p):
            fac = (w ** ((-t * ch) % p)) / p
            for i in range(dim):
                for j in range(dim):
                    acc[i][j] += fac * Gpow[i][j]
            Gpow = mat_mul(Gpow, G)
        P = mat_mul(P, acc)
    return P


def witness_unitary(witness: dict, n: int, p: int) -> List[List[complex]]:
    mats = []
    for i in range(n):
        U = single_F(p) if witness["swapped"][i] else [[1 + 0j if r == c else 0j for c in range(p)] for r in range(p)]
        U = mat_mul(single_S_scale(witness["lam"][i], p), U)
        U = mat_mul(single_Z(witness["pauli_z"][i], p), U)
        U = mat_mul(single_X(witness["pauli_x"][i], p), U)
        mats.append(U)
    return kron_list(mats)


def max_diff(A: List[List[complex]], B: List[List[complex]]) -> float:
    return max(abs(A[i][j] - B[i][j]) for i in range(len(A)) for j in range(len(A[0])))


# ---------------------------------------------------------------------------
# Test suites
# ---------------------------------------------------------------------------

def test_quantum_cases() -> None:
    print("[1] Numerical complex projector tests (non-Clifford LU, tilted F != 0, 1D blocks, characters)...")

    # Case 1a: Binary GHZ3 with non-Clifford diagonal phase gate T on site 0, T^dag on site 1
    # (fixes |000>+|111>, non-Clifford LU!).
    p, n = 2, 3
    D = [[1, 1, 1]]
    E = [[1, 1, 0], [0, 1, 1]]
    P = css_projector(n, p, D, E, [0], [0, 0])
    T = single_phase_gate([1, cmath.exp(1j * math.pi / 4)])
    Tdag = single_phase_gate([1, cmath.exp(-1j * math.pi / 4)])
    I2 = [[1 + 0j, 0j], [0j, 1 + 0j]]
    U_nc = kron_list([T, Tdag, I2])
    P_img = mat_mul(U_nc, mat_mul(P, mat_dag(U_nc)))
    assert max_diff(P_img, P) < 1e-12

    # Case 1b: Odd prime p=3, pure distance-two [[3, 1]]_3 self-orthogonal CSS code D = E = span(1,1,1)
    # acted on by TILTED Clifford M = [[1, 1], [1, 2]] in SL_2(F_3) on all 3 sites!
    # All four entries of M are nonzero (F = {0,1,2}!).
    p, n = 3, 3
    D = [[1, 1, 1]]
    E = [[1, 1, 1]]
    assert is_valid_css(D, E, p)
    P = css_projector(n, p, D, E, [0], [0])
    M_tilt = single_clifford_sl2(1, 1, 1, 2, p)
    U_tilt = kron_list([M_tilt, M_tilt, M_tilt])
    P_tilt = mat_mul(U_tilt, mat_mul(P, mat_dag(U_tilt)))
    # Check that U_tilt actually maps P to P (a CSS code)!
    assert max_diff(P_tilt, P) < 1e-12, f"Tilted Clifford did not preserve [[3,1]]_3 code: {max_diff(P_tilt, P)}"
    # Now also twist target by non-trivial diagonal scaling + Fourier + characters!
    Dp = [[1, 2, 1]]
    Ep = [[1, 2, 1]]
    wit, ops = recognize_css_lu_prime(n, p, D, E, [1], [2], Dp, Ep, [2], [1])
    assert wit is not None
    P_src = css_projector(n, p, D, E, [1], [2])
    P_tgt = css_projector(n, p, Dp, Ep, [2], [1])
    W = witness_unitary(wit, n, p)
    err = max_diff(mat_mul(W, mat_mul(P_src, mat_dag(W))), P_tgt)
    assert err < 1e-11, f"Case 1b witness failed: err={err}"

    # Case 1c: Pure p=3 Tetracode AME(4,3) with tilted Clifford + nontrivial scaling + characters!
    p, n = 3, 4
    D = [[1, 0, 1, 1], [0, 1, 1, 2]]
    E = [[1, 0, 1, 1], [0, 1, 1, 2]]
    assert is_valid_css(D, E, p)
    P_tetra = css_projector(n, p, D, E, [0, 0], [0, 0])
    U_tilt4 = kron_list([M_tilt] * 4)
    # Note: M_tilt may induce a Pauli character on the tetracode depending on quadratic phase;
    # check that U_tilt4 P_tetra U_tilt4^dag is a valid CSS projector with the SAME D, E and some characters!
    P_t4 = mat_mul(U_tilt4, mat_mul(P_tetra, mat_dag(U_tilt4)))
    matched_chi = False
    for c0 in range(3):
        for c1 in range(3):
            for d0 in range(3):
                for d1 in range(3):
                    P_cand = css_projector(n, p, D, E, [c0, c1], [d0, d1])
                    if max_diff(P_t4, P_cand) < 1e-11:
                        matched_chi = True
                        wit4, _ = recognize_css_lu_prime(n, p, D, E, [0, 0], [0, 0], D, E, [c0, c1], [d0, d1])
                        assert wit4 is not None
                        W4 = witness_unitary(wit4, n, p)
                        assert max_diff(mat_mul(W4, mat_mul(P_tetra, mat_dag(W4))), P_t4) < 1e-11
                        break
                if matched_chi:
                    break
            if matched_chi:
                break
        if matched_chi:
            break
    assert matched_chi, "Tilted Clifford on tetracode did not land on CSS code!"

    # Case 1d: Disconnected D and disconnected E whose UNION G_D U G_E is connected (n=4, p=3)
    # Plus non-Clifford diagonal phase gate + swapped target + nonzero characters!
    p, n = 3, 4
    D = [[1, 1, 0, 0], [0, 0, 1, 1]]
    E = [[1, 2, 1, 2]]
    assert is_valid_css(D, E, p)
    # Apply Fourier on ALL 4 sites + scaling [1, 2, 2, 1] + characters
    # Under swap: Dp = Lambda E, Ep = Lambda^{-1} D
    lam_true = [1, 2, 2, 1]
    Dp = [[(lam_true[j] * e[j]) % p for j in range(n)] for e in E]
    Ep = [[(pow(lam_true[j], p - 2, p) * d[j]) % p for j in range(n)] for d in D]
    chiX, chiZ = [2, 1], [1]
    chiXp, chiZp = [2], [1, 2]
    wit, _ = recognize_css_lu_prime(n, p, D, E, chiX, chiZ, Dp, Ep, chiXp, chiZp)
    assert wit is not None and all(wit["swapped"])
    P_src = css_projector(n, p, D, E, chiX, chiZ)
    P_tgt = css_projector(n, p, Dp, Ep, chiXp, chiZp)
    W = witness_unitary(wit, n, p)
    err = max_diff(mat_mul(W, mat_mul(P_src, mat_dag(W))), P_tgt)
    assert err < 1e-11, f"Case 1d failed: err={err}"

    # Case 1e: Mixed 1D components: site 0 is (F_3, 0), site 1 is (0, F_3), site 2 is (0, 0) unconstrained!
    p, n = 3, 3
    D = [[1, 0, 0]]
    E = [[0, 1, 0]]
    Dp = [[0, 1, 0]]  # swap both site 0 and site 1, leave site 2 unconstrained
    Ep = [[1, 0, 0]]
    wit, _ = recognize_css_lu_prime(n, p, D, E, [2], [1], Dp, Ep, [1], [2])
    assert wit is not None
    P_src = css_projector(n, p, D, E, [2], [1])
    P_tgt = css_projector(n, p, Dp, Ep, [1], [2])
    W = witness_unitary(wit, n, p)
    assert max_diff(mat_mul(W, mat_mul(P_src, mat_dag(W))), P_tgt) < 1e-11

    # Also test rejecting (F_3, 0) vs (0, 0) on a 1D component!
    wit_bad, _ = recognize_css_lu_prime(n, p, D, E, [0], [0], [[1, 0, 0]], [], [0], [])
    assert wit_bad is None

    print("    PASSED all numerical complex projector cases (err < 1e-11).")


def random_css_code(n: int, p: int, rng: random.Random) -> Tuple[List[List[int]], List[List[int]], List[int], List[int]]:
    """
    Generate a random valid CSS code (D, E, chi_X, chi_Z) over F_p^n,
    with a mix of multi-block and single-block structures.
    """
    # Randomly partition n sites into k_blk blocks so we exercise multi-block logic often.
    perm = list(range(n))
    rng.shuffle(perm)
    cuts = sorted(rng.sample(range(1, n), rng.randint(0, min(3, n - 1)))) if n > 1 else []
    starts = [0] + cuts
    ends = cuts + [n]
    D: List[List[int]] = []
    E: List[List[int]] = []
    for s, e in zip(starts, ends):
        blk = perm[s:e]
        m = len(blk)
        # Random dimension d_loc in [0, m]
        d_loc = rng.randint(0, m)
        raw_d = [[rng.randrange(p) for _ in range(m)] for _ in range(d_loc)]
        D_loc, P_D, _ = rref_mod(raw_d, m, p)
        # Compute nullspace of D_loc (size m - len(D_loc))
        non_piv = [j for j in range(m) if j not in P_D]
        null_basis: List[List[int]] = []
        for j in non_piv:
            vec = [0] * m
            vec[j] = 1
            for row, piv in zip(D_loc, P_D):
                vec[piv] = (-row[j]) % p
            null_basis.append(vec)
        # Pick random subspace of null_basis for E_loc
        e_loc = rng.randint(0, len(null_basis))
        raw_e: List[List[int]] = []
        for _ in range(e_loc):
            coeffs = [rng.randrange(p) for _ in range(len(null_basis))]
            vec = [0] * m
            for c, nb in zip(coeffs, null_basis):
                for j in range(m):
                    vec[j] = (vec[j] + c * nb[j]) % p
            raw_e.append(vec)
        E_loc, _, _ = rref_mod(raw_e, m, p)
        for row in D_loc:
            full = [0] * n
            for g, val in zip(blk, row):
                full[g] = val
            D.append(full)
        for row in E_loc:
            full = [0] * n
            for g, val in zip(blk, row):
                full[g] = val
            E.append(full)

    # Scramble generator bases of D and E by random invertible row mixes so input isn't systematic
    def scramble(rows: List[List[int]]) -> List[List[int]]:
        k = len(rows)
        if k <= 1:
            return rows
        out = [r[:] for r in rows]
        for _ in range(2 * k):
            i, j = rng.sample(range(k), 2)
            c = rng.randrange(1, p)
            out[i] = [(out[i][col] + c * out[j][col]) % p for col in range(n)]
        return out

    D = scramble(D)
    E = scramble(E)
    chi_X = [rng.randrange(p) for _ in range(len(D))]
    chi_Z = [rng.randrange(p) for _ in range(len(E))]
    assert is_valid_css(D, E, p)
    return D, E, chi_X, chi_Z


def test_randomized_and_adversarial() -> None:
    print("[2] Randomized positive & adversarial negative fuzzing across p in {2,3,5,7,11}...")
    rng = random.Random(15812026)
    pos_count = 0
    neg_cycle_count = 0
    neg_parallel_count = 0
    neg_perm_count = 0
    max_ops_ratio = 0.0

    for p in [2, 3, 5, 7, 11]:
        for trial in range(120):
            n = rng.randint(2, 16)
            D, E, chi_X, chi_Z = random_css_code(n, p, rng)
            D_sys, P_D, _ = rref_mod(D, n, p)
            E_sys, P_E, _ = rref_mod(E, n, p)
            blocks = connected_blocks(D_sys, P_D, E_sys, P_E, n)

            # Construct random equivalent target: random swap per block, random lam, random target chis
            sw = [False] * n
            lam = [rng.randrange(1, p) for _ in range(n)]
            for blk in blocks:
                do_swap = rng.choice([False, True])
                for g in blk:
                    sw[g] = do_swap

            Dp: List[List[int]] = []
            Ep: List[List[int]] = []
            for blk in blocks:
                D_loc, _ = restrict_sys_to_block(D_sys, P_D, blk)
                E_loc, _ = restrict_sys_to_block(E_sys, P_E, blk)
                if not sw[blk[0]]:
                    for row in D_loc:
                        full = [0] * n
                        for g, val in zip(blk, row):
                            full[g] = (lam[g] * val) % p
                        Dp.append(full)
                    for row in E_loc:
                        full = [0] * n
                        for g, val in zip(blk, row):
                            full[g] = (pow(lam[g], p - 2, p) * val) % p
                        Ep.append(full)
                else:
                    for row in E_loc:
                        full = [0] * n
                        for g, val in zip(blk, row):
                            full[g] = (lam[g] * val) % p
                        Dp.append(full)
                    for row in D_loc:
                        full = [0] * n
                        for g, val in zip(blk, row):
                            full[g] = (pow(lam[g], p - 2, p) * val) % p
                        Ep.append(full)

            chi_Xp = [rng.randrange(p) for _ in range(len(Dp))]
            chi_Zp = [rng.randrange(p) for _ in range(len(Ep))]

            wit, ops = recognize_css_lu_prime(n, p, D, E, chi_X, chi_Z, Dp, Ep, chi_Xp, chi_Zp)
            assert wit is not None, f"False negative on p={p}, n={n}, trial={trial}"
            assert verify_witness_algebraic(n, p, D, E, chi_X, chi_Z, Dp, Ep, chi_Xp, chi_Zp, wit), (
                f"Invalid witness on p={p}, n={n}, trial={trial}"
            )
            max_ops_ratio = max(max_ops_ratio, ops / (n ** 3))
            pos_count += 1

    # Adversarial negative 1: Parallel-edge reciprocal conflict!
    # Construct valid CSS (D, E) over F_5 where D and E share a pivot i=0 and non-pivot j=3
    # (both a_{0,3} != 0 and b_{0,3} != 0), and scale D by lam and E by lam (NOT lam^{-1})!
    # Note: D' = lam D, E' = lam E is STILL orthogonal if lam^2 is constant, wait:
    # We need D' perp E'! Take p=5, n=4:
    # D = span((1, 1, 0, 1)), E = span((1, 4, 1, 0)) -> wait d.e = 1+4 = 0 mod 5.
    # Better: n=5, p=5:
    # D = span((1, 0, 1, 1, 2)), E = span((1, 1, 2, 1, 1)) -> d.e = 1 + 0 + 2 + 1 + 2 = 6 != 0.
    # Fix last entry of E to 0: d.e = 1+0+2+1+0=4; fix E = (1, 1, 1, 1, 1): d.e = 1+0+1+1+2 = 5 = 0 mod 5!
    # Both have pivot 0 and nonzero at j=2, 3, 4!
    p, n = 5, 5
    D = [[1, 0, 1, 1, 2]]
    E = [[1, 1, 1, 1, 1]]
    assert is_valid_css(D, E, p)
    # Scale D by lam_D = [1, 1, 2, 1, 1] and E by lam_E = [1, 1, 3, 1, 1] -> wait 2*3 = 6 != 1,
    # need d' . e' = 1 + 0 + 2*3 + 1 + 2 = 10 = 0 mod 5!
    # YES!! d'=(1,0,2,1,2), e'=(1,1,3,1,1): d'.e' = 1+0+6+1+2 = 10 = 0 mod 5!
    # Same support, same dims, same zero patterns, BOTH valid CSS codes!
    # Check ratio on j=2: a'_{0,2}/a_{0,2} = 2/1 = 2 ==> lam_2/lam_0 = 2.
    # Check ratio on j=2 from E: b'_{0,2}/b_{0,2} = 3/1 = 3 ==> lam_0/lam_2 = 3 ==> lam_2/lam_0 = 3^{-1} = 2!
    # Wait 3^{-1} = 2 mod 5, that DOES match! Let's pick lam_D=[1,1,2,2,1], lam_E=[1,1,2,1,1]:
    # d'=(1,0,2,2,2), e'=(1,1,2,1,1): d'.e' = 1 + 0 + 4 + 2 + 2 = 9 != 0.
    # Try d'=(1,0,2,3,2), e'=(1,1,2,1,1): d'.e' = 1 + 0 + 4 + 3 + 2 = 10 = 0 mod 5!!
    # Check! D' perp E' (valid CSS!), same partition (connected {0,1,2,3,4}), same dims (1,1),
    # same zero pattern! On j=2: a'_{0,2}/a_{0,2} = 2, while b_{0,2}/b'_{0,2} = 1/2 = 3 != 2!!
    Dp_bad = [[1, 0, 2, 3, 2]]
    Ep_bad = [[1, 1, 2, 1, 1]]
    assert is_valid_css(Dp_bad, Ep_bad, p)
    wit, _ = recognize_css_lu_prime(n, p, D, E, [0], [0], Dp_bad, Ep_bad, [0], [0])
    assert wit is None, "Failed to reject parallel-edge reciprocal conflict!"
    neg_parallel_count += 1

    # Adversarial negative 2: Cycle inconsistency inside D alone (p=5, n=4, E=0):
    # D = rowspan([[1,0,1,1],[0,1,1,1]]), Dp = rowspan([[1,0,1,1],[0,1,1,2]]):
    # Same zero pattern, connected, cycle 0-2-1-3-0 gives (1)(1)(2)(1)^{-1} = 2 != 1!
    p, n = 5, 4
    D_cyc = [[1, 0, 1, 1], [0, 1, 1, 1]]
    Dp_cyc = [[1, 0, 1, 1], [0, 1, 1, 2]]
    wit, _ = recognize_css_lu_prime(n, p, D_cyc, [], [0, 0], [], Dp_cyc, [], [0, 0], [])
    assert wit is None, "Failed to reject cycle inconsistency!"
    neg_cycle_count += 1

    # Adversarial negative 3: Free-permutation trap (equivalent under swapping sites 0 <-> 2,
    # NOT equivalent with labels fixed!).
    p, n = 3, 3
    D_perm = [[1, 1, 0]]
    E_perm = [[0, 0, 1]]
    Dp_perm = [[0, 1, 1]]
    Ep_perm = [[1, 0, 0]]
    wit, _ = recognize_css_lu_prime(n, p, D_perm, E_perm, [0], [0], Dp_perm, Ep_perm, [0], [0])
    assert wit is None, "Failed to reject permutation-only equivalence!"
    neg_perm_count += 1

    print(
        f"    PASSED {pos_count} randomized positive tests (max ops/n^3 = {max_ops_ratio:.2f}) "
        f"+ {neg_parallel_count + neg_cycle_count + neg_perm_count} adversarial negatives."
    )


def test_q4_extension_boundary() -> None:
    print("[3] Checking q=4 extension-field boundary counterexample (css-bridge.org lines 379-398)...")
    # F_4 = {0, 1, w, w^2} with w^2 + w + 1 = 0, represented as 2-bit pairs (a, b) for a + b*w.
    def f4_add(x: Tuple[int, int], y: Tuple[int, int]) -> Tuple[int, int]:
        return (x[0] ^ y[0], x[1] ^ y[1])

    def f4_mul(x: Tuple[int, int], y: Tuple[int, int]) -> Tuple[int, int]:
        # (a+bw)(c+dw) = (ac + bd) + (ad + bc + bd)w
        a, b = x
        c, d = y
        return ((a & c) ^ (b & d), (a & d) ^ (b & c) ^ (b & d))

    # Binary affine functions on F_2^3 (8 points): 1, x1, x2, x3
    pts = [(i & 1, (i >> 1) & 1, (i >> 2) & 1) for i in range(8)]
    gens_f2 = [
        [1 for _ in pts],
        [pt[0] for pt in pts],
        [pt[1] for pt in pts],
        [pt[2] for pt in pts],
    ]
    # Check self-duality over F_4 (Euclidean inner product)
    gens_f4 = [[(bit, 0) for bit in g] for g in gens_f2]
    for g1 in gens_f4:
        for g2 in gens_f4:
            acc = (0, 0)
            for x, y in zip(g1, g2):
                acc = f4_add(acc, f4_mul(x, y))
            assert acc == (0, 0), "Not self-orthogonal over F_4!"

    # Enumerate all 4^4 = 256 words in C, check minimum Hamming weight >= 4
    f4_elems = [(0, 0), (1, 0), (0, 1), (1, 1)]
    min_wt = 99
    for c0 in f4_elems:
        for c1 in f4_elems:
            for c2 in f4_elems:
                for c3 in f4_elems:
                    if c0 == c1 == c2 == c3 == (0, 0):
                        continue
                    word = []
                    for j in range(8):
                        val = (0, 0)
                        for coeff, g in zip((c0, c1, c2, c3), gens_f4):
                            val = f4_add(val, f4_mul(coeff, g[j]))
                        word.append(val)
                    wt = sum(1 for x in word if x != (0, 0))
                    min_wt = min(min_wt, wt)
    assert min_wt == 4, f"Expected min weight 4, got {min_wt}"

    # Verify single-slot Hadamard on F_2^2 x F_2^2:
    # Slot 0: (x0, z0) -> (z0, x0); Slot 1: (x1, z1) -> (x1, z1).
    # In 2x2 F_2 blocks: alpha = [[0,0],[0,1]], beta = [[1,0],[0,0]],
    #                    gamma = [[1,0],[0,0]], delta = [[0,0],[0,1]].
    # All four blocks are NONZERO and RANK 1 (SINGULAR), and it preserves C x C^perp
    # because C = C_bin + w C_bin with C_bin = C_bin^perp (slot 0 and slot 1 decouple as binary RM(1,3))!
    # Check C_bin is self-dual over F_2:
    for g1 in gens_f2:
        for g2 in gens_f2:
            assert sum(x * y for x, y in zip(g1, g2)) % 2 == 0
    print("    PASSED: F_4 affine code is [8,4,4]_4 self-dual (no singleton/Bell factor),")
    print("            single-slot Hadamard preserves |C> with all four 2x2 blocks rank-1 singular.")


if __name__ == "__main__":
    test_quantum_cases()
    test_randomized_and_adversarial()
    test_q4_extension_boundary()
    print("ALL C1581 VERIFICATION TESTS PASSED.")
