#!/usr/bin/env python3
import itertools as it
import json
from collections import Counter
import numpy as np
import networkx as nx
import math
from audit import exact_rank
from orbits import actions,orbit


def main():
    data=np.load('results/paley_26.npz');C,X=data['C'],data['binary'];N=len(X)
    maps,_=actions(5,C,X)
    fs=[lambda ij,m=m:tuple(sorted((m[ij[0]],m[ij[1]]))) for m in maps]
    remaining=set(it.combinations(range(N),2));A=np.zeros((N,N),dtype=np.int64);rows=[]
    while remaining:
        i,j=min(remaining);O=orbit((i,j),fs);remaining-=O
        S=np.flatnonzero(X[i]!=X[j]);T=np.flatnonzero(X[i]==X[j]);S,T=sorted((S,T),key=len)
        a=len(S)-exact_rank(C[np.ix_(S,S)]-5*np.eye(len(S),dtype=np.int64));b=len(T)-exact_rank(C[np.ix_(T,T)]-5*np.eye(len(T),dtype=np.int64));d=a+b-1
        row={'size':len(O),'small_cut':len(S),'nullity':d}
        if len(S)==12:
            v=X[i,S]; B=(np.ones((len(S),len(S)),dtype=np.int64)-np.eye(len(S),dtype=np.int64)-v[:,None]*C[np.ix_(S,S)]*v[None,:])//2
            H=nx.from_numpy_array(B); assert all(k==3 for _,k in H.degree())
            row.update(cubic_connected=nx.is_connected(H),cubic_bipartite=nx.is_bipartite(H),cubic_automorphisms=sum(1 for _ in nx.algorithms.isomorphism.GraphMatcher(H,H).isomorphisms_iter()))
        rows.append(row)
        if d==1:
            for k,l in O:A[k,l]=A[l,k]=1
    deg=A.sum(axis=1);assert np.all(deg==30)
    cc={0};todo=[0]
    while todo:
        for j in np.flatnonzero(A[todo.pop()]):
            j=int(j)
            if j not in cc:cc.add(j);todo.append(j)
    G=A@A;adj=Counter(int(G[i,j]) for i,j in it.combinations(range(N),2) if A[i,j]);non=Counter(int(G[i,j]) for i,j in it.combinations(range(N),2) if not A[i,j]);values={-10:13,-5:26,0:39,4:25,5:26,30:1}
    I=np.eye(N,dtype=np.int64); P=I.copy()
    assert math.prod(30+abs(v) for v in values)<2**63
    for v in values:P=P@(A-v*I)
    assert not np.any(P)
    for j in range(6):assert int(np.trace(np.linalg.matrix_power(A,j)))==sum(m*v**j for v,m in values.items())
    assert np.any((I+A+G)==0) and np.all(I+A+G+G@A>0)
    res={'orbits':sorted(rows,key=lambda r:(r['small_cut'],r['nullity'],r['size'])),'vertices':N,'edges':int(A.sum()//2),'degree':int(deg[0]),'connected_vertices':len(cc),'common_neighbors_adjacent':dict(adj),'common_neighbors_nonadjacent':dict(non),'exact_eigenvalues':values,'diameter':3}
    print(json.dumps(res,indent=2));open('results/rigid_graph.json','w').write(json.dumps(res,indent=2)+'\n');np.savez_compressed('results/rigid_graph.npz',adjacency=A)

if __name__=='__main__':main()
