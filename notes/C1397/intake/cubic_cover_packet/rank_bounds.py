"""Conservative 2-isogeny descent over Q(a), a^3=2; no external CAS."""
from fractions import Fraction as F
from itertools import product
from math import prod
import json
from pathlib import Path
I=(1,0,0); Z=(0,0,0); a=(0,1,0)
def add(x,y): return tuple(i+j for i,j in zip(x,y))
def neg(x): return tuple(-i for i in x)
def sub(x,y): return add(x,neg(y))
def scale(x,c): return tuple(c*i for i in x)
def mul(x,y):
    r=[0]*5
    for i,u in enumerate(x):
        for j,v in enumerate(y): r[i+j]+=u*v
    return (r[0]+2*r[3],r[1]+2*r[4],r[2])
def power(x,n):
    if n<0: return power(inv(x),-n)
    r=I
    while n:
        if n&1:r=mul(r,x)
        x=mul(x,x);n//=2
    return r
def norm(x):
    u,v,w=x;return u**3+2*v**3+4*w**3-6*u*v*w
def inv(x):
    u,v,w=x;d=norm(x)
    return tuple(F(i,d) for i in (u*u-2*v*w,2*w*w-u*v,v*v-u*w))
def div(x,y): return mul(x,inv(y))
def integral(x):return all(F(i).denominator==1 for i in x)
def valunit(x,pi):
    if x==Z: return (10**6,Z)
    v=0
    while True:
        y=div(x,pi)
        if not integral(y):return v,tuple(int(t) for t in x)
        x=y;v+=1

def residue(x,p,g):
    q=[int(i)%p for i in x]
    for j in range(len(q)-1,len(g)-2,-1):
        c=q[j]
        for k in range(len(g)-1):q[j-len(g)+1+k]=(q[j-len(g)+1+k]-c*g[k])%p
    return tuple(q[:len(g)-1])

def fm(x,y,p,g):
    d=len(g)-1;r=[0]*(2*d-1)
    for i,u in enumerate(x):
        for j,v in enumerate(y):r[i+j]=(r[i+j]+u*v)%p
    for j in range(len(r)-1,d-1,-1):
        c=r[j]
        for k in range(d):r[j-d+k]=(r[j-d+k]-c*g[k])%p
    return tuple(r[:d])
def fa(x,y,p):return tuple((u+v)%p for u,v in zip(x,y))
def fp(x,n,p,g):
    r=(1,)+(0,)*(len(g)-2)
    while n:
        if n&1:r=fm(r,x,p,g)
        x=fm(x,x,p,g);n//=2
    return r

def square(x,p,g):return fp(x,(p**(len(g)-1)-1)//2,p,g)==(1,)+(0,)*(len(g)-2)

# label, p, monic residual factor (low to high), integral principal generator
prime_data=[('2',2,(0,1),a),('3',3,(1,1),(1,1,0)),
 ('5l',5,(2,1),(-3,0,2)),('5q',5,(-1,-2,1),None),
 ('11l',11,(4,1),(-3,5,-2)),('11q',11,(5,-4,1),None),
 ('31a',31,(-4,1),(-1,0,2)),('31b',31,(-7,1),(-1,2,1)),('31c',31,(-20,1),(-1,-4,4)),
 ('251l',251,(-50,1),(-1,-4,5)),('251q',251,(-10,50,1),None)]
primes=[]
for name,p,g,pi in prime_data:
    if pi is None:
        pi=div((p,0,0),next(t[3] for t in primes if t[1]==p));assert integral(pi);pi=tuple(int(t) for t in pi)
    assert abs(norm(pi))==p**(len(g)-1), (name,pi,norm(pi))
    assert residue(pi,p,g)==(0,)*(len(g)-1)
    primes.append((name,p,g,pi))

# Local squareclasses of x on y²=x(x²+A*x+B); conservative when residue cancels.
def local_classes(A,B,pr):
    name,p,g,pi=pr
    av,au=valunit(A,pi);bv,bu=valunit(B,pi)
    a0=residue(au,p,g);b0=residue(bu,p,g)
    zero=(0,)*(len(g)-1)
    allowed={(0,True),(bv%2,square(b0,p,g))}
    if p==2:return {(i,s) for i in range(2) for s in (False,True)}
    for t in range(bv+1):
        w=min(2*t,av+t,bv)
        for u in product(range(p),repeat=len(g)-1):
            if u==zero:continue
            uc=(t%2,square(u,p,g))
            if uc in allowed:continue
            R=zero
            if 2*t==w:R=fa(R,fm(u,u,p,g),p)
            if av+t==w:R=fa(R,fm(a0,u,p,g),p)
            if bv==w:R=fa(R,b0,p)
            if R==zero or ((t+w)%2==0 and square(fm(u,R,p,g),p,g)):
                allowed.add(uc)
    return allowed

def real_positive(x):
    # certified sign at unique real root, interval [1259921049,1259921050]/1e9
    lo=F(1259921049,10**9);hi=F(1259921050,10**9)
    assert lo**3<2<hi**3
    zlo=zhi=F(x[0]);
    for i in (1,2):
        l=x[i]*lo**i;h=x[i]*hi**i;zlo+=min(l,h);zhi+=max(l,h)
    assert zlo>0 or zhi<0,x
    return zlo>0

def bound(A,B,positive):
    support=[pr for pr in primes if valunit(B,pr[3])[0]]
    remain=B
    for pr in support:
        v,_=valunit(remain,pr[3]);remain=div(remain,power(pr[3],v))
    assert abs(norm(remain))==1,(B,remain,norm(remain))
    names=['-1','unit']+[pr[0] for pr in support]
    gens=[(-1,0,0),(-1,1,0)]+[pr[3] for pr in support]
    candidates=[]
    for bits in product((0,1),repeat=len(gens)):
        x=I
        for j,b in enumerate(bits):
            if b:x=mul(x,gens[j])
        if not positive or real_positive(x):candidates.append((bits,x))
    before=len(candidates);log=[]
    for pr in primes:
        label,p,g,pi=pr
        if p==2:continue
        allowed=local_classes(A,B,pr)
        candidates=[(bits,x) for bits,x in candidates if (lambda vu:(vu[0]%2,square(residue(vu[1],p,g),p,g)) in allowed)(valunit(x,pi))]
        log.append([label, sorted([list(t) for t in allowed]), len(candidates)])
    return {'generators':names,'before':before,'local':log,'survivors':[list(x[0]) for x in candidates], 'count':len(candidates)}

def main():
    g=(-8,-6,9);b0=sub((25,0,0),scale(mul(g,g),12))
    out={}
    for name,d in [('1',I),('d',(-7,26,-8))]:
        A=scale(d,150);B=scale(mul(mul(d,d),b0),225)
        BB=sub(mul(A,A),scale(B,4));AA=scale(A,-2)
        print(name,'B norm',norm(B),'BB norm',norm(BB),flush=True)
        u=bound(A,B,False);v=bound(AA,BB,True)
        print('E',u,'Eprime',v,flush=True)
        out[name]={'E':u,'Eprime':v}
    Path('results/rank_bounds.json').write_text(json.dumps(out,indent=2))

if __name__=='__main__':main()

# Note: imported by dyadic.py; standard main above produces odd-place certificate.
