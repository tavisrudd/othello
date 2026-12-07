"""Linear algebra of the graph-functional evaluation (Selmer paper, Theorem 3.2(3)) over F_7.

Implemented from the formulas of the Selmer paper, Section 3.1 (eq:I0, eq:c, eq:system) only:
  V = W_x + W_y, basis x_0..x_4 (index 0..4), y_0..y_4 (index 5..9), x_i <-> e_i - e_5;
  omega(x_i, y_j) = delta_ij + 1;  I_0 on wedge^2 V;  tau_g = wedge^2(g^{-1}|W_x + p g^{-1}|W_y);
  c = sum_h c_h h,  c_h = [h=1] - (1 + 5(#Fix h - 1))/60;  c acts on wedge^2 V by sum c_h h^*,
  h^* = wedge^2(h^{-1}|W_x + h^{-1}|W_y);
  L = A5-invariant linear forms on wedge^3 W_x (x) wedge^2 W_y (zero on other summands);
  m_{g,i}(l) = sum_{al,be} (I_0^{-1})_{al,be} l(x_i ^ xi_al ^ tau_g(c xi_be));
  D(l) = sum_{I,J} sgn(I,J) l(x_I ^ y_J).
"""
from itertools import combinations

import os

import numpy as np

from a5 import A5, IDENT, inverse, nfix

ELL = int(os.environ["CERT_ELL"])  # C1391: was the constant 7


def inv7(a):
    return pow(int(a) % ELL, -1, ELL)


def solve_mod(A, b, ell=ELL):
    """Solve A z = b mod ell; returns (z or None, rank)."""
    A = [list(map(int, r)) for r in A]
    n = len(A[0])
    M = [r + [int(bi)] for r, bi in zip(A, b)]
    piv, rr = [], 0
    for c in range(n):
        pr = next((i for i in range(rr, len(M)) if M[i][c] % ell), None)
        if pr is None:
            continue
        M[rr], M[pr] = M[pr], M[rr]
        iv = inv7(M[rr][c])
        M[rr] = [(v * iv) % ell for v in M[rr]]
        for i in range(len(M)):
            if i != rr and M[i][c] % ell:
                f = M[i][c]
                M[i] = [(vi - f * vr) % ell for vi, vr in zip(M[i], M[rr])]
        piv.append(c)
        rr += 1
    for i in range(rr, len(M)):
        if M[i][n] % ell:
            return None, rr
    z = [0] * n
    for i, c in enumerate(piv):
        z[c] = M[i][n]
    return z, rr


def nullspace_mod(A, n, ell=ELL):
    A = [list(map(int, r)) for r in A]
    M = [r[:] for r in A]
    piv, rr = [], 0
    for c in range(n):
        pr = next((i for i in range(rr, len(M)) if M[i][c] % ell), None)
        if pr is None:
            continue
        M[rr], M[pr] = M[pr], M[rr]
        iv = inv7(M[rr][c])
        M[rr] = [(v * iv) % ell for v in M[rr]]
        for i in range(len(M)):
            if i != rr and M[i][c] % ell:
                f = M[i][c]
                M[i] = [(vi - f * vr) % ell for vi, vr in zip(M[i], M[rr])]
        piv.append(c)
        rr += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * n
        v[fc] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-M[i][fc]) % ell
        basis.append(v)
    return basis


def mat_inv_mod(A, ell=ELL):
    n = len(A)
    cols = []
    for j in range(n):
        e = [1 if i == j else 0 for i in range(n)]
        z, rk = solve_mod(A, e, ell)
        assert z is not None and rk == n, "singular"
        cols.append(z)
    return np.array(cols, dtype=np.int64).T % ell


def W_matrix(g):
    """Matrix of g^{-1} on W in the basis e_i - e_5 (i=0..4): column i = coords of
    g^{-1}(e_i - e_5) = e_{g^{-1} i} - e_{g^{-1} 5}."""
    gi = inverse(g)
    M = np.zeros((5, 5), dtype=np.int64)
    for i in range(5):
        a, b = gi[i], gi[5]
        if a != 5:
            M[a, i] += 1
        if b != 5:
            M[b, i] -= 1
    return M


PAIRS = list(combinations(range(10), 2))
PAIR_IDX = {pr: k for k, pr in enumerate(PAIRS)}
X3Y2 = [(I, J) for I in combinations(range(5), 3) for J in combinations(range(5), 2)]
X3Y2_IDX = {m: k for k, m in enumerate(X3Y2)}


def wedge2(A):
    W = np.zeros((45, 45), dtype=np.int64)
    for col, (c, d) in enumerate(PAIRS):
        for row, (a, b) in enumerate(PAIRS):
            W[row, col] = A[a, c] * A[b, d] - A[a, d] * A[b, c]
    return W % ELL


