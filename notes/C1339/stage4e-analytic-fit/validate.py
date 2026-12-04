#!/usr/bin/env python3
"""Validate fitted section using Fano points excluded from fitting."""
import argparse
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
from pathlib import Path
from itertools import combinations_with_replacement
import numpy as np
from fit import load,Theta

p=argparse.ArgumentParser();p.add_argument('training',type=Path);p.add_argument('holdout',type=Path);p.add_argument('fit',type=Path);p.add_argument('--radius',type=int,default=6);p.add_argument('--output',type=Path,required=True);args=p.parse_args()
Z,a,b,points=load(args.training)
h=np.load(args.holdout,allow_pickle=False); new=np.asarray(h['points'],complex)
assert new.ndim==2 and new.shape[1]==5 and len(new)>0
for key,expected in [('Z',Z),('a',a),('b',b)]:
 if key in h: assert np.allclose(h[key],expected,rtol=0,atol=1e-13)
coeff=np.load(args.fit,allow_pickle=False)['coeff'];theta=Theta(Z,a,b,args.radius)
res=[]
for q in new:
 for r in points:
  v=theta.level3(q+r);res.append(abs(v@coeff)/np.linalg.norm(v))
res=np.array(res)
newres=[]
for i,j in combinations_with_replacement(range(len(new)),2):
 v=theta.level3(new[i]+new[j]);newres.append(abs(v@coeff)/np.linalg.norm(v))
newres=np.array(newres)
print('new_fano_points',len(new),'old_new_pairs',len(res),'new_new_pairs',len(newres),'radius',args.radius)
print('old_new_rms',np.sqrt(np.mean(res**2)),'old_new_max',np.max(res))
print('new_new_rms',np.sqrt(np.mean(newres**2)),'new_new_max',np.max(newres))
np.savez_compressed(args.output,old_new_abs=res,new_new_abs=newres)
