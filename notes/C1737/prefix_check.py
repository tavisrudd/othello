"""Replay prefix bounds with ball arithmetic and leading coefficients from even.basis."""
from flint import acb, arb, acb_poly, ctx
from pathlib import Path
from math import prod, isqrt
import json
from even import basis, psi, g

data = json.loads(Path(__file__).with_name('prefix.json').read_text())
ctx.prec = 2304
A = data['centers']
assert len(A)==420 and all(len(pair)==2 for pair in A)
R = arb(2)**-48
P = [acb(x,y)/2**64 for x,y in A]
H = acb_poly(psi(29))
for i,x in enumerate(P):
    ds = [abs(x-y) for j,y in enumerate(P) if j!=i]
    assert min(ds)>2*R
    assert abs(H(x))*420 < 29*R*prod(ds)
    if i<14:
        assert x.imag==0 and x.real+R < arb(-577)/20
assert g(-57/arb(2)) > 0 and g.discriminant()<0
ctx.prec = 192
leads = {a.degree():arb(a[a.degree()])/d for a,d in basis()}
assert len(leads)==420

def verify(bounds,A,P):
    n = len(bounds)+1
    scores = [1]*n
    partial = [arb(1) for _ in range(n)]
    pool = list(range(n))
    taken = []
    for j in range(n):
        i = max(pool,key=scores.__getitem__)
        pool.remove(i)
        taken.append(i)
        a,b = A[i]
        for l,(x,y) in enumerate(A[:n]):
            if l==i:
                continue
            if l in pool:
                scores[l] *= isqrt((x-a)**2+(y-b)**2)-2**17
            partial[l] *= abs(P[i]-P[l])-2*R
        if j:
            norm = sum(1/partial[l]**2 for l in taken).sqrt()
            assert leads[j]>norm*arb(2)**bounds[j-1]

assert len(data['real'])==13 and len(data['bounds'])==419
line = [i for i,x in enumerate(P) if x.imag==0 and x.real-R > -arb(57)/2]
assert len(line)==14
verify(data["real"],[A[i] for i in line],[P[i] for i in line])
verify(data["bounds"],A,P)
assert min(data['real'])>=4 and min(data['bounds'][13:277])>=12
print('420 disks, 13 inert-line bounds and 419 full bounds certified')
