import numpy as np, itertools
rng=np.random.default_rng(1)
# 1 weighted skewness = E_w f^3 ; KL asymmetry -eps^3 T/6
n=6;w=rng.dirichlet(np.ones(n));s=np.sqrt(w);U=rng.normal(size=n);U-=s*(s@U);U/=np.linalg.norm(U)
T=(U**3/s).sum();f=U/s
print('T, E f^3:',T,(w*f**3).sum(),' mean,var',(w*f).sum(),(w*f*f).sum())
for e in (1e-2,3e-3):
    q=w*(1+e*f);print('KL asym/eps^3',((w*np.log(w/q)).sum()-(q*np.log(q/w)).sum())/e**3,'-T/6',-T/6)
# 2 six icosahedral axes and their conference matrix
g=(1+5**.5)/2
A=np.array([(0,1,g),(0,1,-g),(1,g,0),(1,-g,0),(g,0,1),(-g,0,1)])/np.sqrt(1+g*g)
S=np.rint(5**.5*(A@A.T-np.eye(6)));print('S^2=5I:',np.allclose(S@S,5*np.eye(6)))
P=np.eye(6)-1/6;X=rng.normal(size=(400000,6))@P;X/=np.linalg.norm(X,axis=1)[:,None]
M=np.einsum('ki,ia,ib->kab',X,A,A)
print('traceless',abs(np.trace(M,axis1=1,axis2=2)).max(),'|M|^2 const',np.ptp((M**2).sum((1,2))),(M**2).sum((1,2))[0])
sg=(X**3).sum(1);c=sum(S[i,j]*S[j,k]*S[i,k]*X[:,i]*X[:,j]*X[:,k] for i,j,k in itertools.combinations(range(6),3))
d=np.linalg.det(M)
co,res,_,_=np.linalg.lstsq(np.c_[sg,c],d,rcond=None)
print('det = a s + b c: a,b',co,'b/a',co[1]/co[0],'3/sqrt5',3/5**.5,'maxres',abs(np.c_[sg,c]@co-d).max())
print('tr M^3=3det',abs(np.einsum('kab,kbc,kca->k',M,M,M)-3*d).max())
# 3 law of chordal member on S^4
t=np.sort(d/abs(d).max());print('KS to uniform[-1,1]',abs(t-(2*(np.arange(len(t))+.5)/len(t)-1)).max()/2,' 1/sqrtN',len(t)**-.5)
for k in (2,4,6):print(k,'moment*(k+1)',(t**k).mean()*(k+1))
h=sg/abs(sg).max();print('Segre, same test (should fail)',[(h**k).mean()*(k+1) for k in (2,4,6)])
