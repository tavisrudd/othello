import itertools as it
import numpy as np
import sympy as sp
from collections import Counter, defaultdict

def paley9():
    F=list(it.product(range(3), repeat=2))
    def mul(x,y): return ((x[0]*y[0]-x[1]*y[1])%3,(x[0]*y[1]+x[1]*y[0])%3)
    squares={mul(x,x) for x in F[1:]}
    C=np.ones((10,10),dtype=np.int64); np.fill_diagonal(C,0)
    for i,x in enumerate(F,1):
        for j,y in enumerate(F,1):
            if i!=j: C[i,j]=1 if tuple((a-b)%3 for a,b in zip(x,y)) in squares else -1
    assert np.array_equal(C@C,9*np.eye(10))
    return C

if __name__=='__main__':
 C=paley9(); print(C)
 for e in [3,-3]:
    sols=[(1,)+s for s in it.product([-1,1],repeat=9) if np.all(C@np.array((1,)+s)==e*np.array((1,)+s))]; print('sign eigenvectors',e,len(sols));print(sols)
