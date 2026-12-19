# Normalized hollow flow Z' = off(phi(Z)) - lambda Z with symmetric (group-invariant) weights.
# Claim A: the projection onto a real irreducible subrepresentation of a transitive permutation action,
#   diagonal deleted, is an equilibrium: unstable dirs (k-1)(k+2)/2, all of them breaking the symmetry.
# Claim B: among invariant weights it is a sink, and the irrep with the largest starting eigenvalue wins.
import numpy as np
rng=np.random.default_rng(12)
def hollow(M): M=M.copy();np.fill_diagonal(M,0);return M
def unit(M): return M/np.linalg.norm(M)
def spectrum(Z):
    n=len(Z);iu=np.triu_indices(n,1);m=len(iu[0]);lam=np.trace(Z@Z@Z);L=np.zeros((m,m))
    for a in range(m):
        H=np.zeros((n,n));H[iu[0][a],iu[1][a]]=H[iu[1][a],iu[0][a]]=1/2**.5
        K=Z@H;K=hollow(K+K.T)-lam*H;L[:,a]=K[iu]*2**.5
    w=np.linalg.eigvalsh((L+L.T)/2);r=np.abs(hollow(Z@Z)-lam*Z).max()
    i=np.argmin(np.abs(w-lam));w=np.delete(w,i)     # radial direction: L(Z)=2 off(Z^2)-lam Z = lam Z
    return r,(w>1e-9).sum(),(abs(w)<=1e-9).sum(),(w<-1e-9).sum()
def flow(Z,steps=6000,h=.15):
    for _ in range(steps): Z=unit(Z+h*hollow(Z@Z))
    return Z
def balanced(Z): off=~np.eye(len(Z),dtype=bool);return bool((Z@Z*Z)[off].min()>0 and np.ptp(np.abs(Z[off]))<1e-4)
n=24;th=2*np.pi*np.arange(n)/n;d=th[:,None]-th[None]
for h in (1,5): 
    Z=unit(hollow(np.cos(h*d)));print('ring n=24 cos harmonic',h,'residual,unst,neut,stab',spectrum(Z),'predicted',(2,n-3,(n-3)*n//2))
wins=0
for _ in range(40):
    c=rng.normal(size=n//2+1);Z0=unit(hollow(sum(c[j]*np.cos(j*d) for j in range(1,n//2+1))+c[0]))
    f=lambda Z:np.array([(Z[0]*np.cos(j*th)).sum() for j in range(n//2+1)])
    j0=np.argmax(f(Z0));Z=Z0
    for _ in range(4000):
        Z=unit(Z+.15*hollow(Z@Z));Z=sum((f(Z)[j]*(1 if j in(0,n//2) else 2)/n)*np.cos(j*d) for j in range(n//2+1))  # keep exact symmetry
    Z=unit(hollow(Z));e=f(Z);wins+=(np.argmax(e)==j0 and np.sum(e>e.max()-1e-6)==1 and np.ptp(np.delete(e,j0))<1e-5)
print('ring, invariant starts: ends in leading harmonic alone',wins,'/40')
Z=flow(unit(unit(hollow(np.cos(d)))+1e-3*unit(hollow((lambda G:G+G.T)(rng.normal(size=(n,n)))))),30000);s=np.sign(Z[0]+(np.arange(n)==0))
print('cosine ring + tiny noise -> balanced',balanced(Z),'signs round the ring',''.join('+' if x>0 else '-' for x in s))
m=7;P=[(i,j) for i in range(m) for j in range(m)];D=lambda q:np.array([[2*np.pi*(q[0]*(a[0]-b[0])+q[1]*(a[1]-b[1]))/m for b in P] for a in P])
hexa=sum(np.cos(D(q)) for q in ((1,0),(0,1),(1,-1)));Z=unit(hollow(hexa));print('7x7 torus hexagonal kernel residual,unst,neut,stab',spectrum(Z),'predicted unstable 20, neutral',5*(49-7))
