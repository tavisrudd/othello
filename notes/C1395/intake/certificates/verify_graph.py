import itertools as it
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
labels = [(0,10,0,2,2,10),(0,10,10,2,2,0),(0,10,10,0,2,2),(0,0,10,10,2,2),(0,2,10,10,0,2),(0,2,0,10,10,2),(0,2,2,10,10,0),(0,2,2,0,10,10),(0,0,2,2,10,10),(0,10,2,2,0,10),(0,10,0,2,4,8),(0,10,8,4,2,0),(0,8,10,0,2,4),(0,0,10,8,4,2),(0,4,8,10,0,2),(0,2,0,10,8,4),(0,2,4,8,10,0),(0,4,2,0,10,8),(0,0,2,4,8,10),(0,8,4,2,0,10)]
K=[(i,(i+1)%10) for i in range(10)]+[(i,i+10) for i in range(10)]+[(i+10,(i+2)%10+10) for i in range(10)]
assert len(G)==60 and len(mset)==len(labels)==20 and set(labels)==mset
assert len(E)==30 and E=={tuple(sorted((labels[i],labels[j]))) for i,j in K}
for i,v in enumerate(labels):print(i,v)
print('Exact G(10,2) edge and vertex certificate passed.')
