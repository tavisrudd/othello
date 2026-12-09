#!/usr/bin/env python3
import itertools as it
import json
import numpy as np
from audit import paley_prime,paley_square


def shells(C):
    n=len(C); edges=list(it.combinations(range(n),2)); m=len(edges)
    c=np.array([1,0,-1,0],dtype=np.int64); s=np.array([0,1,0,-1],dtype=np.int64)
    counts=np.zeros(2*m+1,dtype=np.int64); sums=np.zeros((2*m+1,m),dtype=np.int64)
    pair_i,pair_j=np.array(edges).T
    for start in range(0,4**(n-1),4096):
        ids=np.arange(start,min(4**(n-1),start+4096),dtype=np.int64)
        t=np.c_[np.zeros(len(ids),dtype=np.int64), (ids[:,None] >> (2*np.arange(n-1))) & 3]
        a,b=c[t],s[t]; corr=a[:,pair_i]*a[:,pair_j]+b[:,pair_i]*b[:,pair_j]
        score=corr@C[pair_i,pair_j]; z=score+m
        np.add.at(counts,z,1); np.add.at(sums,z,corr)
    assert counts.sum()==4**(n-1)
    nz=np.flatnonzero(counts)
    # For each individual energy shell, off-diagonal mean = score*C/m.
    assert np.array_equal(m*sums[nz], ((nz-m)*counts[nz])[:,None]*C[pair_i,pair_j])
    return {'configurations':int(counts.sum()),'occupied_shells':len(nz),'score_min':int(nz.min()-m),'score_max':int(nz.max()-m),'all_shell_identities_verified':True}


def sample_test(X,C):
    n=len(C); m=len(X); assert n==10 and m==6
    # Weight one vertex by 6, others by 1: its mass is 6/11 > 1/2.
    M=5*np.outer(X[0],X[0])+X.T@X
    pred=np.sign(M); mask=~np.eye(n,dtype=bool)
    errors=int(np.sum(pred[mask]!=C[mask])//2)
    assert errors>0 and np.array_equal(pred,np.outer(X[0],X[0]))
    return {'biased_vertex_weight':'6/11','wrong_edges':errors,'sign_pattern_balanced':True}

if __name__=='__main__':
    C6=paley_prime(5); C10,_=paley_square(3)
    data=np.load('results/paley_10.npz'); X=data['binary']
    res={'6':shells(C6),'10':shells(C10),'symmetry_breaking_counterexample':sample_test(X,C10)}
    print(json.dumps(res,indent=2))
    with open('results/equilibrium.json','w') as f:json.dump(res,f,indent=2)
