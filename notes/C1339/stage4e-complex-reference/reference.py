#!/usr/bin/env python3
"""Use covered root-curve charts to locate the invariant orbit reference."""
import probe as P
from collections import deque
from pathlib import Path
import numpy as np
import sympy as sp
C=P.C; D=P.D

def require(x, reason):
 if abs(x)<1e-9: raise ArithmeticError(reason)
D.require=staticmethod(require)
# Each ordered pair gets an A5 chart, conjugated into Paper B label order.
swap=[0,1,2,3,5,4];charts={}
for g in sorted(P.group):
 u=tuple(swap[g[swap[k]]] for k in range(6))
 charts[u[4],u[5]]=u
assert len(charts)==30
mark=C._CHART['K'].unit if P.source=='z' else C._CHART['K'].convert(27)/C._CHART['K'].unit
t=C._CHART['K'].convert(6)/(mark-C._CHART['K'].one)
tau=3*C.TAU if P.source=='z' else C.TAU

def paper_to_coords(row):
 return [(row[0]+row[1])/2,(row[2]+row[3])/2,(row[0]-row[1])/2,(row[2]-row[3])/2,(row[4]-row[5])/2]

def covered(line):
 # input in Paper B order
 rr=tuple(tuple(D(x) for x in paper_to_coords(row)) for row in line)
 def logedge(i,j):
  x,y=C._CHART['elliptic_edge'](rr,t,mark,charts[i,j],'special')
  if P.source=='z': return C.zlog(x.value,y.value)
  from surface_sampler import _scale
  return C.elliptic_log(*_scale((x.value,y.value)))
 known={5:0j}; edges=[]
 while len(known)<6:
  changed=False
  for i in range(5):
   if i in known:continue
   for j in list(known):
    try: q=logedge(i,j)
    except (ArithmeticError,ValueError,ZeroDivisionError,OverflowError):continue
    known[i]=known[j]+q;edges.append((i,j));changed=True;break
  if not changed: raise ArithmeticError(f'uncovered labels {set(range(6))-known.keys()}')
 raw=np.array([known[i] for i in range(6)])
 # Verify every usable edge, up to its elliptic periods.
 error=0.; num=0
 for i,j in charts:
  try:e=logedge(i,j)-(raw[i]-raw[j])
  except (ArithmeticError,ValueError,ZeroDivisionError,OverflowError):continue
  y=e.imag/tau.imag;x=e.real-tau.real*y
  error=max(error,abs(y-round(y)),abs(x-round(x)));num+=1
 if error>1e-6: raise ArithmeticError(f'edge relation error {error}')
 return raw[C.ORDER[:5]]-raw[C.ORDER[5]],edges,num,error

rng=np.random.default_rng(133904); s=P.s
if P.source=='z':
 f=rng.standard_normal(3)+1j*rng.standard_normal(3);base=f[:2]/f[2]
 roots,grad=C.graph_lines(base,s);k=rng.integers(len(roots));graph=roots[k]
else:
 _,base,graph,grad=C._draw_graph(C.W_MARKING,rng,False)
first=np.array([1,0,base[0],graph[0],graph[2]],complex);second=np.array([0,1,base[1],graph[1],graph[3]],complex)
def to_paper(row):
 a,b,x,y,w=row
 return np.array([a+x,a-x,b+y,b-y,-a-b+w,-a-b-w])
ref=np.stack([to_paper(first),to_paper(second)])
refstar,_,_,_=covered(ref)
z,T,reps=C.data(1 if P.source=='z' else 2,P.source);a,b=C.char_at_origin(z)
values=[]
for kind,collection in [('orbit',list(P.orbit.values())),('v4',P.v4)]:
 for j,L in enumerate(collection):
  L=L[:,[0,1,2,3,5,4]]
  try:
   star,edges,count,error=covered(L)
   point,res,gap=C.one_lift(z,T,reps,a,b,star-refstar)
  except Exception as exc:
   print(kind,j,'FAIL',str(exc),flush=True);continue
  values.append((kind,point))
  print(kind,j,'edges',edges,'checked',count,'edge_error',error,'theta',res,'next',gap,flush=True)
if sum(k=='orbit' for k,_ in values)==10 and sum(k=='v4' for k,_ in values)==3:
 v=sum((pt for kind,pt in values if kind=='orbit'),np.zeros(5,complex))-3*sum((pt for kind,pt in values if kind=='v4'),np.zeros(5,complex))
 x,y=C.group_coords(z,v);print('reference lift of eta-ref reduced',x,y)
 fitted=np.load(Path(__file__).resolve().parent.parent/'stage4e-complex'/(P.source+'-points.npz'))
 assert np.max(abs(fitted['Z']-z))<1e-10
 shift=v+fitted['points'][0]
 x,y=C.group_coords(z,shift)
 print('eta relative fitted center x',x,'y',y)
 err=max(abs(3*x-np.rint(3*x)).max(),abs(3*y-np.rint(3*y)).max())
 assert err < 1e-7
 if P.source=='z':
  assert np.array_equal(np.rint(3*x).astype(int),[-1,-1,0,-1,0])
  assert np.array_equal(np.rint(3*y).astype(int),[0,-1,-1,-1,-1])
 else:
  assert np.max(abs(x)) < 1e-7 and np.max(abs(y)) < 1e-7
 print('three-torsion error',err)
