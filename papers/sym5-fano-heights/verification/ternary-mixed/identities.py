#!/usr/bin/env python3
"""Check the cubic coordinate change and target discriminant exactly."""
from fractions import Fraction as F
from itertools import product

N=6
zero=(0,)*N

def const(v): return {zero:F(v)} if v else {}
def var(i):
    e=[0]*N; e[i]=1
    return {tuple(e):F(1)}
def add(*ps):
    d={}
    for p in ps:
        for e,v in p.items(): d[e]=d.get(e,0)+v
    return {e:v for e,v in d.items() if v}
def scale(p,n): return {e:n*v for e,v in p.items() if n*v}
def mul(*ps):
    out=const(1)
    for p in ps:
        d={}
        for (e,a),(f,b) in product(out.items(),p.items()):
            g=tuple(x+y for x,y in zip(e,f)); d[g]=d.get(g,0)+a*b
        out={e:v for e,v in d.items() if v}
    return out
def power(p,n): return mul(*([p]*n))
Z,c,x,y,w,k=map(var,range(6))
b=scale(Z,F(1,3)); a=add(b,c)
Q=add(scale(mul(a,b,add(a,b)),-1),mul(a,x,x),mul(b,y,y),scale(mul(add(a,b),w,w),-1))
P=add(power(a,3),mul(a,a,b),scale(mul(a,b,b),-2),scale(power(b,3),-1),scale(mul(b,x,x),-1),mul(add(a,b),y,y),scale(mul(x,y,w),2),scale(mul(a,w,w),-1))
lhs=add(scale(P,2),mul(add(scale(k,27),const(-1)),Q))
rhs=add(scale(mul(k,power(Z,3)),-2),mul(add(const(1),scale(k,-9)),c,power(Z,2)),mul(Z,add(mul(add(const(3),scale(k,-9)),power(c,2)),mul(add(scale(k,9),const(-1)),power(x,2)),mul(add(scale(k,9),const(1)),power(y,2)),scale(mul(k,power(w,2)),-18))),scale(power(c,3),2),mul(add(scale(k,27),const(-1)),c,power(x,2)),scale(mul(c,power(y,2)),2),scale(mul(add(scale(k,27),const(1)),c,power(w,2)),-1),scale(mul(w,x,y),4))
assert lhs==rhs
print('B cubic coordinate identity: exact')
z=Z; d=add(z,const(-5)); t=add(z,const(27))
a2=mul(d,t); a4=scale(mul(power(d,2),t),-72); a6=scale(mul(power(d,3),t,add(scale(z,64),const(2160))),-1)
b2=scale(a2,4); b4=scale(a4,2); b6=scale(a6,4); b8=add(scale(mul(a2,a6),4),scale(power(a4,2),-1))
disc=add(scale(mul(power(b2,2),b8),-1),scale(power(b4,3),-8),scale(power(b6,2),-27),scale(mul(b2,b4,b6),9))
assert disc==scale(mul(power(z,3),power(t,2),power(d,6)),2**12)
print('target discriminant identity: exact')
