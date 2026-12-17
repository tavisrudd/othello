"""Sparse tail exhaustion by descending divided differences. Run in notes/C1737."""
from itertools import combinations, product
from math import isqrt
from pathlib import Path
import json
import sys
from flint import acb, arb, ctx
from even import divisor, correction

B, E = 2**64, 2**16
def selected(A,n):
    W=[1]*420
    J=[]
    for k in range(n):
        i=max((i for i in range(420) if i not in J), key=W.__getitem__)
        J.append(i)
        x,y=A[i]
        for j,(a,b) in enumerate(A):
            if j!=i:
                W[j]*=isqrt((x-a)**2+(y-b)**2)-2*E
    return J
ctx.prec=256
data=json.loads(Path("prefix.json").read_text())
A=data["centers"]
J=selected(A,278)
I=[i for i in range(420) if i not in J]
H=[acb(1)]
def extend(i):
    p=acb(*A[i])/B+acb(arb(0,2**-48),arb(0,2**-48))
    H.append(acb(0))
    for l in range(len(H)-1,0,-1):
        H[l]-=p*H[l-1]
for i in I: extend(i)
piv={420-i:[(420-l,c) for l,c in enumerate(r,1) if c] for i,r in zip(*correction())}
def lead(m):
    return arb(1 if m in piv else 29)/divisor(m)
def forms(k):
    F=[H[m-k]*lead(m)/lead(k) for m in range(k,420)]
    return [sum(F[l-k]*c*(1 if l in piv else arb(1)/29)
                for l,c in piv[m] if l>=k) if m in piv else F[m-k] for m in range(k+1,420)]
def test(k,v,row,rad):
    val=sum(row[j-k-1]*c for j,c in v)
    if abs(val.imag)>rad: return 'imag'
    target=-val.real+arb(0,rad)
    if target.lower().ceil()>target.upper().floor(): return 'gap'
    q=target.unique_fmpz()
    if q is None: return 'uncertain'
    if q: v.append((k,int(q)))
    return 'pass'

def tails():
    for i in range(278,420):
        for c in (1,2,3):
            yield [(i,c)]
    for i,j in combinations(range(278,420),2):
        for a,b in ((1,1),(1,2),(2,1)):
            for t in (1,-1):
                yield [(i,a),(j,t*b)]
    for i,j,k in combinations(range(278,420),3):
        for b,c in product((1,-1),repeat=2):
            yield [(i,1),(j,b),(k,c)]

def search():
    # Exhaust each tail before moving on to the next.
    tests=[]
    for k in range(277,159,-1):
        tests.append((k,forms(k),arb(2047)*arb(2)**-data['bounds'][k-1]))
        extend(J.pop())
    counts={}
    for v in tails():
        for k,row,rad in tests:
            tag=test(k,v,row,rad)
            if tag=='pass':
                continue
            assert tag in ('gap','imag')
            counts.setdefault(k,dict(gap=0,imag=0))[tag]+=1
            break
        else:
            raise ArithmeticError(v)
    return counts

if __name__=='__main__':
    out=json.dumps(search(),sort_keys=True)+'\n'
    if sys.argv[1:]==['--check']:
        assert Path('tails.json').read_text()==out
    else:
        print(out,end='')
