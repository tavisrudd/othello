"""C1737: eliminate the intercept at a prescribed chord slope."""
from even import psi, Z
from flint import fmpz
from functools import cache
from hashlib import sha256
from pathlib import Path
import json,sys
from concurrent.futures import ProcessPoolExecutor
from flint import fmpz_mod_poly_ctx

@cache
def remainders(c):
    H=psi(29)(Z([-19,1]))
    t=Z([0,1])
    M=(t*t-289,77+2*c*t,1+c*c)
    a=b=d=Z([])
    for coef in reversed(list(H)):
        a,b,d=coef+d*M[0],a+d*M[1],b+d*M[2]
    return a,b,d

def strip(n,k):
    n=abs(n)
    while n>1:
        r=n.gcd(k)
        if r==1: break
        n//=r
    return n

def cubnorm(a,A,B,C):
    # X^3=A X²+B X+C
    x,y,z=a
    u=(x+y*A+z*(A*A+B))
    v=y+z*A
    return x*((x+z*B)*u-v*(y*B+z*(A*B+C))) - z*C*(y*u-z*(y*B+z*(A*B+C))) + v*C*(y*v-z*(x+z*B))

def dep(c,m,l):
    R=fmpz_mod_poly_ctx(m)
    X=R([0,1])
    Y=c*X+l
    F=X**3-X**2-77*X+289-Y*Y
    A,B,C=-F[2],-F[1],-F[0]
    def norm(p):
        return fmpz(int(cubnorm([p[i] for i in range(3)],A,B,C)))
    yield norm(F.derivative())
    @cache
    def d(i):
        poly=psi(i)(Z([-19,1]))
        v=R([x for x in poly])%F
        return v if i%2 else v*(2*Y)%F
    def dx(i):
        return (d(i-1)*d(i+1))%F,(d(i)**2)%F
    for i in [2,3,4,8]:
        s,t=dx(i)
        u,v=dx(i+1)
        yield norm(((3*X-1-c*c)*t*v-s*v-u*t)%F)

def evaluate(f,x,m):
    y=fmpz(0)
    for c in reversed(list(f)):
        y=(y*x+c)%m
    return y

def digest(n):
    return sha256(hex(int(n)).encode('ascii')).hexdigest()

def restrictions(c):
    a,b,d=remainders(c)
    r=abs(b.resultant(d))
    s=abs(a.resultant(d))
    assert r and s
    return r,s

def solve(c):
    a,b,d=remainders(c)
    r,s=restrictions(c)
    m=strip(r.gcd(s),2*3*11*29)
    m=strip(m,r//m)
    start=m.bit_length()
    while True:
        assert m>1
        R=fmpz_mod_poly_ctx(m)
        u,v=R(list(b)),R(list(d))
        assert u.degree()==279 and v.degree()==278
        while v.degree()>1:
            h=fmpz(int(v[v.degree()]))
            if h.gcd(m)!=1:
                m=strip(m,h)
                break
            w=u%v
            if not w:
                raise ValueError("multiple intercepts")
            u,v=v,w
        else:
            assert v.degree()==1
            h=fmpz(int(v[1]))
            if h.gcd(m)!=1:
                m=strip(m,h)
                continue
            l=-fmpz(int(v[0]))*pow(h,-1,m)%m
            break
    for f in (a,b,d):
        m=m.gcd(evaluate(f,l,m))
    m=strip(m,r//m)
    assert m>1
    pre=m.bit_length()
    for bad in dep(c,m,l%m):
        m=strip(m,bad)
    assert (r//m).gcd(m)==1 and m.root(29)**29!=m
    return c,r,m,l%m,start,pre

def summary(results):
    rows=[]
    for c,r,m,l,start,pre in results:
        w=m
        for k,s,*_ in results:
            if k!=c: w=strip(w,s)
        assert w>1 and w.root(29)**29!=w
        rows.append(dict(c=c,start=start,pre=pre,independent=m.bit_length(),
            private=w.bit_length(),r=digest(r),modulus=digest(w),intercept=digest(l%w)))
    return rows

if __name__=='__main__':
    with ProcessPoolExecutor(3) as pool:
        rows=summary(list(pool.map(solve,[1,2,3])))
    out=json.dumps(rows,sort_keys=True,indent=2)+'\n'
    if sys.argv[1:]==['--check']:
        assert Path(__file__).with_suffix('.json').read_text()==out
    else:
        print(out,end='')
