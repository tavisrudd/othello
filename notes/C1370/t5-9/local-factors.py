"""Split multiplicative minor factors; 2 is the wild potentially good prime."""
from math import gcd
from pathlib import Path
import json
import runpy

factor = runpy.run_path(str(Path(__file__).resolve().parents[1]/'local-factors.py'))['factor']
data = []
for p,k in ((3,1),(7,8),(19,1)):
    orders=[factor(p,k,b) for b in range(gcd(k,p-1))]
    for n in orders:
        for q in (2,3):
            while n%q==0:
                n//=q
        assert n==1
    data.append(dict(prime=p,thickness=k,off_diagonal_by_shear=orders))
print(json.dumps(data,indent=2))
