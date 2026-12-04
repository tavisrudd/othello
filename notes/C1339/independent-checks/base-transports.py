#!/usr/bin/env python3
"""Check stored based-star translations by exact transport in Q(s), s^2=-11."""
from fractions import Fraction as F
class K:
 def __init__(self,a=0,b=0): self.a,self.b=F(a),F(b)
 def __add__(x,y):
  if not isinstance(y,K):y=K(y)
  return K(x.a+y.a,x.b+y.b)
 __radd__=__add__
 def __neg__(x):return K(-x.a,-x.b)
 def __sub__(x,y):return x+-coerce(y)
 def __rsub__(x,y):return coerce(y)+-x
 def __mul__(x,y):
  y=coerce(y);return K(x.a*y.a-11*x.b*y.b,x.a*y.b+x.b*y.a)
 __rmul__=__mul__
 def __truediv__(x,y):
  y=coerce(y);n=y.a*y.a+11*y.b*y.b
  return x*K(y.a/n,-y.b/n)
 def __rtruediv__(x,y):return coerce(y)/x
 def __pow__(x,n):
  if n<0:return (1/x)**(-n)
  z=K(1)
  for _ in range(n):z=z*x
  return z
 def __eq__(x,y):y=coerce(y);return (x.a,x.b)==(y.a,y.b)
 def __repr__(x):return f'({x.a}) + ({x.b})s'
def coerce(x):return x if isinstance(x,K) else K(x)
s=K(0,1)
def root_bases(a):
 return [(3*(a**4+22*a*a+96*a+153),-108*(a**4+8*a**3+30*a*a+88*a+81)),(3*(a*a+3)*(a*a+19),108*(a**4+22*a*a-7))]
def transport(pt,a,reciprocal):
 x,y=pt;z=a*a
 A=-27*(z-5)**2*(z+3)*(z+27);B=54*(z-5)**3*(z+27)*(z*z+18*z-27)
 assert y*y==x**3+A*x+B
 if reciprocal:
  c=K(F(-21,11));x,y=x/c**2,y/c**3
 else:
  k=3*(z-5)*(z+27);v=2*(3*k*k+A);u=4*(k**3+A*k+B);q=1/(x-k)
  x,y=x+q*v+q*q*u,y*(1-q*q*v-2*q**3*u)
 x,y=(x+192)/576,y/13824
 assert y*y==x**3-x*x-77*x+289
 return x,y
expect=[[(K(281)-7*s)/50,(K(-123)+56*s)/125], [K(0),K(-17)],[(K(465)-33*s)/98,(K(957)+418*s)/343],[K(F(2032,441)),K(F(-30437,9261))]]
actual=[]
for a,rec in [(s,False),(27/s,True)]:
 for pt in root_bases(a):actual.append(transport(pt,a,rec))
assert all(tuple(e)==a for e,a in zip(expect,actual))
for name,pt in zip(['z U','z W','w U','w W'],actual):print(name,pt)
print('All four hard-coded based translations match the general root-base formulas after the stated transports.')

permutations=[[4,3,2,1,0,5],[2,4,0,3,1,5],[1,3,0,4,2,5],[2,0,4,1,3,5],[0,1,2,3,4,5]]
for marking in [s,27/s]:
 t=6/(marking-1)
 for j,p in enumerate(permutations):
  inputs=[]
  for row in [[0,0,0,1,0],[0,0,0,0,1]]:
   a,b,x,y,w=map(K,row);ambient=[a+x,a-x,b+y,b-y,-a-b+w,-a-b-w]
   u=[ambient[k] for k in p]
   a,b,x,y,w=[q/2 for q in [u[0]+u[1],u[2]+u[3],u[0]-u[1],u[2]-u[3],u[4]-u[5]]]
   inputs.append([t*a+(t+3)*b,-(t+3)*a-3*b,t*x,y,w])
  v,w,q,y,h=inputs[0];vv,ww,qq,yy,hh=inputs[1]
  if j==4:continue
  den=v*ww-vv*w
  select=lambda q,qq:((q*ww-qq*w)/den,(v*qq-vv*q)/den)
  a,b=select(q,qq);c,d=select(y,yy);e,f=select(h,hh)
  assert a!=0

  trace=(1-2*a*b)/a**2
  m=e+a*d+c*(1/a-b);n=f+b*d-c*b*b/a
  size=t*t+3*t+9;factor=t*t-3*t-9
  alpha=t*(t+6)*factor/size**3
  beta=factor*(2*t**4-6*t**3-54*t*t-54*t-81)/(t*t*size**3)
  scale=18*(marking*marking+3)/(marking-1)
  shift=beta*scale**2/3
  slope=m*scale
  raw_x=slope*slope-2*shift-trace*alpha*scale**2
  raw_y=slope*(shift-raw_x)-n*alpha*scale**3
  expected=root_bases(marking)[j//2]
  assert (raw_x,raw_y)==expected
  print('Direct raw edge evaluation at ell_0 agrees',marking,j)


print('The first four raw base coordinates are directly recovered from the rational edge formula at ell_0. The fifth exceptional chart uses the paper’s origin convention.')
