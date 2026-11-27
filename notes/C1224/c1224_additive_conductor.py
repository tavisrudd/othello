#!/usr/bin/env sage -python
"""C1224: exact check of additive (F_p-linear) MDS conductor rigidity.

For F_q-linear MDS codes E, F <= F_q^n (q = p^e) this computes

    Cond_{F_p}(E, F) = { alpha in End_{F_p}(F_q)^n : alpha(E) <= F }

as the kernel of an explicit F_p-linear system and compares it with three
independent predictions:

  (P1) Galois-sector formula: e * sum_tau dim_{F_q} (tau(E) * F^perp)^perp,
       tau running over Gal(F_q/F_p) (Schur products; no F_p system);
  (P2) cross-ratio prediction: e * #{tau : tau(N_E) = N_F}, N the normalized
       systematic matrix (canonical diagonal-equivalence representative);
  (P3) closed form: 0, or e * [F_q : K_E] when K_E = K_F and some
       sigma in Gal(K_E/F_p) matches the cross-ratios.

It also checks, on every kernel, full support (exhaustive when small, seeded
sample otherwise), sigma-semilinearity over the cross-ratio field K_E with one
global sigma, the number of nonzero Galois sectors, and invariance of K_E over
all information sets.  For selected codes it enumerates the whole fixed-
coordinate additive label algebra and counts its trace-symplectic elements,
separating single-automorphism (semilinear) elements from sector-mixing ones.
A pencil sweep covers every t in the regular non-GRS locus U over F_9, F_25,
F_27, F_49.

Replay (from the repository root):
    nix shell nixpkgs#sage -c sage -python notes/C1224/c1224_additive_conductor.py \
        --out notes/C1224/c1224-certificate.json
    nix shell nixpkgs#sage -c sage -python notes/C1224/c1224_additive_conductor.py \
        --check notes/C1224/c1224-certificate.json
"""

import argparse
import itertools
import json
import os
import sys
import tempfile

import numpy as np
from sage.all import GF, matrix, vector, set_random_seed, random_matrix, Subsets, ZZ

SCHEMA = "c1224-additive-conductor/1"
EXP = {9: 2, 25: 2, 27: 3, 49: 2}


