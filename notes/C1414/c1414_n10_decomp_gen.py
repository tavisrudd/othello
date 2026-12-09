#!/usr/bin/env python3
"""C1414: write a Singular program that decomposes the order-10 reciprocal variety.

Independent computational replay of the set-theoretic claim "X_E (n = 10) is the
union of the 15 binary pencils" (packet note 05 Sec. 3; C1404 Prop. 6.1), which
c1414_reciprocal.py only checks in the easy direction.

Basis of E: the six signed binary points x_1..x_6 satisfy x_1 + ... + x_6 = 0 and
x_1..x_5 is a basis (c1414_reciprocal.py).  With z = sum c_i x_i, w = sum d_i x_i
(i = 1..5), X_E x (inversion) is the affine variety z_k w_k = 1 (k = 1..10) in the
variables c, d; scaling (c, d) -> (t c, d / t) is the projective C^*.  Expected:
15 minimal primes, each of affine dimension 2, one per pair {i, j} of the six
binary points (z in span(x_i, x_j)).

Usage (working directory notes/C1414/):
  <python> -I c1414_n10_decomp_gen.py > c1414_n10_decomp.sing
  nix shell nixpkgs#singular --command Singular -q c1414_n10_decomp.sing > c1414_n10_decomp.out
<python> as for c1414_reciprocal.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np  # noqa: E402

from c1414_paley_base import binary_census, paley_square  # noqa: E402

C, _, _ = paley_square(3)
X = binary_census(C, 3)
G = X @ X.T
signs = np.r_[1, -G[0, 1:] // 2]
Xs = signs[:, None] * X
assert not np.any(Xs.sum(axis=0))
basis = Xs[:5]
lines = ['LIB "primdec.lib";', "ring R = 0,(c(1..5),d(1..5)),dp;", "ideal I ="]
eqs = []
for k in range(10):
    z = "+".join(f"({int(basis[i, k])})*c({i + 1})" for i in range(5))
    w = "+".join(f"({int(basis[i, k])})*d({i + 1})" for i in range(5))
    eqs.append(f"  ({z})*({w})-1")
lines.append(",\n".join(eqs) + ";")
lines += [
    "ideal J = std(I);",
    'print("dim " + string(dim(J)));',
    "list L = minAssGTZ(I);",
    'print("minimal_primes " + string(size(L)));',
    "intvec dims; int i;",
    "for (i = 1; i <= size(L); i++) { dims[i] = dim(std(L[i])); }",
    'print("prime_dims " + string(dims));',
    "// each prime contains z in a 2-dim span: rank of the c-part is checked by the generator's partner;",
    "// print the linear parts so the pair {i,j} can be read off",
    "for (i = 1; i <= size(L); i++) { ideal P = std(L[i]); ideal Lin; int t;"
    " for (t = 1; t <= size(P); t++) { if (deg(P[t]) == 1) { Lin = Lin + P[t]; } }"
    ' print("prime " + string(i) + " linear_gens " + string(size(Lin)) + " degree " + string(mult(P))); kill P; kill Lin; kill t; }',
    "quit;",
]
print("\n".join(lines))
