#!/usr/bin/env python3
"""Non-CM check for the fibres E_u used in the Griffiths corollary.

Exact rational arithmetic only (stdlib fractions); no Sage/Ergodis needed.
Checks:
 1. j computed from the Weierstrass model of E_u equals the closed form
    (z+27)(z+243)^3/z^3 at sample parameters (consistency with the family paper).
 2. For p in {5,23,97}, every u in U(Q) with u = 7 mod p has j(u) = j(7) mod p;
    j(7) mod p differs from each of the 13 rational CM j-invariants mod p for
    some p in that set, so no fibre of the progression 7+11155Z has CM.
 3. j(3/2) is not a CM j-invariant.
 4. j(u) is a nonconstant rational function of u (finitely many CM fibres).
Replay (paper root): python3 -I verification/cm-exclusion.py | cmp - verification/cm-exclusion.txt
"""
from fractions import Fraction as Fr

CM_J = [0, 1728, -3375, 8000, -32768, 54000, 287496, -884736, -12288000,
        16581375, -884736000, -147197952000, -262537412640768000]

def z_of(u): return (5*u*u - 729) / (u*u - 5)

def j_model(u):
    z = z_of(u); d = z - 5
    A = -27*d**2*(z+27)*(z+243)
    B = 54*d**3*(z+27)*(z*z - 486*z - 19683)
    disc = 4*A**3 + 27*B**2
    assert disc != 0
    return 1728*4*A**3/disc

def j_closed(u):
    z = z_of(u)
    return (z+27)*(z+243)**3/z**3

def modp(q, p):
    q = Fr(q)
    assert q.denominator % p != 0
    return q.numerator * pow(q.denominator, -1, p) % p

out = []
for u in [Fr(7), Fr(3, 2), Fr(11162), Fr(-11148), Fr(2, 9)]:
    assert j_model(u) == j_closed(u), u
out.append("check1 model-j == closed-form j at 5 samples: ok")
j7 = j_closed(Fr(7))
out.append(f"j(7) = {j7}")
# j(u) mod p depends only on u mod p when the closed form's denominators are units:
# z(7) = -11, u^2-5 at u=7 is 44; both units at 5,23,97.
for p in (5, 23, 97):
    assert (49 - 5) % p and (-11) % p
sep = {}
for jc in CM_J:
    ps = [p for p in (5, 23, 97) if modp(j7, p) != jc % p]
    assert ps, jc
    sep[jc] = ps
    out.append(f"CM j={jc}: j(7) differs mod {ps}")
# explicit check that j(u) mod p equals j(7) mod p on a sample of the disks
for p in (5, 23, 97):
    for k in range(1, 40):
        u = Fr(7 + p*k, 1 + p*(k % 3))  # u = 7 mod p (denominator unit at p)
        if (u*u - 5) == 0 or z_of(u) == 0: continue
        assert modp(j_closed(u), p) == modp(j7, p)
out.append("check2 progression fibres are non-CM: ok")
j32 = j_closed(Fr(3, 2))
assert j32 not in CM_J
out.append(f"check3 j(3/2) = {j32} not CM: ok")
assert j_closed(Fr(7)) != j_closed(Fr(3, 2))
out.append("check4 j nonconstant: ok")
print("\n".join(out))
