# build generator matrix of line records over F_q (prime q), reduce to message basis, emit for C enumeration
import itertools, sys, numpy as np
q,r=int(sys.argv[1]),int(sys.argv[2])
V=[v for v in itertools.product(range(q),repeat=r)]
def norm(v):
    for a in v:
        if a: 
            i=pow(a,-1,q); return tuple(i*x%q for x in v)
pts=sorted({norm(v) for v in V if any(v)}); idx={p:i for i,p in enumerate(pts)}
def lam(v):
    for a in v:
        if a: return a
lines=set()
for x,y in itertools.combinations(pts,2):
    lines.add(frozenset(norm(tuple((a*s+b*t)%q for a,b in zip(x,y))) for s in range(q) for t in range(q) if s or t))
lines=sorted(tuple(sorted(l)) for l in lines)
def ann(M): # basis of functionals vanishing on rows
    M=[list(m) for m in M]; piv=[];row=0
    for c in range(r):
        p=next((i for i in range(row,len(M)) if M[i][c]%q),None)
        if p is None: continue
        M[row],M[p]=M[p],M[row]; iv=pow(M[row][c],-1,q); M[row]=[iv*x%q for x in M[row]]
        for i in range(len(M)):
            if i!=row and M[i][c]: f=M[i][c]; M[i]=[(a-f*b)%q for a,b in zip(M[i],M[row])]
        piv.append(c);row+=1
    out=[]
    for f in [c for c in range(r) if c not in piv]:
        v=[0]*r; v[f]=1
        for i,c in enumerate(piv): v[c]=-M[i][f]%q
        out.append(v)
    return out
# heights h in V (r coords per pt); records linear; point-direction is automatically killed? h(x)->h+cx changes nothing mod L
U=len(pts);B=len(lines); cols=[]
for l in lines:
    x,y=l[0],l[1]; A=ann([x,y])
    for c in range(1,q):
        z=tuple((a+c*b)%q for a,b in zip(x,y)); L=lam(z); zc=norm(z)
        for f in A:
            col=np.zeros(U*r,int)
            for k in range(r):
                col[idx[zc]*r+k]+=L*f[k]; col[idx[x]*r+k]-=f[k]; col[idx[y]*r+k]-=c*f[k]
            cols.append(col%q)
G=np.array(cols).T%q
# row reduce
M=G.copy();row=0;rows=[]
for c in range(M.shape[1]):
    p=next((i for i in range(row,len(M)) if M[i,c]),None)
    if p is None: continue
    M[[row,p]]=M[[p,row]]; M[row]=M[row]*pow(int(M[row,c]),-1,q)%q
    for i in range(len(M)):
        if i!=row and M[i,c]: M[i]=(M[i]-M[i,c]*M[row])%q
    row+=1
M=M[:row]; s=(q-1)*(r-2); J=(q**(r-1)-1)//(q-1)
print(f'// q={q} r={r} U={U} B={B} dim={row} claimed dim={U*(r-1)-(r*r-1)} D={J-1}',file=sys.stderr)
# pack: for q=2: s bits per line ; for q=3 2 bitplanes
print(row,B,s)
for m in M: print(' '.join(map(str,m)))
