#!/usr/bin/env python3
"""Construct principal lattice from the six-axis exotic graph and a 3-line."""
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form

K = 6*s.eye(5)-s.ones(5)
E = s.zeros(10)
E[:5,5:] = K
E[5:,:5] = -K
T = s.Matrix([[1,1,1,0],[0,0,1,1],[1,0,1,1],[1,1,0,0]])
# e_i - e_5, expressed in the quotient by the all-ones relation.
H = s.ones(5,4)
for i in range(4): H[i,i] += 1

def build(graph=T, three_line="a"):
    gs = [6*s.eye(10)[:,i] for i in range(10)]
    for i in range(4):
        v = s.zeros(10,1)
        v[:5,0] = 3*H[:,i]
        v[5:,0] = 3*H*graph[:,i]
        gs.append(v)
        v = s.zeros(10,1)
        if three_line == "a":
            v[:5,0] = 2*H[:,i]
        elif three_line == "b":
            v[5:,0] = 2*H[:,i]
        else:
            raise ValueError("three_line must be a or b")
        gs.append(v)
    B = hermite_normal_form(s.Matrix.hstack(*gs))/6
    assert abs(B.det()) == s.Rational(1,1296)
    F = B.T*E*B
    assert all(x.q == 1 for x in F) and F.det() == 1
    # Symplectic Gram-Schmidt. Basis columns stay integral and unimodular.
    basis = s.eye(10); pairs=[]
    while basis.cols:
        p = basis[:,0]
        C = basis[:,1:]
        for j in range(1,C.cols):
            a=(p.T*F*C[:,0])[0]; b=(p.T*F*C[:,j])[0]
            if b == 0: continue
            x,y,g=s.gcdex(a,b)
            c0=C[:,0]; cj=C[:,j]
            C[:,0]=x*c0+y*cj
            C[:,j]=(-b/g)*c0+(a/g)*cj
        d=(p.T*F*C[:,0])[0]
        assert abs(d)==1
        q=C[:,0]/d
        pairs.append((p,q))
        C=C[:,1:]
        for j in range(C.cols):
            v=C[:,j]
            C[:,j]=v+(q.T*F*v)[0]*p-(p.T*F*v)[0]*q
        basis=C
    S=s.Matrix.hstack(*(p for p,q in pairs),*(q for p,q in pairs))
    assert S.T*F*S == s.Matrix.vstack(s.Matrix.hstack(s.zeros(5),s.eye(5)),s.Matrix.hstack(-s.eye(5),s.zeros(5)))
    return B*S

if __name__ == '__main__':
    print(build())


def check_other_sheet():
    first = build(T)
    second = build((T*T).applyfunc(lambda x: x % 2))
    permutation = s.zeros(5)
    # Multiplication by 2 on P1(F5), with the last label omitted.
    mapping = [0, 1, 3, 0, 2]
    for i, j in enumerate(mapping):
        if i == 3:
            permutation[:, i] = -s.ones(5, 1)
        else:
            permutation[j, i] = 1
    lifted = s.diag(permutation, permutation)
    change = second.inv() * lifted * first
    assert abs(change.det()) == 1 and all(x.q == 1 for x in change)
    assert lifted.T * E * lifted == E
    return True
