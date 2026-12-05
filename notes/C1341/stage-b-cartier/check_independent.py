"""Verify the lattice index and test the candidate directly on the z-model."""
from fractions import Fraction
from math import comb, gcd, isqrt, prod
from pathlib import Path
import json


def det(matrix):
    rows = [list(map(Fraction,r)) for r in matrix]
    acc = Fraction(1)
    for i in range(len(rows)):
        j = next(j for j in range(i,len(rows)) if rows[j][i])
        if j != i:
            rows[i],rows[j] = rows[j],rows[i]
            acc = -acc
        pivot=rows[i][i]
        acc *= pivot
        for r in range(i+1,len(rows)):
            f=rows[r][i]/pivot
            rows[r]=[a-f*b for a,b in zip(rows[r],rows[i])]
    return acc


def polynomial_from_residues(values,p):
    # Lagrange interpolation on ALL residues: 1-(z-i)^(p-1) is the point indicator.
    coeff=[0]*p
    for i,y in enumerate(values):
        coeff[0]+=y
        for j in range(p):
            coeff[j]-=y*comb(p-1,j)*pow(-i,p-1-j,p)
    return [x % p for x in coeff]


def divide_linear(coeff,root,p):
    quotient=[0]*(len(coeff)-1)
    carry=0
    for j in range(len(coeff)-1,0,-1):
        carry=(coeff[j]+root*carry) % p
        quotient[j-1]=carry
    assert (coeff[0]+root*carry) % p == 0
    return quotient


def mul(a,b,p):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return [x % p for x in out]


def constraints(p):
    # Sum the affine quadratic characters. This also works at singular parameter values.
    squares={i*i % p for i in range(1,p)}
    signs=[0]+[1 if i in squares else -1 for i in range(1,p)]
    values=[]
    for z in range(p):
        a=-27*(z-5)**2*(z+27)*(z+243)
        b=54*(z-5)**3*(z+27)*(z*z-486*z-19683)
        values.append(-sum(signs[(x*x*x+a*x+b) % p] for x in range(p)) % p)
    h=polynomial_from_residues(values,p)
    square=mul(h,h,p)
    hh=mul(mul(square,square,p),h,p)
    q=divide_linear(divide_linear(hh,5,p),-27,p)
    return [[q[i-j] if 0 <= i-j < len(q) else 0 for j in range(6)]
            for i in range(p-1,len(q)+5,p)]


def annihilates(row,v,p):
    return sum(x*y for x,y in zip(row,v)) % p == 0


d=json.loads(Path(__file__).with_name("certificate.json").read_text())
basis=d["basis"]
assert gcd(*basis[0]) == 1
assert abs(det(basis)) == prod(p**r for p,r in zip(d["primes"],d["ranks"]))
pows = [p for p in range(7,318) if p != 11 and all(p%i for i in range(2,isqrt(p)+1))]
for p in pows:
    rows=constraints(p)
    assert all(annihilates(row,basis[0],p) for row in rows)
    assert any(v for row in rows for v in row)
    if p in d['primes']:
        assert all(annihilates(row,b,p) for b in basis for row in rows)
print("Independent z-model point counts and Cartier test: primes =", len(pows),
      "training =", len(d['primes']), "held out =", len(pows)-len(d['primes']))
print("Determinant of CRT basis equals product of the local indices.")
