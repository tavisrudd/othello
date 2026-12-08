import numpy as np,itertools as it
from collections import Counter
from scipy.optimize import minimize
C=np.array([[0,1,1,1,1,1],[1,0,1,-1,-1,1],[1,1,0,1,-1,-1],[1,-1,1,0,1,-1],[1,-1,-1,1,0,1],[1,1,-1,-1,1,0]])
G=[]
for p in it.permutations(range(6)):
 A=C[np.ix_(p,p)]; d=A[0].copy(); d[0]=1
 if np.array_equal(A*d[:,None]*d[None,:],C):G.append((p,d))
z=np.exp(1j*np.array([0,-1,-1,0,1,1])*np.pi/3)
Z={tuple(np.round((d*z[list(p)])/(d*z[list(p)])[0],10)) for p,d in G}
P=[2,5]; M=[3,4]; B=np.zeros((6,6)); B[np.ix_(P,M)]=C[np.ix_(P,M)]; D=1j*(B-B.T)
print('slopes in sqrt3',Counter(round(np.vdot(z,D@z).real/np.sqrt(3),7) for z in map(np.array,Z)))
for t in np.linspace(0,np.pi,13):
 A=C-B-B.T+np.exp(1j*t)*B+np.exp(-1j*t)*B.T
 assert np.max(abs(A@A-5*np.eye(6)))<1e-10
 def fun(x):
  z=np.exp(1j*np.r_[0.,x]); f=np.conj(z)*(A@z); return -f.real.sum(),-2*f.imag[1:]
 vals=Counter()
 for z in Z:
  a=minimize(fun,np.angle(z)[1:],jac=True,method='BFGS',options={'gtol':1e-10}); vals[round(-a.fun,8)]+=1
 print(round(t/np.pi,4),vals)
