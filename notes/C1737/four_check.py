"""Separate verification of the controlled inputs in sharp.org."""
from itertools import product
from fractions import Fraction as Q
from math import prod
from collections import Counter
from pathlib import Path
import json
from hashlib import sha256

data=json.loads(Path("four.json").read_text())
r=[Q(i) for i in [2,3,5,7,11,13]]
last=1/prod(r)
common=last-1/last
for signs in product([1,-1],repeat=5):
    a=r[0]*prod(x**s for x,s in zip(r[1:],signs))
    v=last+1/last-a-1/a
    assert v!=-1
    if signs!=(1,)*5:
        assert v
        common*=v
    else:
        assert not v
assert sha256(str(common).encode()).hexdigest()==data["cycle"]

# Direct convolution without FLINT, Newton iteration or product interpolation.
def mul(x,y):
    return [sum(x[i]*y[k-i] for i in range(k+1))%29 for k in range(len(x))]
def direct(n,u):
    d=7-n%7
    size=n+8*d+1
    # Y = 1+t^n h. h²= a(1+t^n h), a=1+u*t^(2d).
    h=[1]
    for k in range(1,8*d+1):
        v=u if k==2*d else 0
        if k>=n:
            v+=h[k-n]
        if k>=n+2*d:
            v+=u*h[k-n-2*d]
        h.append(15*(v-sum(h[j]*h[k-j] for j in range(1,k)))%29)
    y=[1]+[0]*(n-1)+h
    z=[1]+[0]*(size-1)
    for i in range(7):
        z=mul(z,[c*pow(16,i*j,29)%29 for j,c in enumerate(y)])
    return z[n:]

degrees=Counter()
for n in range(1,86,2):
    if n%7==0:
        continue
    rows=[direct(n,i) for i in range(5)]
    col=list(next(x for x in zip(*rows) if any(x)))
    k=0
    while len(set(col))>1:
        col=[(b-a)%29 for a,b in zip(col,col[1:])]
        k+=1
    degrees[str(k)]+=1
assert degrees==data["degrees"]

hist=Counter()
h=sha256()
seen=set()
for a,b,c in product(range(29),repeat=3):
    coeff=[7*x.numerator*pow(x.denominator,-1,29)%29 for x in
           (Q(c,2)-Q(a*a,8),Q(-b,4),Q(3*a,16),Q(0),Q(-5,128))]
    h.update(bytes(coeff))
    seen.add(tuple(coeff))
    hist[str(sum(sum(x*u**i for i,x in enumerate(coeff))%29==0 for u in range(29)))]+=1
assert len(seen)==29**3 and hist==data["digits"] and h.hexdigest()==data["sha256"]
print("Verified cycle derivative, 37 depth probes and all 24389 quartics")
