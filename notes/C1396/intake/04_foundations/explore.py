import numpy as np
from scipy.optimize import root
from collections import defaultdict
C=np.ones((6,6))-np.eye(6)
for i in range(1,6):
 for j in range(i+1,6):
  if (j-i)%5 not in (1,4): C[i,j]=C[j,i]=-1
print(C,flush=True)
z=np.exp(1j*np.array([0,-1,-1,0,1,1])*np.pi/3)
print('val',np.vdot(z,C@z), 'fields',np.conj(z)*(C@z),flush=True)
p=(np.eye(6)+C/np.sqrt(5))/2
print('projected mags',abs(p@z),'normalized a', abs(p@z)**2/np.vdot(p@z,p@z).real*2,flush=True)
def info(x):
 t=np.r_[0.,x]; z=np.exp(1j*t); W=C*np.real(np.conj(z[:,None])*z[None,:]); h=np.diag(W.sum(1))-W
 return -(W.sum())/2,-np.imag(np.conj(z)*(C@z))[1:],h[1:,1:]
rng=np.random.default_rng(42); sols=defaultdict(list)
for i in range(2500):
 a=root(lambda x:info(x)[1],rng.uniform(-np.pi,np.pi,5),jac=lambda x:info(x)[2],tol=1e-10)
 if np.linalg.norm(info(a.x)[1])>1e-7: continue
 e,g,h=info(a.x); eig=np.linalg.eigvalsh(h); key=(round(e,7),sum(eig<-1e-6),sum(abs(eig)<1e-6)); v=np.exp(1j*a.x)
 if not any(np.linalg.norm(v-u)<1e-5 for u in sols[key]): sols[key].append(v)
print('roots:')
for k,v in sorted(sols.items()): print(k,len(v),np.angle(v[0])/np.pi)
