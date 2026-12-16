import numpy as np, math
N=2**20;Q=2**28
i=np.arange(N);x=(2*i+1-N)/N;v=((73*i+19)%257<np.where(i<N//2,9,27)).astype(float)
us=np.linspace(-.5,.5,41)
A=np.array([(v*np.exp(u*x)).sum()/np.exp(u*x).sum() for u in us])
# answer-only integer algorithm
rd=lambda n,d: (2*n+d)//(2*d)
X=((2*i+1-N)*(Q//N)).astype(np.int64); P=np.full(N,Q,np.int64); S0=[N*Q];S1=[int(v.sum())*Q]
for k in range(1,8):
    P=(P*X+Q//2)>>28; S0.append(int(P.sum()));S1.append(int(P[v>0].sum()))
c0=[rd(S0[k],N*math.factorial(k)) for k in range(8)];c1=[rd(S1[k],N*math.factorial(k)) for k in range(8)]
def ev(c,U):
    r=c[7]
    for k in range(6,-1,-1): r=c[k]+rd(r*U,Q)
    return r
e=max(abs(rd(ev(c1,round(u*Q))*Q,ev(c0,round(u*Q)))/Q-a) for u,a in zip(us,A)); print('answer-only err',e,'claimed<1e-6')
# retained records by Caratheodory on ratio columns
for deg in (7,6):
    T=np.polynomial.chebyshev.chebvander(x,deg)  # ratio columns: for d=1: sum_i rho_i (v_i-v_j) f(x_i+x_j); f=monomials in (x_i+x_j)
    m0=[ (x**k).mean() for k in range(deg+1)]; m1=[(v*x**k).mean() for k in range(deg+1)]
    col=np.zeros((N,deg+2)); col[:,0]=1
    for al in range(deg+1):
        s=0
        for b in range(al+1): s=s+math.comb(al,b)*(m1[b]-v*m0[b])*x**(al-b)
        col[:,al+1]=s/2**al
    w=np.full(N,1/N); keep=np.arange(N); K=deg+2
    # block reduction
    while len(keep)>K:
        G=min(len(keep),2*K) if len(keep)<4*K else 2*K; n=len(keep)//G*G
        B=keep[:n].reshape(G,-1) if len(keep)>=G else keep[:,None]
        W=w[:n].reshape(G,-1); out=[];ow=[]
        M=np.einsum('gb,gbk->gk',W,col[B]); tot=W.sum(1)
        a=M/tot[:,None]; act=list(range(G)); lw=tot.copy()
        while len(act)>K:
            _,_,vt=np.linalg.svd(a[act].T); z=vt[-1]
            if z.max()<=0: z=-z
            r=np.where(z>1e-15,lw[act]/np.where(z>1e-15,z,1),np.inf); j=r.argmin(); lw[act]-=r[j]*z; lw[act[j]]=0; act.pop(j)
        act=np.array(act); scale=lw[act]/tot[act]
        keep=np.r_[B[act].ravel(),keep[n:]]; w=np.r_[(W[act]*scale[:,None]).ravel(),w[n:]]
        ok=w>0; keep=keep[ok];w=w[ok]
        if len(keep)<=2*K and G>=len(keep) and len(keep)<=K: break
    wr=np.round(w/w.sum()*Q)/Q
    err=max(abs((wr*v[keep]*np.exp(u*x[keep])).sum()/(wr*np.exp(u*x[keep])).sum()-a) for u,a in zip(us,A))
    print('deg',deg,'records',len(keep),'err',err)
