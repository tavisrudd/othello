import sys; sys.path.insert(0,'.')
from model import *
r=sp.sqrt(5)
P=(sp.eye(6)+S/r)/2; Pp=(sp.eye(6)-S/r)/2
B1=sp.Matrix.hstack(*P.columnspace()); B2=sp.Matrix.hstack(*Pp.columnspace())
C1=((B1.T*B1).inv()*B1.T*P).applyfunc(sp.radsimp); C2=((B2.T*B2).inv()*B2.T*Pp).applyfunc(sp.radsimp)
# L = span of v_i (x) v'_i (i=0..5) restricted to aug: image of e_i - e_5
cols=[]
for i in range(5):
    Mi=C1[:,i]*C2[:,i].T - C1[:,5]*C2[:,5].T
    cols.append(list(Mi))
Lm=sp.Matrix(cols)            # 5x9
print("dim L =",Lm.rank())
perp=Lm.nullspace()           # 4 vectors in 9-space (dual via standard pairing)
print("dim Lperp =",len(perp))
a=sp.symbols('a0:4')
X=sum((a[k]*perp[k] for k in range(4)),sp.zeros(9,1))
X=sp.Matrix(3,3,list(X))
minors=[sp.expand(sp.radsimp(X.extract([i,j],[k,l]).det())) for (i,j) in [(0,1),(0,2),(1,2)] for (k,l) in [(0,1),(0,2),(1,2)]]
Gb=sp.groebner(minors,*a,order='grevlex',extension=sp.sqrt(5))
# check each variable has a pure power leading term => only the zero solution
lts=[sp.Poly(g,*a).monoms()[0] for g in Gb.exprs]
pure=[ [m for m in lts if sum(1 for e in m if e)==1 and m[k]>0] for k in range(4)]
print("pure powers per variable present:",[bool(pp) for pp in pure])
