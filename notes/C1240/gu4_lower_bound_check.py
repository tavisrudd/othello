#!/usr/bin/env sage -python
"""C1240 ej: Hermitian type with d = [F_q:K] = 2 on the pencil over F_81.

At the Hermitian points of U(F_81) the cross-ratio field is K = F_9, so the
theorem predicts G^add = GU_4(3), of order 52,254,720 -- far too large to
enumerate (the label algebra has 3^32 elements).  This script gives a
lower-bound confirmation: it computes the site-0 label algebra, its
omega-adjoint, and the skew elements x (x* = -x); Cayley transforms
g = (1-x)(1+x)^{-1} are unitary for odd p.  Each g is re-expanded in the
algebra basis and checked trace-symplectic at all six sites.  GAP then
computes the order of the generated group, its centre, and its derived
subgroup, and compares them with GU_4(3).

Replay (repository root):
    nix shell nixpkgs#sage -c sage -python notes/C1240/gu4_lower_bound_check.py \
        --check notes/C1240/gu4-lower-bound-certificate.json
"""

import argparse
import json
import os
import sys
import tempfile

from sage.all import GU, MatrixGroup, ZZ, block_matrix, identity_matrix, libgap, matrix, set_random_seed, vector, zero_matrix

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gu2_isomorphism_check import K, KERNEL_SHA  # hash-pinned C1224 kernel loader

SCHEMA = "c1240-gu4-lower-bound/1"


def site_matrix(Fd, blocks, coeffs, i):
    e = Fd.e
    M = zero_matrix(Fd.Fp, 2 * e, 2 * e)
    k = 0
    for basis, (r0, c0) in blocks:
        for b in basis:
            if coeffs[k]:
                M[r0 * e:(r0 + 1) * e, c0 * e:(c0 + 1) * e] += coeffs[k] * b[i]
            k += 1
    return M


def build():
    Fd = K.Field(3, 4)
    e = Fd.e
    point = None
    for t in sorted(Fd.F.list(), key=str):
        if not K.in_U(t):
            continue
        H = K.pencil_H(Fd, t)
        C, Cp = K.dual(H), H.echelon_form()
        if len(K.additive_conductor(Fd, C, Cp)) > 0:
            point = (t, C, Cp)
            break
    t, C, Cp = point
    fK = K.cross_ratio_field_degree(Fd, C)
    blocks = [(K.additive_conductor(Fd, C, C), (0, 0)), (K.additive_conductor(Fd, Cp, C), (0, 1)),
              (K.additive_conductor(Fd, C, Cp), (1, 0)), (K.additive_conductor(Fd, Cp, Cp), (1, 1))]
    dims = [len(b) for b, _ in blocks]
    D = sum(dims)
    n = C.ncols()
    B0 = [site_matrix(Fd, blocks, [1 if j == k else 0 for j in range(D)], 0) for k in range(D)]
    flat = matrix(Fd.Fp, [b.list() for b in B0])
    assert flat.rank() == D, "projection to site 0 not injective"
    T = Fd.T
    Om = block_matrix([[zero_matrix(Fd.Fp, e), T], [-T, zero_matrix(Fd.Fp, e)]])
    Omi = Om.inverse()
    star = lambda x: Omi * x.transpose() * Om
    # skew elements: sum c_k (B_k + B_k^*) = 0
    S = matrix(Fd.Fp, [(b + star(b)).list() for b in B0])
    skew = S.left_kernel().basis()
    one = identity_matrix(Fd.Fp, 2 * e)
    set_random_seed(20261126)
    gens = []
    G = None
    target = GU(4, 3)
    tries = 0
    while tries < 200 and (G is None or G.order() < target.order()):
        tries += 1
        c = sum(Fd.Fp.random_element() * v for v in skew)
        x = sum(ci * b for ci, b in zip(c, B0))
        if (one + x).det() == 0:
            continue
        g = (one - x) * (one + x).inverse()
        coeffs = flat.solve_left(vector(Fd.Fp, g.list()))
        for i in range(n):
            gi = site_matrix(Fd, blocks, list(coeffs), i)
            assert gi.transpose() * Om * gi == Om, "not trace-symplectic at site %d" % i
        g.set_immutable()
        gens.append(g)
        G = MatrixGroup(gens)
    gG = libgap(G)
    order = int(gG.Size())
    centre = int(libgap.Size(libgap.Centre(gG)))
    derived = libgap.DerivedSubgroup(gG)
    gT = libgap(target)
    rec = {"q": 81, "t": str(t), "cross_ratio_degree": int(fK), "block_dims_Fp": dims,
           "skew_dim": len(skew), "generators": len(gens), "generated_order": order,
           "GU4_3_order": int(target.order()), "centre_order": centre,
           "GU4_3_centre_order": int(libgap.Size(libgap.Centre(gT))),
           "derived_order": int(libgap.Size(derived)),
           "SU4_3_order": int(libgap.Size(libgap.DerivedSubgroup(gT))),
           "derived_is_perfect": bool(libgap.IsPerfectGroup(derived))}
    assert fK == 2 and order == rec["GU4_3_order"] and centre == rec["GU4_3_centre_order"]
    assert rec["derived_order"] == rec["SU4_3_order"] and rec["derived_is_perfect"]
    return {"schema": SCHEMA, "sage_version": __import__("sage.version").version.version,
            "gap_version": str(libgap.eval("GAPInfo.Version")), "kernel_sha256": KERNEL_SHA,
            "hermitian_d2": rec}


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
        print("wrote", args.out, cert["hermitian_d2"])
        return 0
    with tempfile.TemporaryDirectory() as d:
        tmp = os.path.join(d, "cert.json")
        dump(cert, tmp)
        same = open(tmp, "rb").read() == open(args.check, "rb").read()
    print("check", "OK" if same else "MISMATCH")
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main())
