"""Tate minor calculation for both signs of multiplicative reduction at t=2."""
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import runpy

shared = runpy.run_path(str(Path(__file__).resolve().parents[1]/'local-factors.py'))
symcube, det = shared['symcube'], shared['determinant']
rows = []
for p, k, sign in ((3,1,-1),(19,4,1)):
    inertia = symcube(1,k,1)
    orders = []
    for b in range(gcd(k,p-1)):
        frob = symcube(p,b,1)
        matrix = [[inertia[i][j]-int(i==j) for j in range(4)] +
                  [sign*frob[i][j]-p*p*int(i==j) for j in range(4)] for i in range(4)]
        divisor = 0
        for cols in combinations(range(8),4):
            divisor = gcd(divisor,det([[r[j] for j in cols] for r in matrix]))
        while divisor%p==0:
            divisor//=p
        quotient, rem = divmod(divisor,p*p-sign)
        assert rem==0
        orders.append(quotient)
    rows.append(dict(prime=p,k=k,split=(sign==1),off_diagonal_by_shear=orders))
print(json.dumps(rows,indent=2))
