#!/usr/bin/env python3
from math import isqrt
from pathlib import Path
import json
import sympy as s
def norm(t):
    a,b,c=t;return a**3+2*b**3+4*c**3-6*a*b*c

x,h,u=s.symbols('x h u')
C=25*u**3+4320*u*u+668736*u+5785344
Q=25*h**6+4320*h**5+670761*h**4+6018624*h**3+18110547*h*h+3149280*h+492075
f=4*x**3+516*x*x+3720*x+24025
F=(x*x-1660608)*(x**3-1548*x*x+133920*x-10378800)
alpha=2**s.Rational(1,3)
assert s.cancel(Q/h**3-C.subs(u,h+27/h))==0
assert s.expand(12**4*(f*(186**2-3*x*x)).subs(x,-x/12)-F)==0
assert s.Poly(x**2-1660608,x).is_irreducible and s.Poly(x**3-1548*x*x+133920*x-10378800,x).is_irreducible
# Independent check of the cubic field identification without relying on its discriminant.
theta=-172-114*alpha-108*alpha**2
assert s.simplify(theta**3+516*theta**2+14880*theta+384400)==0
assert s.Poly(x**3+516*x*x+14880*x+384400,x).is_irreducible
assert set(s.factorint(abs(int(s.discriminant(x**3+516*x*x+14880*x+384400,x)))))=={2,3,5,31}
assert s.cancel(Q.subs(h,s.Rational(-15,43))-(s.Rational(92438280,43**3))**2)==0
assert not isqrt(15**2+27*43**2)**2==15**2+27*43**2
assert norm((-1,1,0))==1 and norm((1,2,-1))==25 and norm((9,2,-3))==961
assert all((-172-114*t-108*t*t)%p==r for p,t,r in [(5,3,4),(31,20,11)])
assert pow(20,15,31)==1
lin=[]
for p,t in [(5,3),(31,20)]:
    row=[int(pow(sum(a*t**i for i,a in enumerate(g))%p,(p-1)//2,p)==p-1) for g in [(-1,1,0),(1,2,-1),(9,2,-3)]]
    lin.append(row)
assert lin==[[1,1,1],[0,1,1]]
# C2 rank obstruction: nontrivial mod-two classes of known points.
xs=[-992,-684,0,372,1116,2077];ys=[42284000,36975312,4151520,13700016,12869712,82252951]
assert all(int(F.subs(x,a))==b*b for a,b in zip(xs,ys))
rows=[];basis={}
for p,g in [(7,x*x+2),(13,x+1),(17,x-1),(17,x*x+3)]:
    pp=s.Poly(F,x,modulus=p);gg=s.Poly(g,x,modulus=p)
    assert pp.gcd(pp.diff()).degree()==0 and pp.rem(gg).is_zero and gg.is_irreducible
    vals=[int(gg.eval(a))%p for a in xs];assert all(vals)
    row=[int(pow(v,(p-1)//2,p)==p-1) for v in vals]
    rows.append([p,str(g),row]);m=sum(v<<i for i,v in enumerate(row))
    while m and m.bit_length()-1 in basis:m^=basis[m.bit_length()-1]
    if m:basis[m.bit_length()-1]=m
assert len(basis)==4

def add(P,Q,p,a2,a4):
    if P is None:return Q
    if Q is None:return P
    x,y=P;u,v=Q
    if x==u and (y+v)%p==0:return None
    if x==u:l=(3*x*x+2*a2*x+a4)*pow(2*y%p,-1,p)%p
    else:l=(v-y)*pow((u-x)%p,-1,p)%p
    X=(l*l-a2-x-u)%p;return X,(l*(x-X)-y)%p

def mult(n,P,p,a2,a4):
    R=None
    for _ in range(n):R=add(R,P,p,a2,a4)
    return R

assert Q.subs(h,-3)==6696**2
assert s.Poly(C,u).is_irreducible
qr=[]
for p,t in [(23,7),(47,12)]:
    assert t*t%p==3
    a=3*t%p; c0=int(C.subs(u,-2*a))%p;c1=int(s.diff(C,u).subs(u,-2*a))%p;c2=int(s.diff(C,u,2).subs(u,-2*a)/2)%p
    a2=c1;a4=c2*c0%p;a6=25*c0*c0%p
    assert c0 and (a2*a2*a4*a4-4*a4**3-4*a2**3*a6-27*a6*a6+18*a2*a4*a6)%p
    P0=(0,5*c0%p);hh=-3%p;ss=6696%p;uu=(hh+27*pow(hh,-1,p))%p;v=(hh+a)*ss*pow(hh*hh%p,-1,p)%p
    den=(uu+2*a)%p;P1=(c0*pow(den,-1,p)%p,c0*v*pow(den*den%p,-1,p)%p)
    assert all((y*y-x**3-a2*x*x-a4*x-a6)%p==0 for x,y in [P0,P1])
    N=1+sum((y*y-x**3-a2*x*x-a4*x-a6)%p==0 for x in range(p) for y in range(p))
    assert N%4==2
    r=[int(mult(N//2,P,p,a2,a4) is not None) for P in [P0,P1]]
    qr.append({'p':p,'sqrt3':t,'order':N,'points':[P0,P1],'row':r})
assert [r['row'] for r in qr]==[[1,0],[0,1]]
print('PASS E0 field and two linear squareclass constraints',lin)
print('PASS C2 four independent mod-two witnesses',rows)
print('PASS Q genus-two twist two independent mod-two witnesses',qr)
Path(__file__).with_name('results').joinpath('rank_obstructions.json').write_text(json.dumps({'E0_simple_constraints':lin,'C2_points':list(zip(xs,ys)),'C2_rows':rows,'Q_rows':qr},indent=2)+'\n')
