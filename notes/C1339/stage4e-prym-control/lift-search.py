#!/usr/bin/env python3
"""Exhaustive F23 search for split rational fibres along plane lines."""
import sympy as s
from probe import cubic
p=23
u,v,a,b,c=s.symbols('u v a b c')

def get(name,t,L):
 B=s.Matrix.hstack(*[s.Matrix(x) for x in L],s.eye(5)[:,0],s.eye(5)[:,1],s.eye(5)[:,2])
 f=s.Poly(cubic(t,B*s.Matrix([u,v,a,b,c])),u,v,a,b,c,modulus=p).as_expr()
 M=s.zeros(3)
 M[0,0]=f.coeff(u,2);M[1,1]=f.coeff(v,2)
 M[0,1]=M[1,0]=12*f.coeff(u,1).coeff(v,1)
 M[0,2]=M[2,0]=12*f.coeff(u,1).subs(v,0)
 M[1,2]=M[2,1]=12*f.coeff(v,1).subs(u,0)
 M[2,2]=f.subs({u:0,v:0})
 M=M.applyfunc(lambda x:s.Poly(x,a,b,c,modulus=p).as_expr())
 D=s.Poly(M.det(),a,b,c,modulus=p).as_expr()
 fm=s.lambdify((a,b,c),list(M),'math');fd=s.lambdify((a,b,c),D,'math')
 squares={x*x%p for x in range(p)}
 points=[(1,x,y) for x in range(p) for y in range(p)]+[(0,1,x) for x in range(p)]+[(0,0,1)]
 split=[]; nonsplit=[]
 for pt in points:
  if fd(*pt)%p: continue
  m=[x%p for x in fm(*pt)]
  minors=[(m[3*i+i]*m[3*j+j]-m[3*i+j]**2)%p for i in range(3) for j in range(i+1,3)]
  nonzero=[x for x in minors if x]
  assert nonzero
  (split if (-nonzero[0])%p in squares else nonsplit).append(pt)
 assert len(split)+len(nonsplit) <= p*p+p+1
 lines=points
 hits=[]
 for l in lines:
  good=[q for q in split if sum(x*y for x,y in zip(l,q))%p==0]
  if len(good)==5: hits.append((l,good))
 print(name,'base F23 quintic points',len(split)+len(nonsplit),'split',len(split),'nonsplit',len(nonsplit),'lines_all_five_split',len(hits))
 for l,pts in hits:
  print('line',l,'points',pts)
  for q in pts:
   m=[x%p for x in fm(*q)]
   for i,j in [(0,1),(0,2),(1,2)]:
    disc=(-(m[3*i+i]*m[3*j+j]-m[3*i+j]**2))%p
    if disc: break
   root=next(r for r in range(p) if r*r%p==disc)
   print('point',q,'minor',i,j,'discriminant',disc,'square_root',root)

get('z',18,[[1,0,21,6,13],[0,1,22,17,5]])
get('w',3,[[1,0,4,1,8],[0,1,11,18,17]])
