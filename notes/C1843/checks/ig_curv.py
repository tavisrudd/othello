import numpy as np, itertools
g=(1+5**.5)/2
A=np.array([(0,1,g),(0,1,-g),(1,g,0),(1,-g,0),(g,0,1),(-g,0,1)])/np.sqrt(1+g*g)
S=np.rint(5**.5*(A@A.T-np.eye(6)))
Q=np.linalg.svd(np.eye(6)-1/6)[0][:,:5]
s=np.einsum('ia,ib,ic->abc',Q,Q,Q)
c=np.zeros((6,)*3)
for i,j,k in itertools.permutations(range(6),3): c[i,j,k]=S[i,j]*S[j,k]*S[i,k]/6
c=np.einsum('ijk,ia,jb,kc->abc',c,Q,Q,Q)
pr=list(itertools.combinations(range(5),2))
def ev(C):
    C=C/np.sqrt((C**2).sum())
    K=np.array([[(C[a]@C[b]-C[b]@C[a])[x,y] for x,y in pr] for a,b in pr])
    return np.round(np.linalg.eigvalsh((K+K.T)/2),5)
for name,t in (('Segre',0),('t=.3',.3),('t=.7',.7),('chordal 3/sqrt5',3/5**.5),('t=2',2),('t=-3/sqrt5',-3/5**.5),('t=-.5',-.5)): print(name,ev(s+t*c))
print('conference only',ev(c))
print('trace-free C (harmonic)?',abs(np.einsum('aab->b',s)).max(),abs(np.einsum('aab->b',c)).max())
