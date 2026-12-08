import numpy as np
from scipy.optimize import minimize
from collections import Counter
rng=np.random.default_rng(123)
for n in [6,14,18,30,42]:
 p=n-1; Q={i*i%p for i in range(1,p)}; C=np.ones((n,n)); np.fill_diagonal(C,0)
 for i in range(1,n):
  for j in range(i+1,n):C[i,j]=C[j,i]=1 if (i-j)%p in Q else -1
 assert np.all(C@C==p*np.eye(n))
 J=np.ones((n,n))-np.eye(n); A=np.block([[J+C,J-C],[J-C,J+C]])/2
 def fun(t):
  z=np.exp(1j*np.r_[0.,t]); f=np.conj(z)*(A@z); return -np.sum(f.real)/2,-f.imag[1:]
 cnt=Counter()
 for i in range(100 if n>18 else 500):
  a=minimize(fun,rng.uniform(-np.pi,np.pi,2*n-1),jac=True,method='L-BFGS-B',options={'gtol':1e-9,'ftol':1e-14});cnt[round(a.fun,5)]+=1
 print(n,cnt,flush=True)
