import itertools as it
import networkx as nx
C=[[0,1,1,1,1,1],[1,0,1,-1,-1,1],[1,1,0,1,-1,-1],[1,-1,1,0,1,-1],[1,-1,-1,1,0,1],[1,1,-1,-1,1,0]]
G=[]
for p in it.permutations(range(6)):
 d=(1,)+tuple(C[p[0]][p[j]] for j in range(1,6))
 if all(d[i]*d[j]*C[p[i]][p[j]]==C[i][j] for i in range(6) for j in range(i+1,6)):G.append((p,d))
def canon(a):return tuple((x-a[0])%12 for x in a)
def act(g,a):
 p,d=g;return canon(tuple(a[p[i]]+(6 if d[i]==-1 else 0) for i in range(6)))
m=canon((0,-2,-2,0,2,2)); mset={act(g,m) for g in G}
u=canon((1,3,5,-3,-1,1));v=canon((-1,3,7,-3,-1,1));print('both endpoints in mset:',u in mset,v in mset)
E={tuple(sorted((act(g,u),act(g,v)))) for g in G};print('vertices',len(mset),'edges',len(E))
H=nx.Graph();H.add_nodes_from(mset);H.add_edges_from(E)
K=nx.Graph();K.add_edges_from((i,(i+1)%10) for i in range(10));K.add_edges_from((i,i+10) for i in range(10));K.add_edges_from((i+10,(i+2)%10+10) for i in range(10));
M=nx.algorithms.isomorphism.GraphMatcher(K,H);assert M.is_isomorphic();mp=M.mapping
for i in range(20):print(i,mp[i]);print('',end='')
print('all edge check', {tuple(sorted((mp[i],mp[j]))) for i,j in K.edges}==E)
