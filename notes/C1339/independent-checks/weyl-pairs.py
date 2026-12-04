#!/usr/bin/env python3
"""Independent W(E6) action on the 27 lines of a cubic surface."""
from itertools import combinations
from collections import deque
lines=[]
for i in range(6):
 v=[0]*7;v[i+1]=1;lines.append(tuple(v))
for i,j in combinations(range(6),2):
 v=[1]+[0]*6;v[i+1]=v[j+1]=-1;lines.append(tuple(v))
for i in range(6):
 v=[2]+[-1]*6;v[i+1]=0;lines.append(tuple(v))
index={v:i for i,v in enumerate(lines)}
inner=lambda x,y:x[0]*y[0]-sum(a*b for a,b in zip(x[1:],y[1:]))
assert all(inner(x,x)==-1 for x in lines)
roots=[]
for i in range(5):
 v=[0]*7;v[i+1]=1;v[i+2]=-1;roots.append(tuple(v))
roots.append((1,-1,-1,-1,0,0,0))
generators=[]
for root in roots:
 assert inner(root,root)==-2
 generators.append(tuple(index[tuple(a+inner(v,root)*b for a,b in zip(v,root))] for v in lines))
pairs=[p for p in combinations(range(27),2) if inner(lines[p[0]],lines[p[1]])==0]
assert len(pairs)==216
identity=tuple(range(27));group={identity};queue=deque([identity])
while queue:
 p=queue.popleft()
 for g in generators:
  q=tuple(g[x] for x in p)
  if q not in group:group.add(q);queue.append(q)
assert len(group)==51840
base=pairs[0]
act=lambda g,p:tuple(sorted(g[x] for x in p))
assert {act(g,base) for g in group}==set(pairs)
stabilizer=[g for g in group if act(g,base)==base]
assert len(stabilizer)==240
left=set(pairs);sizes=[]
while left:
 p=min(left);orbit={act(g,p) for g in stabilizer};assert orbit<=left
 left-=orbit;sizes.append(len(orbit))
assert sorted(sizes)==[1,5,10,10,20,20,20,30,40,60]
print('W(E6) order 51840; 216 unordered skew pairs in one orbit; stabilizer order 240.')
print('Pair-stabilizer subdegrees:',sorted(sizes))
print('There is no block of size three containing the chosen pair: every nontrivial stabilizer orbit has at least five elements.')
