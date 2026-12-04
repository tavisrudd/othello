#!/usr/bin/env python3
"""Lift the two irreducible closed intersections of a plane line."""
import itertools
import warnings
import sympy as s
from sympy.utilities.exceptions import SymPyDeprecationWarning
warnings.filterwarnings("ignore", category=SymPyDeprecationWarning)
from probe import cubic
p=23
u,v,a,b,c=s.symbols('u v a b c'); t=a
B=s.Matrix.hstack(s.Matrix([1,0,4,1,8]),s.Matrix([0,1,11,18,17]),s.eye(5)[:,0],s.eye(5)[:,1],s.eye(5)[:,2])
f=s.Poly(cubic(3,B*s.Matrix([u,v,a,b,c])),u,v,a,b,c,modulus=p).as_expr()
M=s.zeros(3)
M[0,0]=f.coeff(u,2);M[1,1]=f.coeff(v,2);M[0,1]=M[1,0]=12*f.coeff(u,1).coeff(v,1)
M[0,2]=M[2,0]=12*f.coeff(u,1).subs(v,0);M[1,2]=M[2,1]=12*f.coeff(v,1).subs(u,0);M[2,2]=f.subs({u:0,v:0})
M=M.applyfunc(lambda x:s.Poly(x.subs({b:0,c:1}),t,modulus=p))
det=s.det(s.Matrix(3,3,lambda i,j:M[i,j].as_expr()))
F=s.Poly(det,t,modulus=p)
assert F.eval(13)%p != 0
print("line crossing discriminant value",F.eval(13)%p)
fac=s.factor_list(F)[1]

def power(base,n,mod):
 r=s.Poly(1,t,modulus=p)
 while n:
  if n%2:r=(r*base).rem(mod)
  base=(base*base).rem(mod); n//=2
 return r
for g,e in fac:
 minors=[-(M[i,i]*M[j,j]-M[i,j]*M[i,j]) for i in range(3) for j in range(i+1,3)]
 for d in minors:
  d=d.rem(g)
  if not d.is_zero: break
 c=power(d,(p**g.degree()-1)//2,g)
 assert c.as_expr() == 1
 for coefficients in itertools.product(range(p),repeat=g.degree()):
  candidate=s.Poly(sum(coefficients[i]*t**i for i in range(g.degree())),t,modulus=p)
  if ((candidate*candidate-d).rem(g)).is_zero: break
 else: raise AssertionError('square root not found')
 print('factor',g.as_expr(),'degree',g.degree(),'discriminant',d.as_expr(),'square_root',candidate.as_expr())
