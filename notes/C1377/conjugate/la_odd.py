"""Linear algebra over F_7 for the odd coset of A_5 in PGL_2(F_5) (C1377, conjugate markings).

m_{g,i}(l) = sum_{al,be} (I_0^{-1})_{al,be} l(x_i ^ xi_al ^ tau_g(c xi_be)),
tau_g = wedge^2(g^{-1}|W_x + p g^{-1}|W_y), exactly as in the appendix "The certificate at 23"
of papers/sym5-griffiths-density (module detector_la.py, imported unmodified), but with g
running over the 60 coordinate permutations of PGL_2(F_5) outside PSL_2(F_5).
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
DET = ROOT / "papers" / "sym5-griffiths-density" / "verification" / "detector-23"
sys.path.insert(0, str(DET))

import detector_la as la  # noqa: E402
from a5 import A5, LABEL_POINTS, POINT_LABEL, _mobius, compose  # noqa: E402

ELL = la.ELL


def _pgl2():
    perms = set()
    for a in range(5):
        for b in range(5):
            for c in range(5):
                for d in range(5):
                    if (a * d - b * c) % 5:
                        perms.add(tuple(POINT_LABEL[_mobius(a, b, c, d, LABEL_POINTS[i])] for i in range(6)))
    return tuple(sorted(perms))


PGL2 = _pgl2()
ODD = tuple(g for g in PGL2 if g not in set(A5))
assert len(PGL2) == 120 and len(ODD) == 60


def sign6(g):
    s, seen = 1, set()
    for i in range(6):
        if i in seen:
            continue
        n, j = 0, i
        while j not in seen:
            seen.add(j)
            j = g[j]
            n += 1
        s *= (-1) ** (n - 1)
    return s


assert all(sign6(g) == -1 for g in ODD) and all(sign6(g) == 1 for g in A5)


class System:
    """Forms m_{g,i} on L for g in a list of permutations, with multiplier pm on W_y."""

    def __init__(self, p, group):
        self.ds = la.DetectorSystem(p)
        self.group = tuple(group)
        self.dimL = self.ds.dimL
        self.Dvec = [int(v) for v in self.ds.Dvec]
        self.c = self.ds.c
        pm = p % ELL
        Z = np.zeros((5, 5), dtype=np.int64)
        self.m = {}
        for g in self.group:
            M = la.W_matrix(g)
            tau = la.wedge2(np.block([[M, Z], [Z, (pm * M) % ELL]]))
            N = (tau @ self.ds.Cmat) % ELL
            for i in range(5):
                PN = np.einsum("kag,gb->kab", self.ds.Phi[:, i], N) % ELL
                self.m[(g, i)] = [int(v) for v in np.einsum("kab,ab->k", PN, self.ds.I0inv) % ELL]
        self.keys = sorted(self.m)

    def rank(self):
        A = [self.m[k] for k in self.keys]
        return self.dimL - len(la.nullspace_mod(A, self.dimL))

    def v_for_D(self):
        """v with sum v_{g,i} m_{g,i} = D on L, or None."""
        A = [[self.m[k][r] for k in self.keys] for r in range(self.dimL)]
        return la.solve_mod(A, self.Dvec)[0]

    def b_vector(self, logsig):
        """b_{g,i} = sum_{h in A5} c_h logsig[h o g][i]."""
        return {(g, i): sum(self.c[h] * logsig[compose(h, g)][i] for h in A5) % ELL
                for g in self.group for i in range(5)}

    def solve(self, b):
        """(l, N): l in L with m_{g,i}(l) = b_{g,i} for all keys (None if inconsistent), and
        N = sum v b for the fixed v of v_for_D (None if D is not in the span)."""
        lS, _ = la.solve_mod([self.m[k] for k in self.keys], [b[k] for k in self.keys])
        v = self.v_for_D()
        N = None if v is None else sum(vv * b[k] for vv, k in zip(v, self.keys)) % ELL
        return lS, N


if __name__ == "__main__":
    import json
    out = {}
    for pm in range(2, 6):
        row = {}
        for name, grp in (("A5", A5), ("odd", ODD), ("PGL2", PGL2)):
            S = System(pm, grp)
            row[name] = {"rank_m": S.rank(), "D_in_span": S.v_for_D() is not None}
        row["dim_L"] = S.dimL
        out["p mod 7 = %d" % pm] = row
    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")
