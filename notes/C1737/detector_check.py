"""Independent obstruction replay on the same paths norm polynomial and lifts."""
import sys, json
from pathlib import Path
from hashlib import sha256
from flint import fmpz, fmpz_poly as Z, fmpz_mat as Mat, nmod_poly as P
from math import prod

def digest(x):
    return sha256(str(x).encode('ascii')).hexdigest()

data=Path(sys.argv[1]).read_bytes()
paths=json.loads(Path('paths.json').read_text())
assert sha256(data).hexdigest()==paths['coefficients']
c=list(map(fmpz,data.decode().split()))
F=Z([v for a in c for v in (a,0)])
rows=json.loads(Path('detector.json').read_text())
assert len(rows)==28
for q,n in [(71,14),(971,28)]:
    f=P([int(v%q) for v in F],q)
    t=P([0,1],q)
    assert f.degree()==840 and f.gcd(f.derivative())==1
    assert (t.pow_mod(q**n,f)-t)%f==0
    for d in range(1,n):
        g=f.gcd(t.pow_mod(q**d,f)-t)
        assert g.degree()==(28 if d==n//2 else 0)
    if q==71:
        hs=[P([v%71 for v in row[0]],71) for row in rows]
        hs+= [h(-t) for h in hs]
        assert len(set(map(str,hs)))==56
        assert all(f%h==0 and h.gcd(t.pow_mod(71**7,h)-t)==1 for h in hs)
old=fmpz(1)
for a,b,check,*_ in paths['rows']:
    v=sum(x*fmpz(a)**(840-j)*fmpz(b)**j for j,x in enumerate(F) if x)
    assert digest(v)==check
    old*=abs(v)
def norm(g):
    h=Z(g)
    u=Z([1])
    r=Z([])
    for a in F:
        r+=a*u
        u=u.left_shift(1)%h
    cols=[(r.left_shift(i)%h) for i in range(14)]
    return Mat([[v[i] for v in cols] for i in range(14)]).det()
ns=[norm(row[0]) for row in rows]
total=prod(ns)
for (g,l,check,*_),n in zip(rows,ns,strict=True):
    assert digest(n)==check and n%71**14==0 and n%71**15
    assert max(map(abs,g))<=35 and len(g)==15 and g[-1]==1
    assert (3*l+3*g[11]-3*g[12]*g[13]+g[13]**3)%29==0 and l
    h=Z(g)
    # A different cofactor, and a discriminant-free distinct-root check.
    r=F%h
    cols=[r.left_shift(i)%h for i in range(1,14)]
    minor=Mat([[v[i] for v in cols] for i in range(1,14)]).det()
    bad=2*11*29*71*971*c[-1]*minor*h.resultant(F.derivative()%h)
    w=abs(n)
    bad*=w.gcd(total//n)*w.gcd(old)
    while (d:=w.gcd(bad))>1:
        w//=d
    assert w.root(29)**29!=w
print('Independent obstruction check passed for all 28 pairs')
