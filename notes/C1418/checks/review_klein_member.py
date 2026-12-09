# Is Klein's cubic a member of the A5-invariant pencil? Compare affine point counts over F_p (p split in Q(sqrt -11)).
import itertools, sys, numpy as np
INF=5
chi={0:0,1:1,4:1,2:-1,3:-1}
S=[[0]*6 for _ in range(6)]
for i in range(6):
    for j in range(6):
        if i!=j: S[i][j]=1 if INF in (i,j) else chi[(i-j)%5]
TR=list(itertools.combinations(range(6),3))
sig=[S[a][b]*S[b][c]*S[c][a] for a,b,c in TR]
for p in [int(a) for a in sys.argv[1:]]:
    r=np.arange(p,dtype=np.int64)
    g=list(np.meshgrid(r,r,r,r,indexing='ij'))
    hist=np.zeros((p,p),dtype=np.int64); kl=0
    for y0 in range(p):
        x=[np.full_like(g[0],y0)]+g; x6=(-sum(x))%p; xs=x+[x6]
        s=sum(v*v%p*v for v in xs)%p
        c=sum(sg*(xs[a]*xs[b]%p)*xs[c] for sg,(a,b,c) in zip(sig,TR))%p
        np.add.at(hist,(s.ravel(),c.ravel()),1)
        k=sum(x[i]*x[i]%p*x[(i+1)%5] for i in range(5))%p
        kl+=int((k==0).sum())
    cnt={t:int(sum(hist[(-t*b)%p,b] for b in range(p))) for t in range(p)}
    cnt['inf']=int(hist[:,0].sum())
    match=[t for t in cnt if cnt[t]==kl]
    print(f"p={p} Klein affine count={kl}; pencil members s+t*c with equal count: t={match}; t^2={sorted(set(t*t%p for t in match if t!='inf'))}")
