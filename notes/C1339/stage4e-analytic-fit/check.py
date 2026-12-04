#!/usr/bin/env python3
"""Independent one-dimensional product checks for the level-three basis."""
from itertools import product
import numpy as np
from fit import Theta
Z=1j*np.eye(5);a=np.array([0,.5,0,.5,0]);b=np.array([.5,0,0,.5,0]);th=Theta(Z,a,b,7)
x=np.array([.13,.42,.77,.18,.36]);y=np.array([-.21,.33,.11,-.4,.27]);z=x+Z@y
actual=th.level3(z);one=[]
for i in range(5):
 vals=[]
 for r in range(3):
  q=np.arange(-15,16)+a[i]+r/3
  vals.append(np.exp(3j*np.pi*q*q*Z[i,i]+6j*np.pi*q*(z[i]+b[i])-3*np.pi*y[i]**2).sum())
 one.append(vals)
expected=np.array([np.prod([one[i][r[i]] for i in range(5)]) for r in product(range(3),repeat=5)])
error=np.linalg.norm(actual-expected)/np.linalg.norm(expected)
assert error<1e-12,error
shift=th.level3(z+np.array([1,0,0,0,0])+Z@np.array([0,1,0,0,0]))
ratio=shift/actual
assert np.max(abs(ratio/ratio[0]-1))<1e-10
print('factorized_basis_relative_error',error)
print('common_period_shift_max_error',np.max(abs(ratio/ratio[0]-1)))
