"""Principal orbits for the local quartic. See orbit.org."""
from four import P,t,sieve,root,cycle
from flint import fmpz,fmpq
from math import prod
from pathlib import Path
from itertools import product
import json,sys
q=7309
def curve(x):
    return x**3-x*x-77*x+289

def add(A,B,m):
    if A is None: return B
    if B is None: return A
    x,y=A
    u,v=B
    if x==u:
        if (y+v)%m==0: return None
        l=(3*x*x-2*x-77)*pow(2*y,-1,m)%m
    else:
        l=(v-y)*pow(u-x,-1,m)%m
    w=(l*l+1-u-x)%m
    return w,(l*(x-w)-y)%m

def mul(P,k,m):
    r=None
    for i in bin(k)[2:]:
        r=add(r,r,m)
        if i=='1': r=add(r,P,m)
    return r

def seed():
    assert fmpz(q).is_prime()
    S={i*i%q:i for i in range(q)}
    h=1+sum(1 if v==0 else 2*(v in S) for x in range(q) for v in [curve(x)%q])
    assert h==7395
    R=next(r for i in range(q) if curve(i)%q in S
           if (r:=mul((i,S[curve(i)%q]),h//29,q)) is not None)
    z=next(pow(i,(q-1)//29,q) for i in range(2,q) if pow(i,(q-1)//29,q)!=1)
    return R,z

def traces(R,z,m):
    pts=[mul(R,j,m) for j in range(29)]
    A=[sum((pow(z,d,m)-1)**3 * pow(x,43,m)*y for d in range(1,29)
           for x,y in [pts[pow(2,11*k,29)*pow(d,-5,29)%29]])%m for k in range(28)]
    w=[(-pow(2,-k,29)+14)%29-14 for k in range(28)]
    return [sum(w[j]*A[(k+j)%28] for j in range(28))%m for k in range(28)]

def coeff(u):
    b=[1,15*u%29,(-pow(8,-1,29)*u*u)%29,pow(16,-1,29)*u**3%29]
    return [((x*pow(2*(1-16**j),-1,29)+14)%29-14) for x,j in zip(b,(57,69,81,93))]
def value(c,x,m):
    return (1+sum(a*pow(x,j,m) for a,j in zip(c,(57,69,81,93))))%m

def lift():
    from even import psi
    R,z=seed()
    m=q*q
    x,y=R
    H=psi(29)
    r=x-19
    assert int(H(r))%q==0
    x=(x-int(H(r))*pow(int(H.derivative()(r)),-1,q))%m
    y=(y+(curve(x)-y*y)*pow(2*y,-1,q))%m
    z=pow(z,q,m)
    assert int(H(x-19))%m==(curve(x)-y*y)%m==0
    assert pow(z,29,m)==1 and z%q!=1
    return (x,y),z

def local(u,c,sign):
    p=163
    X=1+sum(a*t**j for a,j in zip(c,(57,69,81,93)))
    def ratio(f,g):
        return (f*g.inverse_series_trunc(p)).truncate(p)
    R=ratio(X,X(-t))
    Y=ratio(R,R(16*t))
    Z=Y+Y.inverse_series_trunc(p)
    proj=P([int(x) if j%14 else 0 for j,x in enumerate(Z)])
    assert proj==t**114+25*t**162 and Z-proj==2+u*t**126
    s,f=sieve(proj,p)
    assert s==48 and f==14*(t**4-1) and not f(u)
    assert root(57,(Z-2)//t**114,49)==(Y if sign==1 else Y.inverse_series_trunc(p)).truncate(106)
    L=ratio(t*Y.derivative(),Y)
    assert [int(L[i]) for i in (1,57,85)]==[0,(-sign)%29,0]

def run():
    R,z=lift()
    T=traces(R,z,q*q)
    assert len(set(a%q for a in T))==28
    rows=[]
    for u,sign in product((1,12,17,28),(1,-1)):
        c=[sign*v for v in coeff(u)]
        local(u,c,sign)
        V=[value(c,x,q*q) for x in T]
        b=(-V[0]*pow(29,-1,q)+q//2)%q-q//2
        B=[(x+29*b)%(q*q) for x in V]
        assert B[0]%q==0 and B[0] and all(x%q for x in B[1:])
        Y=[B[i]*B[(i+18)%28]*pow(B[(i+14)%28]*B[(i+4)%28],-1,q)%q
           for i in range(1,28,4)]
        X=[(y+pow(y,-1,q))%q for y in Y]
        assert len(set(X))==7 and prod(Y)%q==1
        K=[]
        G=[]
        for i in range(7):
            f,g=cycle([fmpq(v) for v in X[i+1:]+X[:i+1]])
            assert int(f)%q==0 and int(g)%q!=0
            G.append(int(g)%q)
            K.append(int(g)*(Y[i]-pow(Y[i],-1,q))%q)
        assert len(set(K))==1 and K[0]
        W=prod(T[1::4])%q
        C=G[0]**2*(X[0]**2-4)*pow(W,-2,q)%q
        square=next(i for i in range(1,q) if i*i%q==C)
        recovered=[(x+square*W*pow(g,-1,q))*pow(2,-1,q)%q for x,g in zip(X,G)]
        assert recovered in (Y,[pow(v,-1,q) for v in Y])
        rows.append(dict(u=u,sign=sign,c=c,b=b,B=B,Y=Y,scale=K[0]))
    return dict(R=R,z=z,T=T,rows=rows)

if __name__=='__main__':
    out=json.dumps(run(),sort_keys=True)+'\n'
    if sys.argv[1:]==['--check']:
        assert out==Path(__file__).with_name('orbit.json').read_text()
    else:
        print(out,end='')