def omega():
    O = np.zeros((10, 10), dtype=np.int64)
    for i in range(5):
        for j in range(5):
            O[i, 5 + j] = (1 if i == j else 0) + 1
            O[5 + j, i] = -O[i, 5 + j]
    return O


def I0_matrix():
    O = omega()
    G = np.zeros((45, 45), dtype=np.int64)
    for al, (a, b) in enumerate(PAIRS):
        for be, (c, d) in enumerate(PAIRS):
            G[al, be] = O[a, b] * O[c, d] - O[a, c] * O[b, d] + O[a, d] * O[b, c]
    return G % ELL


def sort_sign(seq):
    """(sign, sorted tuple) of a sequence of distinct ints; sign 0 if repeated."""
    if len(set(seq)) < len(seq):
        return 0, None
    s, arr = 1, list(seq)
    for i in range(len(arr)):
        for j in range(len(arr) - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                s = -s
    return s, tuple(arr)


def monomial_index(sorted5):
    I = tuple(v for v in sorted5 if v < 5)
    J = tuple(v - 5 for v in sorted5 if v >= 5)
    if len(I) != 3:
        return None
    return X3Y2_IDX[(I, J)]


def action_x3y2(M):
    """Matrix of wedge^3 M (x) wedge^2 M on the 100-dim summand (M acting on W)."""
    A = np.zeros((10, 10), dtype=np.int64)
    A[:5, :5] = M
    A[5:, 5:] = M
    out = np.zeros((100, 100), dtype=np.int64)
    for col, (I, J) in enumerate(X3Y2):
        idx = list(I) + [5 + j for j in J]
        # image = wedge of columns A[:, idx]; expand via minors on each target monomial
        for row, (I2, J2) in enumerate(X3Y2):
            idx2 = list(I2) + [5 + j for j in J2]
            sub = A[np.ix_(idx2, idx)]
            out[row, col] = int(round(np.linalg.det(sub)))  # small integer matrices
    return out % ELL


def invariant_forms():
    """Basis of L (row vectors of length 100) over F_7."""
    rows = []
    for g in A5:
        Ag = action_x3y2(W_matrix(g))
        # l . Ag = l  <=>  (Ag^T - I) l = 0
        Mt = (Ag.T - np.eye(100, dtype=np.int64)) % ELL
        rows.extend(Mt.tolist())
    return nullspace_mod(rows, 100)


def c_coeffs():
    inv60 = inv7(60)
    return {g: (((1 if g == IDENT else 0) - (1 + 5 * (nfix(g) - 1)) * inv60) % ELL) for g in A5}


def wedge5_table():
    """T[i][al][ga] = (sign, monomial index or None) of x_i ^ xi_al ^ xi_ga."""
    tab = {}
    for i in range(5):
        for al, (a, b) in enumerate(PAIRS):
            for ga, (c, d) in enumerate(PAIRS):
                sg, srt = sort_sign((i, a, b, c, d))
                if sg == 0:
                    continue
                mi = monomial_index(srt)
                if mi is None:
                    continue
                tab[(i, al, ga)] = (sg, mi)
    return tab


class DetectorSystem:
    def __init__(self, p):
        self.p = p
        self.Lbasis = np.array(invariant_forms(), dtype=np.int64) % ELL  # (dimL, 100)
        self.dimL = len(self.Lbasis)
        I0 = I0_matrix()
        self.I0inv = mat_inv_mod(I0.tolist())
        cc = c_coeffs()
        self.c = cc
        Cmat = np.zeros((45, 45), dtype=np.int64)
        for h in A5:
            M = W_matrix(h)
            Cmat = (Cmat + cc[h] * wedge2(np.block([[M, np.zeros((5, 5), dtype=np.int64)], [np.zeros((5, 5), dtype=np.int64), M]]))) % ELL
        self.Cmat = Cmat
        tab = wedge5_table()
        # Phi_l[i] = 45x45 matrix: Phi_l[i][al, ga] = l(x_i ^ xi_al ^ xi_ga)
        self.Phi = np.zeros((self.dimL, 5, 45, 45), dtype=np.int64)
        for (i, al, ga), (sg, mi) in tab.items():
            self.Phi[:, i, al, ga] = (self.Phi[:, i, al, ga] + sg * self.Lbasis[:, mi]) % ELL
        self.m = {}
        pm = p % ELL
        for g in A5:
            M = W_matrix(g)
            Z = np.zeros((5, 5), dtype=np.int64)
            tau = wedge2(np.block([[M, Z], [Z, (pm * M) % ELL]]))
            N = (tau @ self.Cmat) % ELL
            for i in range(5):
                # m = sum_{al,be} I0inv[al,be] * sum_ga Phi[al,ga] N[ga,be]
                PN = np.einsum("kag,gb->kab", self.Phi[:, i], N) % ELL
                self.m[(g, i)] = (np.einsum("kab,ab->k", PN, self.I0inv) % ELL)
        self.Dvec = self.D_star([(k, 5) for k in range(5)])

    def D_star(self, edges):
        """D for a star of edge maps f_{i_k j_k}, k = 1..5: factor k carries classes
        X_k = x_{i_k} - x_{j_k}, Y_k = y_{i_k} - y_{j_k} (x_5 = y_5 = 0).  Returns the form
        on L as a dimL-vector."""
        def vec(i, j, off):
            v = np.zeros(10, dtype=np.int64)
            if i != 5:
                v[off + i] += 1
            if j != 5:
                v[off + j] -= 1
            return v

        Xs = [vec(i, j, 0) for (i, j) in edges]
        Ys = [vec(i, j, 5) for (i, j) in edges]
        total = np.zeros(100, dtype=np.int64)
        for I in combinations(range(5), 3):
            J = tuple(k for k in range(5) if k not in I)
            sgn, _ = sort_sign(list(I) + list(J))
            vecs = [Xs[k] for k in I] + [Ys[k] for k in J]
            # expand the wedge of 5 vectors in the standard basis, keep x3y2 monomials
            for idx2, (I2, J2) in enumerate(X3Y2):
                cols = list(I2) + [5 + j for j in J2]
                sub = np.array([[v[cidx] for cidx in cols] for v in vecs], dtype=np.int64)
                total[idx2] += sgn * int(round(np.linalg.det(sub)))
        total %= ELL
        return (self.Lbasis @ total) % ELL

    def kappa_solution(self):
        """kappa with sum kappa_{g,i} m_{g,i} = (p-1)^2/10 D on L."""
        keys = sorted(self.m.keys())
        A = np.array([self.m[k] for k in keys], dtype=np.int64).T  # dimL x 300
        scale = ((self.p - 1) ** 2 * inv7(10)) % ELL
        target = (scale * self.Dvec) % ELL
        z, rk = solve_mod(A.tolist(), target.tolist())
        return keys, z, rk

    def m_rank(self):
        keys = sorted(self.m.keys())
        A = [list(map(int, self.m[k])) for k in keys]
        return len(A[0]) - len(nullspace_mod(A, self.dimL))

    def b_vector(self, logsig):
        """b_{g,i} = sum_h c_h log sigma_{hg,i}; logsig[(h)] = 5-vector (i=0..4)."""
        from a5 import compose
        b = {}
        for g in A5:
            for i in range(5):
                b[(g, i)] = sum(self.c[h] * logsig[compose(h, g)][i] for h in A5) % ELL
        return b

    def evaluate(self, logsig):
        """Return dict with value via kappa (8 sum kappa b) and via l_S (2 (p-1)^2/10 D(l_S))."""
        b = self.b_vector(logsig)
        keys, kap, rk = self.kappa_solution()
        assert kap is not None, "D not in span of m_{g,i}"
        val_kappa = (8 * sum(kk * b[k] for kk, k in zip(kap, keys))) % ELL
        # l_S: m_{g,i}(l_S) = 4 b_{g,i}
        A = [list(map(int, self.m[k])) for k in keys]
        rhs = [(4 * b[k]) % ELL for k in keys]
        z, rk2 = solve_mod(A, rhs)
        consistent = z is not None
        val_lS = None
        if consistent:
            scale = (2 * (self.p - 1) ** 2 * inv7(10)) % ELL
            val_lS = (scale * int(np.dot(z, self.Dvec))) % ELL
        return {"value_kappa": int(val_kappa), "lS_system_consistent": consistent,
                "value_lS": None if val_lS is None else int(val_lS), "m_rank": rk2, "lS": z}

    def star_value(self, logsig, edges):
        b = self.b_vector(logsig)
        keys = sorted(self.m.keys())
        A = [list(map(int, self.m[k])) for k in keys]
        rhs = [(4 * b[k]) % ELL for k in keys]
        z, _ = solve_mod(A, rhs)
        Ds = self.D_star(edges)
        # D_star must lie in span of the m's for the value to be determined by l_S
        _, rk_aug = solve_mod(np.array([self.m[k] for k in keys]).T.tolist(), Ds.tolist())
        in_span = solve_mod(np.array([self.m[k] for k in keys]).T.tolist(), Ds.tolist())[0] is not None
        scale = (2 * (self.p - 1) ** 2 * inv7(10)) % ELL
        return {"D_star": [int(v) for v in Ds], "in_span": in_span,
                "value": int((scale * int(np.dot(z, Ds))) % ELL)}
