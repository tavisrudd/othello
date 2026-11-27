#!/usr/bin/env sage -python
"""C1240: exact isomorphism type of fixed-coordinate additive label groups.

For a [2m,m,m+1]_q MDS code C (q = p^e) the fixed-coordinate additive label
group is the set of sitewise F_p-linear maps preserving L_C = C_X + C^perp_Z and
the trace-symplectic form at every site.  The C1224 bundle matched the
Hermitian-branch orders 18, 96, 2688 with |GU_2(sqrt q)| only.  This script
enumerates each group (projection to site 0 is injective), rebuilds it as a
matrix group over F_p, checks that the enumerated set is the generated group,
and asks GAP for an explicit isomorphism with the predicted classical group.

Predictions (notes/C1240/report.org, Theorem "additive label groups"):
  type Z  -> GL_d(K),  type E -> Sp_{2d}(K),  type H -> GU_{2d}(sqrt|K|).

The algebra basis is computed with the hash-pinned C1224 kernel
(notes/C1224/c1224_additive_conductor.py, sha256 in notes/C1224/SHA256SUMS).

Replay (repository root):
    nix shell nixpkgs#sage -c sage -python notes/C1240/gu2_isomorphism_check.py \
        --check notes/C1240/gu2-isomorphism-certificate.json
"""

import argparse
import hashlib
import importlib.util
import json
import os
import sys
import tempfile

import numpy as np
from sage.all import GF, GL, GU, SL, Sp, MatrixGroup, ZZ, libgap, matrix

HERE = os.path.dirname(os.path.abspath(__file__))
KERNEL = os.path.join(HERE, "..", "C1224", "c1224_additive_conductor.py")
KERNEL_SHA = "68d249cbf3696795c2a6f8f55d795000d19174506a91758919242700abb7ee68"
SCHEMA = "c1240-label-group-isomorphism/1"


def load_kernel():
    sha = hashlib.sha256(open(KERNEL, "rb").read()).hexdigest()
    assert sha == KERNEL_SHA, ("kernel hash drift", sha)
    spec = importlib.util.spec_from_file_location("c1224kernel", KERNEL)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


K = load_kernel()


