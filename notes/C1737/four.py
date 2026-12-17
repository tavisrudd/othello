"""Local completion test in the scalar eigenparameter; see sharp.org."""
from flint import nmod_poly as Poly, fmpq_poly, fmpq
from itertools import product
from hashlib import sha256
from collections import Counter
import json, sys
from pathlib import Path

def P(c):
    return Poly(c,29)

t=P([0,1])
one=t**0
def sqrt_unit(v,m):
    r=next((i for i in range(1,15) if i*i%29==int(v[0])),None)
    if r is None:
        raise ValueError("nonsquare or zero constant")
    f=P([r])
    k=1
    while k<m:
        k=min(2*k,m)
        f=((f+v*f.inverse_series_trunc(k))*15).truncate(k)
    assert (f*f-v).truncate(m)==0
    return f

def root(n,a,m):
    # Trace X=2+t^(2n)*a; return Y to precision n+m.
    b=(t**n*a).truncate(m)
    return 1+t**n*(15*b+sqrt_unit(a+22*b*b,m)).truncate(m)

def norm_defect(n,a,m):
    y=root(n,a,m)
    f=one
    for i in range(7):
        f=(f*y(P([0,pow(16,i,29)]))).truncate(n+m)
    assert (f-1).truncate(n)==0
    return (f-1)//(t**n)

def interpolate():
    for i in range(5):
        q=one
        for j in range(5):
            if i!=j:
                q*= (t-j)*pow(i-j,-1,29)
        yield q
weights=list(interpolate())

def sieve(two_p,precision):
    """Coefficients of 2Qz through t^(precision-1); return first digit test."""
    assert 1<=precision<=840 and two_p.degree()<precision
    assert all(i%2==0 and i%14 for i,c in enumerate(two_p) if c)
    if not two_p:
        if precision<=170:
            raise ValueError("insufficient precision")
        return None
    n=next(i for i,c in enumerate(two_p) if c)//2
    if not n%2 or n>85 or pow(int(two_p[2*n]),14,29)!=1:
        return None
    d=7-n%7
    m=8*d+1
    if precision<2*n+m:
        raise ValueError("insufficient precision")
    a=two_p//(t**(2*n))
    values=[norm_defect(n,a+i*t**(2*d),m) for i in range(5)]
    s=next(j for j in range(m) if any(v[j] for v in values))
    return s,sum(int(v[s])*w for v,w in zip(values,weights))

def append(f,x):
    # Norm of f(V) modulo V²-x Z V+x²+Z²-4 over Q[Z].
    z=fmpq_poly([0,1])
    a=b=fmpq_poly([])
    h=x*x+z*z-4
    for c in reversed(list(f)):
        a,b=c-h*b,a+x*z*b
    return a*a+x*z*a*b+h*b*b

def cycle(X):
    """Seven rational traces; last partial derivative as well as P."""
    assert len(X)==7
    f=fmpq_poly([-X[0],1])
    for x in X[1:6]:
        f=append(f,x)
    assert f.degree()==32 and f[32]==1
    return f(X[6]),f.derivative()(X[6])

def fixtures():
    r=list(map(fmpq,[2,3,5,7,11,13]))
    r.append(fmpq(1,30030))
    X=[v+1/v for v in r]
    K=[]
    for i in range(7):
        y,g=cycle(X[:i]+X[i+1:]+[X[i]])
        assert y==0 and g
        K.append(g*(r[i]-1/r[i]))
    assert len(set(map(str,K)))==1
    assert cycle(X[:6]+[X[6]+1])[0]!=0
    assert cycle([fmpq(2)]*7)==(0,0)
    return sha256(str(K[0]).encode()).hexdigest()

def record():
    h=sha256()
    hist=Counter()
    counts=Counter()
    for n in range(1,86,2):
        if n%7==0:
            continue
        d=7-n%7
        s,f=sieve(t**(2*n),2*n+8*d+1)
        assert s<=8*d and f.degree()<=4
        counts[str(f.degree())]+=1
    for A,B,C in product(range(29),repeat=3):
        p=t**114+A*t**138+B*t**150+C*t**162
        s,f=sieve(p,163)
        assert s==48 and f.degree()==4
        h.update(bytes(int(f[i]) for i in range(5)))
        hist[str(sum(f(i)==0 for i in range(29)))]+=1
    return dict(degrees=dict(counts),digits=dict(hist),sha256=h.hexdigest(),cycle=fixtures())
if __name__=='__main__':
    out=json.dumps(record(),sort_keys=True)+'\n'
    if sys.argv[1:]==['--check']:
        assert out==Path('four.json').read_text()
    else:
        print(out,end='')
