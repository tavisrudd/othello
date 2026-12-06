"""Independent finite-field replay using a different quadratic field model.

Recomputes the return chain 9 -> 1 -> 13 -> 9 and the point counts over
F_529 of the root model at all six sibling parameters (the two nonrational
roots of each forward cubic). Run with Python 3; the expected standard output
is independent_replay.out.
"""
p=23
def irr(b,c): return all((x*x+b*x+c)%p for x in range(p))
b,c=next((b,c) for b in range(1,p) for c in range(1,p) if irr(b,c))
# elements (u,v)=u+v*x, x^2=-b x - c
def mul(a,d):
    u1,v1=a;u2,v2=d
    uu=u1*u2; vv=v1*v2; uv=u1*v2+u2*v1
    return ((uu - c*vv)%p, (uv - b*vv)%p)
def add(a,d): return ((a[0]+d[0])%p,(a[1]+d[1])%p)
def pw(a,n):
    r=(1,0)
    while n:
        if n&1: r=mul(r,a)
        a=mul(a,a); n>>=1
    return r
def inv(a): return pw(a,p*p-2)
F=[(u,v) for u in range(p) for v in range(p)]
def sc(k): return (k%p,0)
def J1(X): return mul(mul(add(X,sc(27)),pw(add(X,sc(243)),3)),inv(pw(X,3)))
def J3(t): return mul(mul(add(t,sc(27)),pw(add(t,sc(3)),3)),inv(t))
def roots_fwd(t):
    jt=J3(t); back=mul(sc(729),inv(t))
    R=[X for X in F if X!=(0,0) and J1(X)==jt]
    return R,back
t=sc(9); chain=[t]; sibs=[]
for k in range(3):
    R,back=roots_fwd(t)
    assert len(R)==4 and back in R
    rat=[X for X in R if X!=back and pw(X,p)==X]; irr2=[X for X in R if pw(X,p)!=X]
    assert len(rat)==1 and len(irr2)==2
    sibs.append((t,irr2))
    t=rat[0]; chain.append(t)
print("chain",chain)
def coeffs(t):
    d=add(t,sc(-5))
    A=mul(mul(mul(sc(-27),pw(d,2)),add(t,sc(3))),add(t,sc(27)))
    B=mul(mul(mul(sc(54),pw(d,3)),add(t,sc(27))),add(add(mul(t,t),mul(sc(18),t)),sc(-27)))
    return A,B
def count(A,B):
    n=1
    for x in F:
        r=add(add(pw(x,3),mul(A,x)),B)
        if r==(0,0): n+=1
        elif pw(r,(p*p-1)//2)==(1,0): n+=2
    return n
# all six siblings: residues 1+-7i, 9+-6i, 3+-7i in the i^2=-1 model
# A square root r of -1 in this model translates each element u+v*x to a+b*r;
# a conjugate pair is printed as a+-b*i with b<=11, independently of the choice of r.
r=next(X for X in F if mul(X,X)==sc(-1))
def as_i(X): return next((a,min(bb,p-bb)) for a in range(p) for bb in range(p)
                         if add(sc(a),mul(sc(bb),r))==X)
for parent,pair in sibs:
    for s in pair: print("sib of",parent,s,"= %d+-%di"%as_i(s),count(*coeffs(s)))
# j(E) mod 23 vs j(R_9)
jE=(-199794688*pow(1331,-1,p))%p
A,B=coeffs(sc(9));
num=mul(sc(1728*4),pw(A,3)); den=add(mul(sc(4),pw(A,3)),mul(sc(27),pw(B,2)))
print("jE mod23",jE,"jR9",mul(num,inv(den)))
# F_23 point counts of R_9 vs E
def cnt1(f): return 1+sum(1+(0 if f(x)%p==0 else (1 if pow(f(x)%p,(p-1)//2,p)==1 else -1)) for x in range(p))
print("E",cnt1(lambda x:x**3-x*x-77*x+289))
A,B=coeffs(sc(9)); print("R9",cnt1(lambda x:x**3+A[0]*x+B[0]))
# exact Q check: R_w model vs E via kappa? compute #R_w over F_p for several p vs E
from fractions import Fraction as Fr
w=Fr(-729,11); d=w-5
Aw=-27*d*d*(w+3)*(w+27); Bw=54*d**3*(w+27)*(w*w+18*w-27)
for q in [29,31,37,41,43,47]:
    a=Aw.numerator*pow(Aw.denominator,-1,q)%q; b=Bw.numerator*pow(Bw.denominator,-1,q)%q
    pp=q
    def c1(f,pp=pp): return 1+sum(1+(0 if f(x)%pp==0 else (1 if pow(f(x)%pp,(pp-1)//2,pp)==1 else -1)) for x in range(pp))
    print(q, c1(lambda x:x**3+a*x+b), c1(lambda x:x**3-x*x-77*x+289))
