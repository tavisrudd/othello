#!/usr/bin/env python3
"""Check whether orbit-reference lines lie in the existing five star charts."""
import sys
import os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'stage4e-complex'))
import centered as C
import numpy as np
import sympy as sp
from itertools import product
from surface_sampler import _Differential as D

# Section README order infinity,0,1,4,3,2.
labels=[5,0,1,4,3,2]
group=set()
for a,b,c,d in product(range(5),repeat=4):
 if (a*d-b*c)%5!=1:continue
 perm=[]
 for q in labels:
  x,y=(1,0) if q==5 else (q,1);u=(a*x+b*y)%5;v=(c*x+d*y)%5
  perm.append(labels.index(u*pow(v,3,5)%5 if v else 5))
 group.add(tuple(perm))
assert len(group)==60

def move(rows,g):
 out=np.zeros_like(rows,dtype=complex)
 for i,j in enumerate(g):out[:,j]=rows[:,i]
 return out

def key(rows):
 _,_,v=np.linalg.svd(rows);q=v[:2].conj().T
 return tuple(np.round((q@q.conj().T).flatten(),8))

source=os.environ.get('REF_SOURCE','z')
s=complex(np.sqrt(-11+0j) if source=='z' else C.W_MARKING)
roots=np.roots([s-1,-6,6,s+1])
c=min(roots,key=lambda v:abs(v-complex(-1.104576092503136,-1.760553521734774))) if source=='z' else min(roots,key=lambda v:(v.real,v.imag))
rows=np.array([[2,-1,-1,-c,2*c,-c],[0,1,-1,-c,0,c]],complex)
orbit={key(move(rows,g)):move(rows,g) for g in group}
assert len(orbit)==10
print('marking',s,'c root',c,'cubic residual',abs((s-1)*c**3-6*c**2+6*c+s+1))
print('orbit size',len(orbit))
# Conjugate permutation actions on Q^6 and extract three nontrivial characters.
id=tuple(range(6))
def compose(x,y):return tuple(x[y[i]] for i in range(6))
invol=[g for g in group if g!=id and compose(g,g)==id]
g,h=next((g,h) for g in invol for h in invol if g!=h and compose(g,h)==compose(h,g))
def matrix(g):
 M=sp.zeros(6)
 for i,j in enumerate(g):M[j,i]=1
 return M
G,H=matrix(g),matrix(h); eig=[]
for x,y in [(-1,1),(1,-1),(-1,-1)]:
 mat=(G-x*sp.eye(6)).col_join(H-y*sp.eye(6)).col_join(sp.ones(1,6))
 ns=mat.nullspace();assert len(ns)==1;eig.append(ns[0])
v4=[np.array(sp.Matrix.hstack(eig[i],eig[j]).T,dtype=complex) for i,j in [(0,1),(0,2),(1,2)]]
print('V4 lines',len(v4))
# Swap final coordinates to Paper B order.
def coords(row):
 row=row[[0,1,2,3,5,4]]
 return [(row[0]+row[1])/2,(row[2]+row[3])/2,(row[0]-row[1])/2,(row[2]-row[3])/2,(row[4]-row[5])/2]
mark=C._CHART['K'].unit;t=C._CHART['K'].convert(6)/(mark-C._CHART['K'].one)
for kind,collection in [('orbit',list(orbit.values())),('v4',v4)]:
 for j,L in enumerate(collection):
  r=tuple(tuple(D(x) for x in coords(row)) for row in L)
  good=[];fail=[]
  for i,perm in enumerate(C._CHART['PERMUTATIONS']):
   try:
    x,y=C._CHART['elliptic_edge'](r,t,mark,perm,'special line'); x,y=x.value,y.value
    if not(np.isfinite(x) and np.isfinite(y)):raise ValueError('nonfinite')
    good.append(i)
   except Exception as exc:fail.append((i,type(exc).__name__))
  print(kind,j,'good',good,'failed',fail,flush=True)
