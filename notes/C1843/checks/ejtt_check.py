import numpy as np, itertools
rng=np.random.default_rng(7); N=200000
def unit(l): l=l-l.mean(1,keepdims=True); return l/np.linalg.norm(l,axis=1)[:,None]
def herm(n,b):
    if b==0: return rng.normal(size=(N,n))
    A=rng.normal(size=(N,n,n))
    if b==2: A=A+1j*rng.normal(size=(N,n,n))
    return np.linalg.eigvalsh((A+np.conj(np.swapaxes(A,1,2)))/2)
print('n=3: cubic/max, predicted E x^2=1/(b+2), E x^4=3/((b+2)(b+4))')
for b in (0,1,2):
    x=6**.5*(unit(herm(3,b))**3).sum(1)
    print(b,round((x**2).mean(),4),round(1/(b+2),4),round((x**4).mean(),4),round(3/((b+2)*(b+4)),4),'max',round(x.max(),4))
# quantum relative entropy asymmetry at I/n
n=3;A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));X=(A+A.conj().T)/2
l=np.linalg.eigvalsh(X);l-=l.mean();l/=np.sqrt((l**2).mean());T=(l**3).mean()
for e in (1e-2,1e-3):
    q=(1+e*l)/n;print('quantum asym/eps^3',((np.log(1/n)-np.log(q)).mean()-(q*np.log(q*n)).sum())/e**3,'-T/6',-T/6)
# alpha arcs: quasi-concavity of each outcome, and path formula vs LP-free lower/upper check
bad={}
ts=np.linspace(0,1,201)
for a in (-1,-.5,0,.5,.9,1,-2,-3):
    w=0
    for _ in range(300):
        p,q=rng.dirichlet(np.ones(5)*.5,2)
        p=np.maximum(p,1e-9);q=np.maximum(q,1e-9)
        if a==1: P=np.exp(np.outer(1-ts,np.log(p))+np.outer(ts,np.log(q)))
        else:
            r=2/(1-a);P=(np.outer(1-ts,p**(1/r))+np.outer(ts,q**(1/r)))**r
        P/=P.sum(1,keepdims=True)
        L=np.maximum.accumulate(P,0);R=np.maximum.accumulate(P[::-1],0)[::-1]
        w=max(w,(np.minimum(L,R)-P).max())
    bad[a]=w
print('quasi-concavity violation by alpha',{k:float(f'{v:.1e}') for k,v in bad.items()})
# curvature operator along pencil: is it ever scalar away from t=0?
g=(1+5**.5)/2
A=np.array([(0,1,g),(0,1,-g),(1,g,0),(1,-g,0),(g,0,1),(-g,0,1)])/np.sqrt(1+g*g)
S=np.rint(5**.5*(A@A.T-np.eye(6)));Q=np.linalg.svd(np.eye(6)-1/6)[0][:,:5]
s=np.einsum('ia,ib,ic->abc',Q,Q,Q);c=np.zeros((6,)*3)
for i,j,k in itertools.permutations(range(6),3): c[i,j,k]=S[i,j]*S[j,k]*S[i,k]/6
c=np.einsum('ijk,ia,jb,kc->abc',c,Q,Q,Q);pr=list(itertools.combinations(range(5),2))
def spread(u):
    C=np.cos(u)*s/np.sqrt((s**2).sum())+np.sin(u)*c/np.sqrt((c**2).sum())
    C/=np.sqrt((C**2).sum())
    K=np.array([[(C[a]@C[b]-C[b]@C[a])[x,y] for x,y in pr] for a,b in pr]);return np.ptp(np.linalg.eigvalsh(K))
us=np.linspace(-np.pi/2,np.pi/2,401);v=np.array([spread(u) for u in us])
print('eigenvalue spread: at Segre',v[200],' min for |u|>0.1:',v[abs(us)>.1].min(),' slope near 0',v[201]/us[201])
