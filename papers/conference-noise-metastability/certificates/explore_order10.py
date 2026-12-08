import numpy as np
from scipy.optimize import minimize
from collections import Counter
from itertools import product

grid=list(product(range(3),repeat=2))
C=np.ones((10,10)); np.fill_diagonal(C,0)
for i,(a,b) in enumerate(grid,1):
    for j,(c,d) in enumerate(grid,1):
        if i!=j: C[i,j]=1 if a==c or b==d else -1
assert np.array_equal(C@C,9*np.eye(10))
def fun(t):
    z=np.exp(1j*np.r_[0,t]); field=z.conj()*(C@z)
    return -field.real.sum()/2,-field.imag[1:]
rng=np.random.default_rng(20261208)
res=[]
for _ in range(1000):
    sol=minimize(fun,rng.uniform(-np.pi,np.pi,9),jac=True,method='L-BFGS-B',options={'ftol':1e-14,'gtol':1e-9,'maxiter':2000})
    res.append((sol.fun,np.linalg.norm(sol.jac),sol.success))
print('Energy counts, rounded to 6 digits:',Counter(round(e,6) for e,g,s in res))
print('Max absolute deviation from -15:',max(abs(e+15) for e,g,s in res))
print('Max gradient norm:',max(g for e,g,s in res))
print('Reported successful optimizations:',sum(s for e,g,s in res))
print('Exploratory only: cannot rule out other local minima.')
