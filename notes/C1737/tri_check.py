"""Second computation via shifted reduction and integral subresultants."""
from even import psi, Z
from flint import fmpz, fmpz_mod_poly_ctx as Ctx
from hashlib import sha256
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json

def polys(c):
    t=Z([0,1])
    a=b=d=Z([])
    for h in reversed(list(psi(29))):
        a,b,d=h-19*a+(t*t-289)*d,a-19*b+(77+2*c*t)*d,b+(c*c-18)*d
    return a,b,d

def clean(n,bad):
    while n.gcd(bad)>1:
        n//=n.gcd(bad)
    return n
def hexdigest(x):
    return sha256(hex(int(x)).encode()).hexdigest()

def linear(u,v):
    # Consecutive degree subresultants. Retain all pivot factors.
    scale=fmpz(1)
    piv=[]
    while v.degree()>1:
        j=v.degree()
        h=v[j]
        piv.append(h)
        p=h*u[j]-v[j-1]*u[j+1]
        q=h*u[j+1]
        w=((u*h)*h-v*Z([p,q]))//(scale*scale)
        assert w.degree()==j-1
        u,v,scale=v,w,h
    return v,piv

def depcheck(c,m,b):
    # For each P on the cubic, check [j]P misses the chord.
    K=Ctx(m)
    X=K([0,1])
    Y=c*X+b
    F=X**3-X**2-77*X+289-Y**2
    def norm(z):
        f=z%F
        g=(X*f)%F
        h=(X*g)%F
        return fmpz(int(f[0]*(g[1]*h[2]-g[2]*h[1])+
                        f[1]*(g[2]*h[0]-g[0]*h[2])+
                        f[2]*(g[0]*h[1]-g[1]*h[0])))
    yield norm(F.derivative())
    # Affine multiples computed by doubling or adding the original P.
    def inv(z):
        # Cayley-Hamilton on the cubic algebra.
        f=z%F
        tr=f[0]+(f*X%F)[1]+(f*X**2%F)[2]
        t=f*f%F
        tr2=t[0]+(t*X%F)[1]+(t*X**2%F)[2]
        y=((tr*tr-tr2)*pow(2,-1,m)-tr*f+t)*pow(norm(f),-1,m)%F
        assert y*f%F==1
        return y
    x,y=X,Y
    for i in range(2,10):
        slope=((3*x*x-2*x-77)*inv(2*y) if i==2 else (y-Y)*inv(x-X))%F
        x1=(slope*slope+1-X-x)%F
        y1=(slope*(X-x1)-Y)%F
        if i-1 in (2,3,4,8):
            yield norm(c*c-slope*slope)
        x,y=x1,y1

def replay(c):
    a,b,d=polys(c)
    r=abs(d.resultant(b))
    m=clean(r.gcd(a.resultant(d)),1914)
    m=clean(m,r//m)
    start=m.bit_length()
    v,piv=linear(b,d)
    for p in piv+[v[1]]:
        m=clean(m,p)
    l=-v[0]*pow(v[1],-1,m)%m
    R=Ctx(m)
    for f in [a,b,d]:
        m=m.gcd(fmpz(int(R(list(f))(l))))
    m=clean(m,r//m)
    pre=m.bit_length()
    for h in depcheck(c,m,l%m):
        m=clean(m,h)
    return c,r,m,l,start,pre

if __name__=='__main__':
    with ProcessPoolExecutor(3) as pool:
        results=list(pool.map(replay,[1,2,3]))
    rows=[]
    for c,r,m,l,start,pre in results:
        w=m
        for d,s,*_ in results:
            if c!=d:
                w=clean(w,s)
        assert r%w==0 and w.gcd(r//w)==1
        t=w.root(29)
        assert t**29<w<(t+1)**29
        rows.append(dict(c=c,start=start,pre=pre,independent=m.bit_length(),
            private=w.bit_length(),r=hexdigest(r),modulus=hexdigest(w),intercept=hexdigest(l%w)))
    print([(v['c'],v['pre'],v['private']) for v in rows])
    assert rows==json.loads(Path(__file__).with_name('tri.json').read_text())
