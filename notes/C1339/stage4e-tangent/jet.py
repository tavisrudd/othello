#!/usr/bin/env python3
"""Principal theta jets from exact local Miller expansions in characteristic 31."""
import sys
from itertools import combinations,product
from pathlib import Path
import descent_reference as d
import sympy as s
F=d.FIELD; Z=F.zero(); O=F.one(); P=d.P

def mul(a,b):
 return [sum((a[j]*b[i-j] for j in range(i+1)),Z) for i in range(4)]

def elliptic_jet(curve,T,n,c):
 if T is None: return [Z]*4
 def g(A,B):
  if A is None:return [O,Z,Z,Z],B
  if B is None:return [O,Z,Z,Z],A
  x,y=A; xx,yy=B
  if x==xx and y+yy==0:
   return [O,Z,-x*c*c,Z],None
  slope=(3*x*x+curve.a)/(2*y) if x==xx else (yy-y)/(xx-x)
  R=curve.add(A,B); r=R[0]
  # (t*g)(ct) with t denoting the elliptic local parameter.
  return [-O,-slope*c,-r*c*c,(-slope*r-y+slope*x)*c**3],R
 current=T; val=[O,Z,Z,Z]
 for bit in bin(n)[3:]:
  h,current=g(current,current);val=mul(mul(val,val),h)
  if bit=='1':
   h,current=g(current,T);val=mul(val,h)
 assert current is None
 return val

def setup(mark,point,sheet):
 root,axis,phi=d.elliptic_data(mark);curves=[root]*4+[axis]
 a,b=d.torsion_basis(root); er=d.powers8(root,a,b); ea=d.powers8(axis,phi(a),phi(root.mul(3,b))); table=[er]*4+[ea]
 maps=[]
 for entries in table:
  inv={d.point_key(pt):ix for ix,pt in entries.items()}
  maps.append({ix:inv[d.point_key(d.field_frobenius(pt))] for ix,pt in entries.items()})
 def frob(k):
  pairs=[maps[i][k[i],k[i+5]] for i in range(5)]
  return tuple(x for x,y in pairs)+tuple(y for x,y in pairs)
 def decode(k):return tuple(table[i][k[i],k[i+5]] for i in range(5))
 def translate(pt,k):return tuple(c.add(x,y) for c,x,y in zip(curves,pt,decode(k)))
 basis,orders,coords=d.kernel(sheet)
 cob={d.add_vector(frob(k),d.scale_vector(-P,k)):k for k in coords}
 assert len(cob)==4096
 point=tuple(tuple(F(v) for v in pt) for pt in point)
 norm=d.check_splitting(curves,point,basis,orders,coords,cob,frob,decode,translate,'z',sheet)
 return curves,table,norm,frob

def jet(ctx,cs):
 curves,table,norm,frob=ctx;used=set(norm);labels=[]
 while used:
  k=min(used); orbit={k}; im=frob(k)
  while im!=k: orbit.add(im);im=frob(im)
  used.difference_update(orbit);labels.append((k,F(len(orbit))/12*norm[k]))
 cache=[]
 for i in range(5):
  C=curves[i];c=F(cs[i]);degree=[4,4,4,8,8][i]; entries={}
  for idx in {(k[i],k[i+5]) for k,_ in labels}:
   T=table[i][idx]
   if T is None:
    base=[Z]*4; xjet=[Z]*4; yjet=[Z]*4
    if degree==4: xjet[2]=c*c; yjet[1]=-c
   else:
    base=elliptic_jet(C,C.neg(T),degree,c)
    x,y=T
    # Translation by the local parameter has invariant differential dt + O(t^4).
    xt=[x,2*y*c,(3*x*x+C.a)*c*c,4*x*y*c**3]
    yt=[y,(3*x*x+C.a)*c,6*x*y*c*c,(4*y*y+6*x**3+2*C.a*x)*c**3]
    xjet=mul(base,xt);yjet=mul(base,yt)
   entries[idx]=(base,xjet,yjet)
  cache.append(entries)
 totals=[[Z]*4 for _ in range(11)]
 for k,weight in labels:
  factors=[cache[i][k[i],k[i+5]] for i in range(5)]
  for slot in range(11):
   v=[O,Z,Z,Z]
   for i in range(5):
    which=1 if slot==i+1 else 2 if slot==i+6 else 0
    v=mul(v,factors[i][which])
   for j in range(4):totals[slot][j]+=weight*v[j]
 return [[int(x.trace())%P for x in row] for row in totals]

def q_to_c(q):
 W=s.Matrix([[1,0,1,1,1],[-1,0,1,1,1],[0,1,1,-1,1],[0,-1,1,-1,1],[0,0,2,0,0]])
 return [int(v)%P for v in ((2*W*s.diag(1,1,1,1,3)).inv_mod(P)*s.Matrix(q))]

# Standard order (infinity,0,1,2,3,4); generators z -> z+1 and -1/z.
a=[0,2,3,4,5,1]; b=[1,0,5,3,4,2]
orb={tuple(sorted((0,1,2)))};pending=list(orb)
while pending:
 t=pending.pop()
 for g in [a,b]:
  v=tuple(sorted(g[i] for i in t))
  if v not in orb:orb.add(v);pending.append(v)
assert len(orb)==10

def cubic(q,mark):
 v=list(q)+[0]; mean=sum(v)*pow(6,-1,P)%P
 v=[(x-mean)%P for x in v]
 t=6*pow((mark-1)%P,-1,P)%P
 return (sum(x**3 for x in v)+t*sum(v[i]*v[j]*v[k] for i,j,k in orb))%P

if __name__=='__main__':
 cases=[('z',12,[(29,17),(18,2),(29,17),(1,10),(5,13)]),
        ('w',10,[(19,26),(26,11),(19,26),(21,16),(7,14)])]
 for name,mark,reference in cases:
  qs=[]
  for q in product(range(1,7),repeat=5):
   c=q_to_c(q)
   if all(c) and cubic(q,mark)==0 and cubic(q,-mark)!=0 and not any(cubic(r,mark)==0 for r in qs): qs.append(q)
   if all(c) and cubic(q,-mark)==0 and cubic(q,mark)!=0 and not any(cubic(r,-mark)==0 for r in qs): qs.append(q)
   if len(qs)==2:break
  assert len(qs)==2
  print(name,'directions',[(q,cubic(q,mark),cubic(q,-mark),q_to_c(q)) for q in qs],flush=True)
  for sheet in (1,2):
   context=setup(mark,reference,sheet)
   for q in qs:print(name,'sheet',sheet,'q',q,'jet',jet(context,q_to_c(q)),flush=True)
