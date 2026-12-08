import numpy as np
from scipy.linalg import null_space
from scipy.special import ndtri
from scipy.stats import qmc
from math import pi, sin, cos, sqrt

# Illustrative quadrature, not an exact certificate. Subtract the integrable
# leading singularity at each of the ten directions before averaging.
B=null_space(np.ones((1,5)))
A=(5*np.eye(5)-np.ones((5,5)))/sqrt(20)
cap=0.4
analytic=10*4*pi*(2/5)*cap
G=sqrt(30)*pi**4/96
for seed in [11,19,29,37]:
    points=qmc.Sobol(4,scramble=True,seed=seed).random_base2(19)
    y=ndtri(points); y/=np.linalg.norm(y,axis=1)[:,None]
    u=y@B.T
    Q=(13-20*np.sum(u**4,axis=1))/8
    dots=np.max(np.abs(u@A.T),axis=1)
    singular=np.zeros(len(u)); m=dots>cos(cap)
    singular[m]=(2/5)/(1-dots[m]**2)
    angular=2*pi**2*np.mean(1/Q-singular)+analytic
    J=9*angular/4
    K=(pi/3)**2.5*J
    print(f'seed {seed}: angular integral {angular:.6f}, K {K:.6f}, K/(10*g) {K/(10*G):.6f}, 12*g/K {12*G/K:.6f}')
print('No error certification; replicate spread is a numerical diagnostic only.')
