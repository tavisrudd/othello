# C1446: p-neighbours (p odd prime) of the frame W of the u-fibration, up to the Weyl group of its root lattice.
# usage: uv run --with cypari2,networkx python nbrp.py 3 > nbr3.out
import sys, itertools, collections
from nslat import *
p=int(sys.argv[1])
N,I,G,coords=build()
comps=[[('Th',i) for i in range(1,6)],[('Ph',i) for i in range(1,4)],[('la',i) for i in range(1,8)],[('Xi',1),('Xi',2)],[('Ps',1)]]
flat=[c for cc in comps for c in cc]
R=pari.matconcat([coords[c] for c in flat])           # 20 x 18
F=sum((coords[('Th',i)] for i in range(1,6)),coords[('Th',0)])
g=coords['T']-coords['O']-2*F
GR=R.mattranspose()*G*R
GRl=[[int(GR[i,j]) for j in range(18)] for i in range(18)]
# W basis in R-coordinates (rational): R + Z g
gR=(GR**-1)*(R.mattranspose()*G*g)                     # coordinates of g in R basis (denominator 2)
M=pari.matconcat([pari.matid(18)*2, gR*2]); H=M.mathnf()   # W basis, scaled by 2, in R coords
GW=H.mattranspose()*GR*H/4
assert abs(int(GW.matdet()))==72
Hinv=(H/2)**-1
def orbits(idx):
    n=len(idx); sub=[[GRl[i][j] for j in idx] for i in idx]
    seen={}; reps=[]
    for e in itertools.product(range(p),repeat=n):
        if e in seen: continue
        reps.append(e); stack=[e]; seen[e]=1
        while stack:
            v=stack.pop()
            for j in range(n):
                c=sum(v[i]*sub[i][j] for i in range(n))      # (v . r_j), r_j^2=-2: s_j(v)=v+(v.r_j) r_j
                u=list(v); u[j]=(u[j]+c)%p; u=tuple(u)
                if u not in seen: seen[u]=1; stack.append(u)
    return reps
pos=0; reps=[]
for cc in comps:
    idx=list(range(pos,pos+len(cc))); pos+=len(cc); reps.append(orbits(idx))
print('orbit reps per component',[len(r) for r in reps])
res=collections.defaultdict(list)
for tup in itertools.product(*reps):
    e=[x for t in tup for x in t]
    if not any(e): continue
    nn=sum(e[i]*GRl[i][j]*e[j] for i in range(18) for j in range(18))
    if nn%(2*p): continue
    k=-nn//p//2
    # in W coordinates
    ew=Hinv*pari.matrix(18,1,e)       # integer coords of w in W basis (w in R subset W)
    ewl=[int(ew[i,0]) for i in range(18)]
    gw=GW*ew; gl=[int(gw[i,0])%p for i in range(18)]
    gens=[]
    if any(gl):
        i0=next(i for i in range(18) if gl[i]); inv=pow(gl[i0],-1,p)
        for j in range(18):
            v=[0]*18
            if j==i0: v[i0]=p*p
            else: v[j]=p; v[i0]=(-gl[j]*inv%p)*p
            gens.append(v)
        x1=[0]*18; x1[i0]=((-k)*inv%p)*p
        gens.append([x1[i]-ewl[i] for i in range(18)])
    else:
        if k%p: continue
        for j in range(18):
            v=[0]*18; v[j]=p; gens.append(v)
        gens.append([-ewl[i] for i in range(18)])
    Mm=pari.matrix(18,19,[gens[c][r] for r in range(18) for c in range(19)])
    Hn=Mm.mathnf()
    Gn=Hn.mattranspose()*GW*Hn/(p*p)
    if abs(int(Gn.matdet()))!=72:
        res["(no section: det %s)"%Gn.matdet()].append(e); continue
    t=tname(rootsys(Gn))
    res[t].append(e)
for t,v in sorted(res.items()): print(t,len(v),v[0])
