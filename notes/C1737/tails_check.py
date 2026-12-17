"""Separate sparse replay from integer basis numerators and product trees."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import isqrt
import json
from pathlib import Path
from flint import acb_poly, acb, ctx, arb
from even import psi, basis

ctx.prec=320
data=json.loads(Path("prefix.json").read_text())
A=data['centers']
pool=list(range(420))
order=[]
scores=[1]*420
for _ in range(278):
    i=max(pool,key=scores.__getitem__)
    pool.remove(i)
    order.append(i)
    x,y=A[i]
    for j in pool:
        a,b=A[j]
        scores[j]*=isqrt((x-a)**2+(y-b)**2)-2**17
# Decode each numerator in the monic quotient basis by triangular division.
H=psi(29)
monic=[int(H[420-j])//29 for j in range(420)]
assert all(29*c==H[420-i] for i,c in enumerate(monic))
rows={}
lead={}
for a,d in basis():
    m=a.degree()
    if m<170:
        continue
    lead[m]=arb(a[m])/d
    terms=[]
    for j in range(m,169,-1):
        c=int(a[j])-sum(v*monic[l-j] for l,v in terms)
        if c:
            terms.append((j,c))
    rows[m]=(terms,d)
r=arb(0,2**-48)
P=[acb(x,y)/2**64+acb(r,r) for x,y in A]
tests=[]
for k in range(277,169,-1):
    f=acb_poly.from_roots([P[i] for i in pool])
    assert f.degree()==419-k
    linear={}
    for m in range(k+1,420):
        terms,d=rows[m]
        linear[m]=sum(f[419-j]*v for j,v in terms if j>=k)/d/lead[k]
    tests.append((k,linear,arb(2047)/2**data['bounds'][k-1]))
    pool.append(order.pop())

def replay(v):
    for k,row,b in tests:
        z=sum(row[j]*c for j,c in v)
        if abs(z.imag)>b:
            return
        lo=(-z.real-b).lower().ceil()
        hi=(-z.real+b).upper().floor()
        if lo>hi:
            return
        assert lo==hi
        if lo!=0:
            v.append((k,int(lo.unique_fmpz())))
    raise ValueError(v)

count=0
for mass in (1,2,3):
    for multi in combinations_with_replacement(range(278,420),mass):
        terms=list(Counter(multi).items())
        for signs in product([-1,1],repeat=len(terms)-1):
            replay([terms[0]]+[(j,c*s) for (j,c),s in zip(terms[1:],signs)])
            count+=1
assert count==1929212==sum(sum(d.values()) for d in json.loads(Path('tails.json').read_text()).values())
print(count,'nonzero tails excluded up to sign')
