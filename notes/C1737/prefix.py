"""Exact interpolation bounds for the even lattice. See prefix.org."""
from math import isqrt, prod
from pathlib import Path
import json
import sys
from flint import acb, ctx, fmpz
from even import g, psi, divisor

B = 2**64
E = 2**16

def points():
    # Only proposals. The argument below certifies the roots separately.
    ctx.prec = 192
    r,a,b = [z for z,_ in g.complex_roots()]
    m = (a-b)/(r-b)
    w = 2*m.elliptic_k()/(r-b).sqrt()
    t = acb(0,1)*(1-m).elliptic_k()/m.elliptic_k()
    for j in range(15):
        for i in (range(1,15) if not j else range(29)):
            p = ((i+j*t)/29).elliptic_p(t)/w**2-acb(56)/3
            yield tuple(int((B*v).floor().unique_fmpz()) if abs(v)>1/B else 0
                        for v in (p.real,p.imag))

def certify(A):
    H = psi(29)
    assert len(A)==420 and H[420]==29
    for i,(x,y) in enumerate(A):
        ds = [isqrt((x-a)**2+(y-b)**2) for j,(a,b) in enumerate(A) if j!=i]
        assert min(ds)>2*E
        # B^420 H((x+iy)/B)
        u,v = fmpz(29),fmpz(0)
        for k in range(419,-1,-1):
            u,v = u*x-v*y+(H[k]<<(64*(420-k))),u*y+v*x
        assert 420*(abs(u)+abs(v)) < 29*E*prod(ds)
    assert all(y==0 and 20*(x+E)< -577*B for x,y in A[:14])
    assert all(abs(y)>E or 2*(x-E)> -57*B for x,y in A[14:])

def lower(A):
    # Return a conservative lower bound 2^k for ||Phi h||.
    weights = [1]*len(A)
    J = []
    for j in range(len(A)):
        k = max((k for k in range(len(A)) if k not in J),key=weights.__getitem__)
        x,y = A[k]
        J.append(k)
        for i,(a,b) in enumerate(A):
            if i!=k:
                weights[i] *= isqrt((x-a)**2+(y-b)**2)-2*E
        if j:
            s=420-j
            lead = 1 if 2*s+30*(10*s%28)>=840 else 29
            M = min(weights[i] for i in J) << 48
            U = sum(((M+weights[i]-1)//weights[i])**2 for i in J)
            v = (M*lead)**2
            d = (divisor(j)*B**j)**2*U
            k = (v.bit_length()-d.bit_length())//2
            yield k if (v << max(0,-2*k)) >= (d << max(0,2*k)) else k-1

def record():
    A = list(points())
    certify(A)
    line = [(x,y) for x,y in A if y==0 and 2*(x-E)>-57*B]
    assert len(line)==14
    real = list(lower(line))
    all_bounds = list(lower(A))
    return dict(real=real, bounds=all_bounds,
                centers=A)

if __name__=='__main__':
    out = json.dumps(record(),sort_keys=True)+'\n'
    if sys.argv[1:]==['--check']:
        assert Path(__file__).with_suffix('.json').read_text()==out
    else:
        print(out,end='')
