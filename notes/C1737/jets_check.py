"""Direct dyadic Fourier evaluation in five residue fields, parameter s=X/2."""
from even import basis, P, Mat
from pathlib import Path
from functools import cache
import json

X=P([0,1],2)
one=X**0
zero=P([],2)
@cache
def ward(n):
    # Reduced smooth model y^2+y=x^3+1. psi_2 = 1.
    if n in (1,2,4):
        return one
    if n==3:
        return X**4+X
    m=n//2
    if n%2:
        return ward(m+2)*ward(m)**3+ward(m-1)*ward(m+1)**3
    return ward(m)*(ward(m+2)*ward(m-1)**2+ward(m-2)*ward(m+1)**2)
H=ward(29)
F=P([int(H[3*i]) for i in range(141)],2)
assert F(X**3)==H
factors=sorted([f for f,n in F.factor()[1]],key=str)
assert len(factors)==5 and all(f.degree()==28 for f in factors)
def bits(v,n=28):
    return [int(v[i]) for i in range(n)]

def coordinates():
    ans=[None]*420
    for a,d in basis():
        parity=[]
        for j in range(420):
            q,r=divmod(int(a[j])<<(4*j//3),d&-d)
            assert r==0
            parity.append(q%2)
        ans[a.degree()]=parity
    return Mat(ans,2)

def blocks(f):
    z=X.pow_mod((2**28-1)//29,f)
    assert z!=one and z.pow_mod(29,f)==one
    # Evaluate each scaled monomial t^k s^r in all 14 Fourier summands.
    # [2] sends s to s*b, up to terms of order 3; t=b+s^2.
    L=[zero]*420
    w=one
    b=X
    for i in range(14):
        d=next(d for d in range(1,15) if pow(d,-5,29) in (pow(2,i,29),-pow(2,i,29)%29))
        c=(z**d+z**(29-d))%f
        u=c
        for k in range(140):
            for r in range(3):
                L[3*k+r]+=(u*w**r)%f
            u=u*b%f
        w=w*b%f
        b=b**4%f
    assert w==one and b==X
    rows=[]
    for j in range(420):
        k,r=divmod(j,3)
        res=L[j] if r==0 else zero
        first=L[j] if r==1 else zero
        second=L[j] if r==2 else L[j-1] if r==0 and k%2 else zero
        diff=(second+first**2)%f
        branch=(first*X.pow_mod(2**28-2,f)%f).pow_mod(2**27,f)
        rows.append(bits(res)+bits(diff)+bits(diff+branch))
    return Mat(rows,2)

M=coordinates()
C=[(M*blocks(f)).tolist() for f in factors]
def constraints(mask):
    def part(v,i):
        return v[:28]+(v[56:] if mask>>i&1 else v[28:56])
    return [sum((part(C[i][j],i) for i in range(5)),[]) for j in range(420)]

data=json.loads(Path('jets.json').read_text())
for mask in range(32):
    rows=constraints(mask)
    assert [Mat(rows,2).rank(),280-Mat(rows[:278],2).rank()]==data['ranks'][mask]
res=[[c for i in range(5) for c in C[i][j][1:28]] for j in range(420)]
assert Mat(res,2).rank()==135 and Mat(res[:278],2).rank()==92
R=Mat(res,2).transpose().rref()[0].tolist()
assert [hex(int(''.join(map(str,r)),2)) for r in reversed(R) if not any(r[:278])]==data['tail']
assert (2**280*11**392*29**419)<2**3672
assert 96**406>2**2673 and 14+406*96**2<2047**2
assert sum(json.loads(Path('prefix.json').read_text())['bounds'][:277])==59922
print("Direct Fourier replay: all 32 ranks and 43 projected rows verified")
