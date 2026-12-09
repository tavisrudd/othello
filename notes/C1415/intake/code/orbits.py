#!/usr/bin/env python3
import itertools as it
import json
import numpy as np


def field_ops(p):
    d=next(a for a in range(2,p) if pow(a,(p-1)//2,p)==p-1)
    F=list(it.product(range(p),repeat=2)); zero=(0,0); one=(1,0)
    def add(x,y):return tuple((a+b)%p for a,b in zip(x,y))
    def mul(x,y):return ((x[0]*y[0]+d*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
    def inv(x):return next(y for y in F if mul(x,y)==one)
    sq={mul(x,x) for x in F if x!=zero}
    def chi(x):return 1 if x in sq else -1 if x!=zero else 0
    return F,zero,one,add,mul,inv,chi


def orbit(seed,maps):
    seen={seed}; pending=[seed]
    while pending:
        x=pending.pop()
        for f in maps:
            y=f(x)
            if y not in seen:seen.add(y);pending.append(y)
    return seen


def actions(p,C,X):
    F,z,o,add,mul,inv,chi=field_ops(p)
    neg=lambda a:tuple((-x)%p for x in a)
    V=[(o,z)]+[(x,o) for x in F]
    index={v:i for i,v in enumerate(V)}; lookup={tuple(x):i for i,x in enumerate(X)}
    gens=[(o,(1,0),z,o),(o,(0,1),z,o),(z,neg(o),o,z)]
    maps=[]; perms=[]
    for a,b,c,d in gens:
        perm=[]; sign=[]
        for x,y in V:
            u,v=add(mul(a,x),mul(b,y)),add(mul(c,x),mul(d,y))
            sc=u if v==z else v
            w=(o,z) if v==z else (mul(u,inv(v)),o)
            perm.append(index[w]);sign.append(chi(sc))
        perm,sign=np.array(perm),np.array(sign)
        assert np.array_equal(C[np.ix_(perm,perm)],sign[:,None]*C*sign[None,:])
        Y=np.empty_like(X);Y[:,perm]=X*sign;Y*=Y[:,0:1]
        maps.append([lookup[tuple(y)] for y in Y]);perms.append(perm)
    return maps,perms


def main():
    data=np.load('results/paley_26.npz'); C,X=data['C'],data['binary']
    maps,perms=actions(5,C,X)
    fs=[lambda i,m=m:m[i] for m in maps]
    assert len(orbit(0,fs))==len(X)
    all_pairs=set(it.combinations(range(len(X)),2));sizes=[]
    pair_maps=[lambda ij,m=m:tuple(sorted((m[ij[0]],m[ij[1]]))) for m in maps]
    while all_pairs:
        e=min(all_pairs); O=orbit(e,pair_maps);all_pairs-=O
        i,j=e; D=int(np.count_nonzero(X[i]!=X[j])); sizes.append((min(D,len(C)-D),len(O)))
    res={'binary_state_orbit':len(X),'unordered_pair_orbits_sorted_by_cut_size':sorted(sizes),'generators':['translation by 1','translation by field sqrt(d)','negative inversion']}
    print(json.dumps(res,indent=2));open('results/orbits.json','w').write(json.dumps(res,indent=2)+'\n')

if __name__=='__main__':main()
