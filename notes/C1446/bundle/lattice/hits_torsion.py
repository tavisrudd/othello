# C1446: all 2-neighbours of the F1 fibration (class D1, frame A1+A3+E6+E7) orthogonal to a fixed A5 or E6,
# with frame roots E6+E6+A5; reports the index of the root lattice in its saturation (3 = a 3-torsion section).
# usage: uv run --with cypari2,networkx python hits_torsion.py > hits_torsion.out
import sys
from nslat import *
N,I,G,coords=build()
col=lambda l: pari.matrix(20,1,l)
dot=lambda a,b: int((a.mattranspose()*G*b)[0,0])
D1=sum((m*coords[c] for c,m in {('Th',1):1,('Th',2):2,('Th',3):3,('Th',4):2,('Th',5):1,'T':2,('Xi',0):1}.items()),0*coords['O'])
assert dot(D1,D1)==0
def split(D,fixed):
    row=D.mattranspose()*G; r=[int(row[0,j]) for j in range(20)]
    U=pari.matrix(1,20,r).mathnf(1)[1]
    S=pari.matrix(20,1,[int(U[i,19]) for i in range(20)])
    gg=sum(r[i]*int(S[i,0]) for i in range(20)); assert abs(gg)==1
    if gg==-1: S=-S
    S=S-(dot(S,S)//2)*D
    rows=r+[int((S.mattranspose()*G)[0,j]) for j in range(20)]
    Wb=pari.matrix(2,20,rows).matkerint()
    for f in fixed: rows+= [int((f.mattranspose()*G)[0,j]) for j in range(20)]
    Kb=pari.matrix(2+len(fixed),20,rows).matkerint()
    return S,Wb,Kb
def info(D):
    S,Wb,Kb=split(D,[]); GW=Wb.mattranspose()*G*Wb
    r=pari.qfminim(-GW,2); 
    if int(r[0])!=174: return None
    t=tname(rootsys(GW))
    if t not in ('A5+E6+E6','E6+E6+A5'): return None
    V=r[2]; snf=pari.matsnf(V)          # elementary divisors of the root vectors (18 x 87)
    el=[int(x) for x in snf if x!=0]
    idx=1
    for x in el: idx*=x
    return t,idx
for label,fixed in (('fix A5 Th1..5',[coords[('Th',i)] for i in range(1,6)]),('fix E7 part la1..5,7',[coords[('la',i)] for i in (1,2,3,4,5,7)])):
    S,Wb,Kb=split(D1,fixed); m=int(Kb.matsize()[1])
    GK=Kb.mattranspose()*G*Kb; GKl=[[int(GK[i,j]) for j in range(m)] for i in range(m)]
    res={}
    for bits in range(1,1<<m):
        idx=[i for i in range(m) if (bits>>i)&1]
        nn=sum(GKl[i][j] for i in idx for j in idx)
        if nn%4: continue
        w=Kb*pari.matrix(m,1,[(bits>>i)&1 for i in range(m)])
        D2=2*S+(-nn//4)*D1+w
        if int(pari.content(D2.mattranspose()*G))!=1: continue
        r=info(D2)
        if r: res.setdefault(r,[]).append([int(D2[i,0]) for i in range(20)])
    print(label,'rank of search space',m)
    for k,v in res.items(): print('   ',k,'count',len(v),'example',v[0])
    sys.stdout.flush()
