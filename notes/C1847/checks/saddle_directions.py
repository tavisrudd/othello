# (a) side of the square-root defect at b for n=5 by simulation-free geometry: sign of Hessian at two-valued points
import numpy as np
n=5
for k in (2,3):
    p=k/n;x=np.r_[[np.sqrt((1-p)/p)]*k,[-np.sqrt(p/(1-p))]*(n-k)]/np.sqrt(n)
    T=(x**3).sum();H=np.diag(6*x)-3*T*np.eye(n)     # constrained Hessian of sum x^3 on sphere
    B=np.linalg.svd(np.c_[np.ones(n),x].T)[2][2:]
    mu=(6*x**2/2)  # centering multiplier is constant and drops on tangent space
    print('k',k,'height',T,'tangent Hessian eigs',np.linalg.eigvalsh(B@H@B.T))