# ---------------------------------------------------------------- field data
class Field:
    def __init__(self, p, e):
        self.p, self.e, self.q = p, e, p ** e
        self.F = GF(p ** e, "a")
        self.a = self.F.gen()
        self.Fp = GF(p)
        _, _, self.to_V = self.F.vector_space(map=True)
        for j in range(e):  # power basis convention, asserted
            assert list(self.to_V(self.a ** j)) == [1 if i == j else 0 for i in range(e)]
        self.basis = [self.a ** j for j in range(e)]
        # multiplication matrices and trace Gram matrix
        self._mul = {}
        self.T = matrix(self.Fp, e, e, lambda r, s: (self.basis[r] * self.basis[s]).trace())

    def vec(self, x):
        return self.to_V(x)

    def mul(self, h):
        if h not in self._mul:
            self._mul[h] = matrix(self.Fp, [list(self.vec(h * b)) for b in self.basis]).transpose()
        return self._mul[h]

    def frob(self, x, r):
        return x ** (self.p ** r)

    def subfield_degree(self, elems):
        """Degree f of the smallest subfield F_{p^f} containing elems."""
        for f in sorted(d for d in ZZ(self.e).divisors()):
            if all(self.frob(x, f) == x for x in elems):
                return int(f)
        raise AssertionError

    def gen_subfield(self, f):
        """A generator of F_{p^f} (primitive element power)."""
        return self.a ** ((self.q - 1) // (self.p ** f - 1)) if f < self.e else self.a

    def s(self, x):
        return str(x)


# ---------------------------------------------------------------- codes
def is_mds(G):
    k, n = G.nrows(), G.ncols()
    return all(G.matrix_from_columns(list(S)).det() != 0 for S in itertools.combinations(range(n), k))


def dual(G):
    return G.right_kernel_matrix()


def frob_mat(Fd, G, r):
    return G.apply_map(lambda x: Fd.frob(x, r))


def normalized(G):
    """Normalized systematic matrix on the first k coordinates."""
    k, n = G.nrows(), G.ncols()
    S = G.matrix_from_columns(list(range(k))).inverse() * G
    A = S.matrix_from_columns(list(range(k, n)))
    if A.nrows() == 0 or A.ncols() == 0:
        return A
    return matrix(G.base_ring(), A.nrows(), A.ncols(),
                  lambda i, j: A[i, j] * A[0, 0] / (A[i, 0] * A[0, j]))


def cross_ratios(G, I):
    k, n = G.nrows(), G.ncols()
    J = [j for j in range(n) if j not in I]
    S = G.matrix_from_columns(list(I)).inverse() * G
    A = S.matrix_from_columns(J)
    out = []
    for i1, i2 in itertools.combinations(range(k), 2):
        for j1, j2 in itertools.combinations(range(n - k), 2):
            out.append(A[i2, j1] * A[i1, j2] / (A[i1, j1] * A[i2, j2]))
    return out


def cross_ratio_field_degree(Fd, G, all_sets=True):
    k, n = G.nrows(), G.ncols()
    sets = list(itertools.combinations(range(n), k)) if all_sets else [tuple(range(k))]
    degs = sorted({Fd.subfield_degree(cross_ratios(G, I)) for I in sets})
    assert len(degs) == 1, ("K_E depends on information set", degs)
    # the normalized entries at one set generate the same field
    assert Fd.subfield_degree(list(normalized(G).list())) == degs[0]
    return degs[0]


# ---------------------------------------------------------------- conductors
def additive_conductor(Fd, GE, GF_):
    """Kernel basis of the F_p-linear system alpha(E) <= F; each element is a
    list of n e-by-e matrices over F_p."""
    e, n = Fd.e, GE.ncols()
    HF = dual(GF_)
    nv = n * e * e
    rows = []
    for g in GE.rows():
        for b in Fd.basis:
            x = [b * xi for xi in g]
            vx = [Fd.vec(xi) for xi in x]
            for h in HF.rows():
                block = [[0] * nv for _ in range(e)]
                for i in range(n):
                    mh = Fd.mul(h[i])
                    for t in range(e):
                        for r in range(e):
                            c = mh[t, r]
                            if c == 0:
                                continue
                            for s in range(e):
                                if vx[i][s] != 0:
                                    block[t][(i * e + r) * e + s] += c * vx[i][s]
                rows.extend(block)
    M = matrix(Fd.Fp, rows)
    K = M.right_kernel_matrix()
    basis = []
    for v in K.rows():
        basis.append([matrix(Fd.Fp, e, e, list(v[i * e * e:(i + 1) * e * e])) for i in range(n)])
    return basis


def linear_conductor_dim(GE, GF_):
    """dim_{F_q} Cond(E,F) = n - dim(E * F^perp) (Schur product)."""
    HF = dual(GF_)
    prods = [g.pairwise_product(h) for g in GE.rows() for h in HF.rows()]
    if not prods:
        return GE.ncols()
    return GE.ncols() - matrix(GE.base_ring(), prods).rank()


def sectors_of(Fd, alpha):
    """Set of r with nonzero Frob^r component in alpha (componentwise)."""
    # alpha_i = sum_r s_r * Frob^r ; recover via alpha_i(m_x u) eigen-structure:
    # evaluate on the basis and solve the Moore system.
    e = Fd.e
    out = set()
    moore = matrix(Fd.F, e, e, lambda j, r: Fd.frob(Fd.basis[j], r))
    minv = moore.inverse()
    for Ai in alpha:
        imgs = vector(Fd.F, [sum(Ai[t, j] * Fd.basis[t] for t in range(e)) for j in range(e)])
        coeffs = minv * imgs
        out |= {r for r in range(e) if coeffs[r] != 0}
    return out


def combos(Fd, basis, limit, seed):
    """All nonzero combinations if p^dim <= limit, else a seeded sample."""
    D = len(basis)
    p = Fd.p
    if D == 0:
        return [], True
    if p ** D <= limit:
        cs = [c for c in itertools.product(range(p), repeat=D) if any(c)]
        exhaustive = True
    else:
        rng = np.random.default_rng(seed)
        cs = [tuple(int(x) for x in rng.integers(0, p, D)) for _ in range(limit)]
        cs = [c for c in cs if any(c)]
        exhaustive = False
    out = []
    for c in cs:
        out.append([sum((Fd.Fp(ci) * b[i] for ci, b in zip(c, basis)),
                        matrix(Fd.Fp, Fd.e, Fd.e)) for i in range(len(basis[0]))])
    return out, exhaustive


def semilinear_sigma(Fd, alpha, f):
    """Return the r in [0,f) with alpha_i(x u) = x^{p^r} alpha_i(u) for x a
    generator of F_{p^f}, at every coordinate; None if no such r."""
    x = Fd.gen_subfield(f)
    mx = Fd.mul(x)
    hits = [r for r in range(f) if all(Ai * mx == Fd.mul(Fd.frob(x, r)) * Ai for Ai in alpha)]
    return hits


def analyse_pair(Fd, name, GE, GF_, seed):
    e, n, k = Fd.e, GE.ncols(), GE.nrows()
    assert is_mds(GE) and is_mds(GF_)
    basis = additive_conductor(Fd, GE, GF_)
    D = len(basis)
    p1 = e * sum(linear_conductor_dim(frob_mat(Fd, GE, r), GF_) for r in range(e))
    NE, NF = normalized(GE), normalized(GF_)
    taus = [r for r in range(e) if frob_mat(Fd, NE, r) == NF]
    p2 = e * len(taus)
    has_cr = (k >= 2 and n - k >= 2)
    fE = cross_ratio_field_degree(Fd, GE) if has_cr else 1
    fF = cross_ratio_field_degree(Fd, GF_) if has_cr else 1
    assert len(taus) in (0, e // fE), (name, taus, fE)
    if taus:
        assert fE == fF, (name, fE, fF)
    p3 = e * (e // fE) if (fE == fF and taus) else 0
    rec = {
        "name": name, "q": Fd.q, "p": Fd.p, "e": e, "n": n, "k": k, "modulus": str(Fd.F.modulus()),
        "f_KE": fE, "f_KF": fF,
        "dim_Fp_direct": D, "pred_galois_sectors": p1, "pred_cross_ratio": p2,
        "pred_closed_form": p3, "matching_taus": taus,
        "GE": [[Fd.s(x) for x in row] for row in GE.rows()],
        "GF": [[Fd.s(x) for x in row] for row in GF_.rows()],
    }
    assert D == p1 == p2 == p3, rec
    if D:
        elems, exh = combos(Fd, basis, 4096, seed)
        rec["support_checked"] = len(elems)
        rec["support_exhaustive"] = exh
        assert all(all(Ai != 0 for Ai in al) for al in elems), "non-full support"
        sig = None
        secs = set()
        for al in basis + elems[:64]:
            hits = semilinear_sigma(Fd, al, fE)
            assert len(hits) == 1, (name, hits)
            sig = hits[0] if sig is None else sig
            assert hits[0] == sig, "sigma not global"
            secs |= sectors_of(Fd, al)
        # not semilinear over any strictly larger subfield (when d > 1)
        for f2 in ZZ(e).divisors():
            if f2 > fE and f2 % fE == 0:
                assert any(len(semilinear_sigma(Fd, al, int(f2))) == 0 for al in basis), "larger field"
        rec["sigma_frob_power_on_KE"] = sig
        rec["nonzero_galois_sectors"] = sorted(secs)
        assert sorted(secs) == taus
        assert len(secs) == e // fE
    return rec, basis


# ---------------------------------------------------------------- symplectic
def label_algebra_symplectic(Fd, G, limit=400000, chunk=20000):
    """Enumerate the fixed-coordinate additive label algebra of L_C = C_X + C^perp_Z
    and count trace-symplectic elements by Galois type."""
    Gd = dual(G)
    blocks = {
        "alpha": additive_conductor(Fd, G, G),     # X->X : C -> C
        "beta": additive_conductor(Fd, Gd, G),     # Z->X : C^perp -> C
        "gamma": additive_conductor(Fd, G, Gd),    # X->Z : C -> C^perp
        "delta": additive_conductor(Fd, Gd, Gd),   # Z->Z : C^perp -> C^perp
    }
    dims = {b: len(v) for b, v in blocks.items()}
    D = sum(dims.values())
    p, e, n = Fd.p, Fd.e, G.ncols()
    if p ** D > limit:
        return {"block_dims": dims, "enumerated": False}
    # basis tensors: shape (D, n, 2e, 2e)
    bt = []
    for bname, (r0, c0) in (("alpha", (0, 0)), ("beta", (0, 1)), ("gamma", (1, 0)), ("delta", (1, 1))):
        for b in blocks[bname]:
            arr = np.zeros((n, 2 * e, 2 * e), dtype=np.int64)
            for i in range(n):
                arr[i, r0 * e:(r0 + 1) * e, c0 * e:(c0 + 1) * e] = np.array(b[i].change_ring(ZZ), dtype=np.int64)
            bt.append(arr)
    bt = np.array(bt)
    T = np.array(Fd.T.change_ring(ZZ), dtype=np.int64)
    Om = np.zeros((2 * e, 2 * e), dtype=np.int64)
    Om[:e, e:] = T
    Om[e:, :e] = (-T) % p
    x = Fd.a
    mx = np.array(Fd.mul(x).change_ring(ZZ), dtype=np.int64)
    Mx = np.zeros((2 * e, 2 * e), dtype=np.int64)
    Mx[:e, :e] = mx
    Mx[e:, e:] = mx
    Mt = []
    for r in range(e):
        m = np.array(Fd.mul(Fd.frob(x, r)).change_ring(ZZ), dtype=np.int64)
        z = np.zeros((2 * e, 2 * e), dtype=np.int64)
        z[:e, :e] = m
        z[e:, e:] = m
        Mt.append(z)
    total = p ** D
    nsym = 0
    by_tau = {r: 0 for r in range(e)}
    mixed = 0
    powers = p ** np.arange(D, dtype=np.int64)
    for start in range(0, total, chunk):
        idx = np.arange(start, min(total, start + chunk), dtype=np.int64)
        coeffs = (idx[:, None] // powers[None, :]) % p
        g = np.einsum("cd,dnij->cnij", coeffs, bt) % p
        lhs = np.einsum("cnki,kl,cnlj->cnij", g, Om, g) % p
        ok = np.all(lhs == Om[None, None], axis=(1, 2, 3))
        gs = g[ok]
        nsym += int(gs.shape[0])
        if gs.shape[0] == 0:
            continue
        left = np.einsum("cnij,jk->cnik", gs, Mx) % p
        semi = np.zeros(gs.shape[0], dtype=bool)
        for r in range(e):
            right = np.einsum("ij,cnjk->cnik", Mt[r], gs) % p
            hit = np.all(left == right, axis=(1, 2, 3))
            by_tau[r] += int(hit.sum())
            semi |= hit
        mixed += int((~semi).sum())
    return {"block_dims": dims, "enumerated": True, "algebra_size": total,
            "symplectic_count": nsym, "semilinear_count_by_frob_power": by_tau,
            "sector_mixing_symplectic_count": mixed}


# ---------------------------------------------------------------- generators
def random_mds(Fd, k, n, seed):
    set_random_seed(seed)
    while True:
        G = random_matrix(Fd.F, k, n)
        if G.rank() == k and is_mds(G):
            return G.echelon_form()


def rand_diag(Fd, n, seed):
    set_random_seed(seed)
    return [Fd.F.random_element() or Fd.F.one() for _ in range(n)]


def scale(G, d):
    return matrix(G.base_ring(), [[x * di for x, di in zip(row, d)] for row in G.rows()])


def lift(Fd, rows):
    return matrix(Fd.F, [[Fd.F(x) for x in row] for row in rows])


def hexacode(Fd):
    """[6,3,4]_4 hexacode, embedded in F_{2^e} (e even) through F_4 = {0,1,w,w^2}."""
    w = Fd.gen_subfield(2)
    return matrix(Fd.F, [[1, 0, 0, 1, w, w], [0, 1, 0, w, 1, w], [0, 0, 1, w, w, 1]])


def pencil_H(Fd, t):
    cols = [(0, 1, 1 - t), (0, 1, t - 1), (1, 1 - t, 0), (1, t - 1, 0), (1, 0, -t), (1, 0, t)]
    return matrix(Fd.F, cols).transpose()


def in_U(t):
    G = t ** 4 - 4 * t ** 3 + 7 * t ** 2 - 4 * t + 1
    return t * (t - 1) * (t ** 2 - t + 1) * (t ** 2 - 3 * t + 1) * G != 0


# ---------------------------------------------------------------- driver
def code_cases():
    cases = []
    # F_4
    F4 = Field(2, 2)
    hx = hexacode(F4)
    cases += [(F4, "hexacode_4:C->C", hx, hx), (F4, "hexacode_4:C->Cperp", hx, dual(hx)),
              (F4, "hexacode_4:Cperp->C", dual(hx), hx)]
    E = random_mds(F4, 2, 4, 11)
    cases += [(F4, "rand[4,2]_4:C->C", E, E), (F4, "rand[4,2]_4:C->Cperp", E, dual(E))]
    E = random_mds(F4, 2, 5, 12)
    F_ = random_mds(F4, 2, 5, 13)
    cases += [(F4, "rand[5,2]_4:E->F", E, F_), (F4, "rand[5,2]_4:E->E", E, E)]
    E = random_mds(F4, 1, 4, 14)
    F_ = random_mds(F4, 1, 4, 15)
    cases += [(F4, "k=1 [4,1]_4:E->F", E, F_)]
    E = random_mds(F4, 3, 4, 16)
    cases += [(F4, "k=n-1 [4,3]_4:E->E", E, E)]
    # F_8
    F8 = Field(2, 3)
    E = random_mds(F8, 3, 6, 21)
    Fs = scale(frob_mat(F8, E, 1), rand_diag(F8, 6, 22))
    cases += [(F8, "rand[6,3]_8:C->C", E, E), (F8, "rand[6,3]_8:C->Cperp", E, dual(E)),
              (F8, "rand[6,3]_8:E->D*Frob(E)", E, Fs), (F8, "rand[6,3]_8:E->rand", E, random_mds(F8, 3, 6, 23))]
    E = random_mds(F8, 2, 5, 24)
    cases += [(F8, "rand[5,2]_8 k=2:C->C", E, E)]
    E = random_mds(F8, 3, 5, 25)
    cases += [(F8, "rand[5,3]_8 k=n-2:C->C", E, E)]
    # F_9
    F9 = Field(3, 2)
    tet = scale(lift(F9, [[1, 0, 1, 1], [0, 1, 1, 2]]), rand_diag(F9, 4, 31))
    cases += [(F9, "D*tetracode_3 in F_9:C->C", tet, tet), (F9, "D*tetracode_3 in F_9:C->Cperp", tet, dual(tet))]
    E = random_mds(F9, 3, 6, 32)
    cases += [(F9, "rand[6,3]_9:C->C", E, E), (F9, "rand[6,3]_9:C->Cperp", E, dual(E))]
    E = random_mds(F9, 2, 4, 33)
    cases += [(F9, "rand[4,2]_9:C->Frob(C)", E, frob_mat(F9, E, 1))]
    # F_16
    F16 = Field(2, 4)
    hx16 = scale(hexacode(F16), rand_diag(F16, 6, 41))
    R16 = random_mds(F16, 3, 6, 42)
    cases += [(F16, "D*hexacode in F_16:C->C", hx16, hx16), (F16, "D*hexacode in F_16:C->Cperp", hx16, dual(hx16)),
              (F16, "rand[6,3]_16:C->C", R16, R16), (F16, "K mismatch hexacode->rand[6,3]_16", hx16, R16)]
    # F_25
    F25 = Field(5, 2)
    pts = [F25.F(x) for x in range(5)]
    grs5 = matrix(F25.F, [[1] * 5 + [0], pts + [0], [x ** 2 for x in pts] + [1]])
    grs5 = scale(grs5, rand_diag(F25, 6, 51))
    R25 = random_mds(F25, 3, 6, 52)
    cases += [(F25, "D*GRS[6,3]_5 in F_25:C->C", grs5, grs5), (F25, "D*GRS[6,3]_5 in F_25:C->Cperp", grs5, dual(grs5)),
              (F25, "rand[6,3]_25:C->C", R25, R25), (F25, "rand[6,3]_25:C->Cperp", R25, dual(R25))]
    # F_27 (e = 3)
    F27 = Field(3, 3)
    tet27 = scale(lift(F27, [[1, 0, 1, 1], [0, 1, 1, 2]]), rand_diag(F27, 4, 61))
    R27 = random_mds(F27, 3, 6, 62)
    cases += [(F27, "D*tetracode_3 in F_27:C->C", tet27, tet27), (F27, "rand[6,3]_27:C->C", R27, R27),
              (F27, "rand[6,3]_27:C->Frob^2(C)", R27, scale(frob_mat(F27, R27, 2), rand_diag(F27, 6, 63)))]
    return cases


def pencil_sweep():
    out = []
    for p, e in ((3, 2), (5, 2), (3, 3), (7, 2)):
        Fd = Field(p, e)
        for t in sorted(Fd.F.list(), key=str):
            if not in_U(t):
                continue
            H = pencil_H(Fd, t)            # rows span C_t^perp
            Cp = H.echelon_form()
            C = dual(H)
            y = (t - 1) ** 2 / t
            dims = {
                "CC": len(additive_conductor(Fd, C, C)),
                "CpC": len(additive_conductor(Fd, Cp, C)),
                "CCp": len(additive_conductor(Fd, C, Cp)),
                "CpCp": len(additive_conductor(Fd, Cp, Cp)),
            }
            fK = cross_ratio_field_degree(Fd, C)
            sig = lambda x: Fd.frob(x, 1)
            Ds = ((1 - sig(t)) * (1 - t)) ** 2 + sig(t) * t
            Es = (sig(t) - t) * (1 - sig(t) * t)
            rec = {"q": Fd.q, "modulus": str(Fd.F.modulus()), "t": Fd.s(t), "f_t": Fd.subfield_degree([t]), "f_y": Fd.subfield_degree([y]),
                   "f_KC": fK, "block_dims": dims, "D_frob_zero": bool(Ds == 0), "E_frob_zero": bool(Es == 0)}
            # predicted: diagonal blocks e*[F_q:K]; K = F_p(y)
            assert fK == rec["f_y"], rec
            assert dims["CC"] == dims["CpCp"] == e * (e // fK), rec
            assert dims["CCp"] == dims["CpC"], rec
            out.append(rec)
    return out


def build():
    pairs = []
    seed = 1000
    for Fd, name, GE, GF_ in code_cases():
        rec, _ = analyse_pair(Fd, name, GE, GF_, seed)
        pairs.append(rec)
        seed += 1
    sym = []
    F4 = Field(2, 2)
    hx = hexacode(F4)
    sym.append(dict(name="hexacode_4", **label_algebra_symplectic(F4, hx)))
    F8 = Field(2, 3)
    E = random_mds(F8, 3, 6, 21)
    sym.append(dict(name="rand[6,3]_8", **label_algebra_symplectic(F8, E)))
    # Euclidean (sigma = id) off-diagonal sector with K_C = F_q: expect SL_2(q)
    a8 = F8.a
    pts8 = [F8.F(0), F8.F(1), a8, a8 ** 2, a8 ** 3]
    grs8 = matrix(F8.F, [[1] * 5 + [0], pts8 + [0], [x ** 2 for x in pts8] + [1]])
    grs8 = scale(grs8, rand_diag(F8, 6, 71))
    assert cross_ratio_field_degree(F8, grs8) == 3
    sym.append(dict(name="D*GRS[6,3]_8 (K=F_8)", **label_algebra_symplectic(F8, grs8)))
    F9 = Field(3, 2)
    a9 = F9.a
    grs9 = scale(matrix(F9.F, [[1, 1, 1, 0], [0, 1, a9, 1]]), rand_diag(F9, 4, 72))
    assert is_mds(grs9) and cross_ratio_field_degree(F9, grs9) == 2
    sym.append(dict(name="D*GRS[4,2]_9 (K=F_9)", **label_algebra_symplectic(F9, grs9)))
    sweep = pencil_sweep()
    # symplectic enumeration on pencil points with a twisted Gale sector (if any) and on a control
    seen = set()
    for rec in sweep:
        key = (rec["q"], rec["block_dims"]["CCp"] > 0, rec["f_KC"], rec["f_t"])
        if rec["q"] == 27 or key in seen:
            continue
        seen.add(key)
        p, e = {9: (3, 2), 25: (5, 2), 49: (7, 2)}[rec["q"]]
        Fd = Field(p, e)
        t = Fd.F(rec["t"])
        C = dual(pencil_H(Fd, t))
        sym.append(dict(name="pencil q=%d t=%s f_t=%d f_KC=%d" % (rec["q"], rec["t"], rec["f_t"], rec["f_KC"]),
                        **label_algebra_symplectic(Fd, C, limit=6 * 10 ** 6)))
    summary = {
        "pairs_checked": len(pairs),
        "pencil_points": len(sweep),
        "pencil_points_KC_proper": sum(1 for r in sweep if r["f_KC"] < EXP[r["q"]]),
        "pencil_points_Ft_full_but_KC_proper": sum(1 for r in sweep if r["f_t"] == EXP[r["q"]] and r["f_KC"] < r["f_t"]),
        "pencil_points_twisted_gale": sum(1 for r in sweep if r["block_dims"]["CCp"] > 0),
        "pencil_points_D_frob_zero": sum(1 for r in sweep if r["D_frob_zero"]),
    }
    return {"schema": SCHEMA, "sage_version": __import__("sage.version").version.version,
            "pairs": pairs, "label_algebras": sym, "pencil_sweep": sweep, "summary": summary,
            "pencil_symbolic": pencil_symbolic()}


def pencil_symbolic():
    """Normalized systematic matrix of C_t on {1,2,3} over Q(t), and the identity
    y = 2/N[2,2] - 1 with y = (t-1)^2/t, giving K_{C_t} = F_p(y(t))."""
    from sage.all import QQ, PolynomialRing, factor
    t = PolynomialRing(QQ, "t").fraction_field().gen()
    H = matrix(t.parent(), [(0, 1, 1 - t), (0, 1, t - 1), (1, 1 - t, 0), (1, t - 1, 0),
                            (1, 0, -t), (1, 0, t)]).transpose()
    N = normalized(dual(H))
    y = (t - 1) ** 2 / t
    assert y == 2 / N[2, 2] - 1
    assert all(N[i, j] == N[i, j].subs(t=1 / t) for i in range(3) for j in range(3))
    return {"N": [[str(factor(x)) for x in row] for row in N.rows()],
            "identity_y_eq_2_over_N22_minus_1": True, "N_invariant_under_t_to_1_over_t": True}


def dump(obj, path):
    with open(path, "w") as fh:
        json.dump(obj, fh, sort_keys=True, indent=1)
        fh.write("\n")


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--out")
    g.add_argument("--check")
    args = ap.parse_args()
    cert = build()
    if args.out:
        dump(cert, args.out)
        print("wrote", args.out, cert["summary"])
        return 0
    with tempfile.TemporaryDirectory() as d:
        tmp = os.path.join(d, "cert.json")
        dump(cert, tmp)
        same = open(tmp, "rb").read() == open(args.check, "rb").read()
    print("check", "OK" if same else "MISMATCH", cert["summary"])
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main())
