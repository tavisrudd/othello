# C1446: breadth-first search over 2-neighbour fibrations of Y keeping a fixed root sublattice orthogonal,
# looking for a frame with root system E6+E6+A5 (the Gamma_0(3)+ fibration IV*,IV*,I6 with 3-torsion).
# usage: uv run --with cypari2,networkx python bfs_fixed.py A5|E6 [maxstates] > bfs_fixed_<mode>.out   (single process)
import sys, collections
from nslat import *
mode=sys.argv[1]; maxstates=int(sys.argv[2]) if len(sys.argv)>2 else 40
N,I,G,coords=build()
def col(l): return pari.matrix(20,1,l)
def dot(a,b): return int((a.mattranspose()*G*b)[0,0])
F=sum((coords[('Th',i)] for i in range(1,6)),coords[('Th',0)])
if mode=='A5':
    fixed=[coords[('Th',i)] for i in range(1,6)]; D0=F
else:
    fixed=[coords[c] for c in [('Th',1),('Th',2),('Th',3),('Th',4),('Th',5),'T']]
    mult={('la',7):3,('la',3):6,('la',4):4,('la',5):2,('la',2):5,('la',1):4,('la',0):3,'O':2,('Ph',0):1}
    D0=sum((m*coords[c] for c,m in mult.items()), 0*F)
assert dot(D0,D0)==0 and all(dot(D0,f)==0 for f in fixed)
def split(D):
    row=D.mattranspose()*G; r=[int(row[0,j]) for j in range(20)]
    U=pari.matrix(1,20,r).mathnf(1)[1]
    S=pari.matrix(20,1,[int(U[i,19]) for i in range(20)])
    gg=sum(r[i]*int(S[i,0]) for i in range(20)); assert abs(gg)==1
    if gg==-1: S=-S
    S=S-(dot(S,S)//2)*D
    rows=r+[int((S.mattranspose()*G)[0,j]) for j in range(20)]
    Wb=pari.matrix(2,20,rows).matkerint()
    for f in fixed: rows+= [int((f.mattranspose()*G)[0,j]) for j in range(20)]
    Kb=pari.matrix(2+len(fixed),20,rows).matkerint()        # sublattice orthogonal to D,S,fixed
    return S,Wb,Kb
def frame_type(D):
    S,Wb,Kb=split(D); GW=Wb.mattranspose()*G*Wb
    return tname(rootsys(GW))
seen={}; queue=[(D0,0,None)]; t0=frame_type(D0); seen[t0]=(None,None); print('start',t0); sys.stdout.flush()
states=0; hit=None
while queue and states<maxstates and hit is None:
    D,depth,_=queue.pop(0); states+=1
    S,Wb,Kb=split(D); m=int(Kb.matsize()[1])
    GK=Kb.mattranspose()*G*Kb; GKl=[[int(GK[i,j]) for j in range(m)] for i in range(m)]
    tD=[k for k,v in seen.items() if v[1]==[int(D[i,0]) for i in range(20)]]; tD=tD[0] if tD else frame_type(D); new=0
    cnts=set()
    for bits in range(1,1<<m):
        idx=[i for i in range(m) if (bits>>i)&1]
        nn=sum(GKl[i][j] for i in idx for j in idx)
        if nn%4: continue
        w=Kb*pari.matrix(m,1,[(bits>>i)&1 for i in range(m)])
        D2=2*S+(-nn//4)*D+w
        # must admit a section: D2.NS = Z
        row=D2.mattranspose()*G
        if int(pari.content(row))!=1: continue
        try: t=frame_type(D2)
        except Exception: continue
        if t in ("A5+E6+E6","E6+E6+A5"):
            S2,Wb2,Kb2=split(D2); V=pari.qfminim(-(Wb2.mattranspose()*G*Wb2),2)[2]
            ix=1
            for xx in pari.matsnf(V):
                if xx!=0: ix*=int(xx)
            t="A5+E6+E6#sat%d"%ix
        if t not in seen:
            seen[t]=(tD,[int(D2[i,0]) for i in range(20)]); queue.append((D2,depth+1,tD)); new+=1
            if t=="A5+E6+E6#sat3": hit=(t,D2); break
    print('state',states,'depth',depth,tD,'new',new,'queue',len(queue)); sys.stdout.flush()
if hit:
    t,D2=hit; chain=[]; cur=t
    while cur is not None:
        par,vec=seen[cur]; chain.append((cur,vec)); cur=par
    print('HIT. chain (target first):')
    for c,vec in chain: print('  ',c,vec)
    print('target.F_u =',dot(D2,F))
    print('target in curve coordinates: intersection numbers with the listed curves:')
    print('  ',[(str(c),dot(D2,coords[c])) for c in N if dot(D2,coords[c])!=0])
else: print('no hit; types seen',len(seen))
