# C1446: the two-step chain F_u -> D1 (III*,IV*,I4,I2 type) -> DT (IV*,IV*,I6) found by bfs_fixed.py A5; nef reduction
# against the known (-2)-curves and intersection data.  usage: uv run --with cypari2,networkx python chain_info.py
from nslat import *
N,I,G,coords=build()
col=lambda l: pari.matrix(20,1,l)
dot=lambda a,b: int((a.mattranspose()*G*b)[0,0])
F=sum((coords[('Th',i)] for i in range(1,6)),coords[('Th',0)])
D1=col([5,4,5,4,5,4,0,0,0,1,0,0,0,0,0,0,0,0,2,2])
DT=col([32,25,32,25,32,25,0,-1,-1,5,1,1,0,0,1,0,0,0,14,15])
def nef(D):
    D=D; steps=0
    while True:
        bad=[c for c in N if dot(D,coords[c])<0]
        if not bad: return D,steps
        c=bad[0]; D=D+dot(D,coords[c])*coords[c]; steps+=1
        if steps>10000: raise RuntimeError
def show(name,D):
    print(name,'D^2',dot(D,D),'D.F',dot(D,F),'nonzero:',' '.join('%s%s:%d'%(c[0],c[1],dot(D,coords[c])) if isinstance(c,tuple) else '%s:%d'%(c,dot(D,coords[c])) for c in N if dot(D,coords[c])))
D1n,s1=nef(D1); show('D1 (nef vs known curves, %d reflections)'%s1,D1n)
DTn,s2=nef(DT); show('DT (nef vs known curves, %d reflections)'%s2,DTn)
print('DT.D1 =',dot(DT,D1),' DTnef.D1nef =',dot(DTn,D1n))
# --- consistent reduction: apply the reflections that make D1 nef to DT as well, then reduce DT by vertical curves of the D1 fibration
def nef_pair(D,E):
    while True:
        bad=[c for c in N if dot(D,coords[c])<0]
        if not bad: return D,E
        c=coords[bad[0]]; D,E=D+dot(D,c)*c, E+dot(E,c)*c
D1n,DT1=nef_pair(D1,DT)
C=dict(coords)
la=lambda i: coords[('la',i)]
C['M1']=D1n-(la(0)+2*la(1)+3*la(2)+4*la(3)+3*la(4)+2*la(5)+2*la(7))
C['M2']=D1n-(coords[('Ph',1)]+coords[('Ph',0)]+coords[('Ph',3)])
C['M3']=D1n-coords[('Ps',1)]
for k in ('M1','M2','M3'): assert dot(C[k],C[k])==-2
vert=[k for k in C if dot(C[k],D1n)==0]
E=DT1; n=0
while True:
    bad=[k for k in vert if dot(E,C[k])<0]
    if not bad: break
    E=E+dot(E,C[bad[0]])*C[bad[0]]; n+=1
print('vertical curves of D1-fibration:',len(vert),' reflections used',n)
print('DT in D1-fibration: DT.D1 =',dot(E,D1n),' nonzero intersections:',' '.join('%s:%d'%(''.join(map(str,k)) if isinstance(k,tuple) else k,dot(E,C[k])) for k in C if dot(E,C[k])))
print('new curves vs old: M1.O,M2.O,M3.O =',dot(C['M1'],C['O']),dot(C['M2'],C['O']),dot(C['M3'],C['O']),' M.Xi1:',[dot(C[k],C[('Xi',1)]) for k in ('M1','M2','M3')],' M.Xi2:',[dot(C[k],C[('Xi',2)]) for k in ('M1','M2','M3')])