def symplectic_elements(Fd, G, chunk=20000):
    """All trace-symplectic elements of the additive label algebra, as site-0
    2e x 2e matrices over F_p (rows/cols: x-coords then z-coords)."""
    Gd = K.dual(G)
    blocks = [(K.additive_conductor(Fd, G, G), (0, 0)),     # alpha: C -> C
              (K.additive_conductor(Fd, Gd, G), (0, 1)),    # beta: C^perp -> C
              (K.additive_conductor(Fd, G, Gd), (1, 0)),    # gamma: C -> C^perp
              (K.additive_conductor(Fd, Gd, Gd), (1, 1))]   # delta
    dims = [len(b) for b, _ in blocks]
    p, e, n = Fd.p, Fd.e, G.ncols()
    bt = []
    for basis, (r0, c0) in blocks:
        for b in basis:
            arr = np.zeros((n, 2 * e, 2 * e), dtype=np.int64)
            for i in range(n):
                arr[i, r0 * e:(r0 + 1) * e, c0 * e:(c0 + 1) * e] = np.array(b[i].change_ring(ZZ), dtype=np.int64)
            bt.append(arr)
    bt = np.array(bt)
    D = len(bt)
    T = np.array(Fd.T.change_ring(ZZ), dtype=np.int64)
    Om = np.zeros((2 * e, 2 * e), dtype=np.int64)
    Om[:e, e:] = T
    Om[e:, :e] = (-T) % p
    total = p ** D
    powers = p ** np.arange(D, dtype=np.int64)
    out = []
    for start in range(0, total, chunk):
        idx = np.arange(start, min(total, start + chunk), dtype=np.int64)
        coeffs = (idx[:, None] // powers[None, :]) % p
        g = np.einsum("cd,dnij->cnij", coeffs, bt) % p
        lhs = np.einsum("cnki,kl,cnlj->cnij", g, Om, g) % p
        ok = np.all(lhs == Om[None, None], axis=(1, 2, 3))
        for gi in g[ok]:
            out.append(gi[0].copy())
    return dims, out


def classical(kind, deg, size):
    if kind == "GU":
        return GU(deg, ZZ(size).isqrt())
    if kind == "Sp":
        return Sp(deg, size)
    if kind == "SL":
        return SL(deg, size)
    return GL(deg, size)


def analyse(name, Fd, G, kind, deg, size):
    dims, els = symplectic_elements(Fd, G)
    Fp = Fd.Fp
    mats = [matrix(Fp, m.tolist()) for m in els]
    for m in mats:
        m.set_immutable()
    elset = set(mats)
    assert len(elset) == len(mats), "projection to site 0 not injective"
    # greedy generating set drawn from the enumerated set
    gens = []
    order = 1
    for m in mats:
        if order == len(mats):
            break
        if m.is_one():
            continue
        cand = MatrixGroup(gens + [m]) if gens else MatrixGroup([m])
        o = cand.order()
        if o > order:
            gens.append(m)
            order = o
    H = MatrixGroup(gens) if gens else MatrixGroup([matrix.identity(Fp, 2 * Fd.e)])
    assert H.order() == len(mats), (name, H.order(), len(mats))
    gH = libgap(H)
    assert all(libgap(m) in gH for m in mats), "enumerated set is not the generated group"
    target = classical(kind, deg, size)
    iso = libgap.IsomorphismGroups(gH, libgap(target))
    found = iso != libgap.eval("fail")
    assert found, (name, "not isomorphic to", kind, deg, size)
    return {"name": name, "q": int(Fd.q), "block_dims_Fp": dims, "order": len(mats),
            "generators_used": len(gens),
            "predicted": "%s_%d(%d)" % (kind, deg, ZZ(size).isqrt() if kind == "GU" else size),
            "predicted_order": int(target.order()), "gap_isomorphism_found": bool(found)}


def build():
    rows = []
    F4 = K.Field(2, 2)
    rows.append(analyse("hexacode [6,3,4]_4 (type H, K=F_4)", F4, K.hexacode(F4), "GU", 2, 4))
    F9 = K.Field(3, 2)
    for t in sorted(F9.F.list(), key=str):
        if not K.in_U(t):
            continue
        C = K.dual(K.pencil_H(F9, t))
        Cp = K.pencil_H(F9, t).echelon_form()
        if len(K.additive_conductor(F9, C, Cp)) == 0:
            continue
        rows.append(analyse("pencil q=9 t=%s (type H)" % t, F9, C, "GU", 2, 9))
    F49 = K.Field(7, 2)
    a = F49.a
    t = 2 * a
    C = K.dual(K.pencil_H(F49, t))
    rows.append(analyse("pencil q=49 t=%s (type H)" % t, F49, C, "GU", 2, 49))
    # controls on the other two branches
    a9 = F9.a
    grs9 = K.scale(matrix(F9.F, [[1, 1, 1, 0], [0, 1, a9, 1]]), K.rand_diag(F9, 4, 72))
    rows.append(analyse("D*GRS[4,2]_9 (type E, K=F_9)", F9, grs9, "Sp", 2, 9))
    F25 = K.Field(5, 2)
    rows.append(analyse("pencil q=25 t=2a (type Z, K=F_25)", F25, K.dual(K.pencil_H(F25, 2 * F25.a)), "GL", 1, 25))
    rows.append(analyse("pencil q=49 t=2 (type Z, K=F_7, d=2)", F49, K.dual(K.pencil_H(F49, F49.F(2))), "GL", 2, 7))
    return {"schema": SCHEMA, "sage_version": __import__("sage.version").version.version,
            "gap_version": str(libgap.eval("GAPInfo.Version")), "kernel_sha256": KERNEL_SHA, "groups": rows}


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
        print("wrote", args.out, [(r["name"], r["order"], r["predicted"]) for r in cert["groups"]])
        return 0
    with tempfile.TemporaryDirectory() as d:
        tmp = os.path.join(d, "cert.json")
        dump(cert, tmp)
        same = open(tmp, "rb").read() == open(args.check, "rb").read()
    print("check", "OK" if same else "MISMATCH")
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main())
