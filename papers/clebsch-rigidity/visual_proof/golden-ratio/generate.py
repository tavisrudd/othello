from itertools import combinations, product
from collections import Counter
import math
from pathlib import Path
p=Path(__file__).resolve().parent
q=11
A=[(1,10,0),(1,9,1),(1,4,7),(1,8,5),(0,1,4),(1,1,7)]
P=[(1,y,z) for y in range(q) for z in range(q)]+[(0,1,z) for z in range(q)]+[(0,0,1)]
def cross(u,v): return tuple((u[(i+1)%3]*v[(i+2)%3]-u[(i+2)%3]*v[(i+1)%3])%q for i in range(3))
def dot(a,b): return sum(x*y for x,y in zip(a,b))%q
L={ij:cross(A[ij[0]],A[ij[1]]) for ij in combinations(range(6),2)}
I={v:[ij for ij,l in L.items() if dot(v,l)==0] for v in P}
assert Counter(len(I[v]) for v in P if v not in A)=={0:12,1:90,2:15,3:10}
assert all((v[0]*v[2]-v[1]**2)%q==0 for v in P if not I[v])
assert all(dot(A[i],cross(A[j],A[k])) for i,j,k in combinations(range(6),3))
assert Counter((b*b-4*a*c)%q for a,b,c in L.values())=={2:3,6:3,7:3,8:3,10:3}
def xy(v):return (v[1],v[2]) if v[0] else (v[2] if v[1] else 11,-1.6)
f=[]
for v in P:
 x,y=xy(v); coord=f'({x},{y})';
 if v in A:
  n=A.index(v); f.append(r'\node[vertexpt] at '+coord+r' {\tiny '+str(n)+r'};')
 elif not I[v]: f.append(r'\draw[teal,line width=.8pt,fill=tealpale] '+coord+r' circle[radius=3.1pt];')
 elif len(I[v])==3: f.append(r'\node[diamond,fill=gold,inner sep=1.7pt] at '+coord+r' {};')
 elif len(I[v])==2: f.append(r'\fill[navy!78!atlaspaper] '+coord+r' circle[radius=2.4pt];')
 else:f.append(r'\fill[gray!55!atlaspaper] '+coord+r' circle[radius=1.55pt];')
(p/'plane.tex').write_text('\n'.join(f))
# actual projective golden normal form in a real barycentric chart
phi=(1+math.sqrt(5))/2
P2=[(1,0,0),(phi,1,1),(0,1,0),(1,phi,1),(0,0,1),(1,1,2-phi)]
tri=[(0,0),(4.2,0),(2.1,3.65)]
def bary(v):return tuple(sum(v[k]*tri[k][i] for k in range(3))/sum(v) for i in range(2))
def crossR(u,v):return tuple(u[(i+1)%3]*v[(i+2)%3]-u[(i+2)%3]*v[(i+1)%3] for i in range(3))
coords=[bary(v) for v in P2]
for n,m in enumerate([[(0,1),(2,3),(4,5)],[(0,3),(1,2),(4,5)],[(0,4),(1,5),(2,3)],[(0,3),(1,4),(2,5)]]):
 C=bary(crossR(crossR(P2[m[0][0]],P2[m[0][1]]),crossR(P2[m[1][0]],P2[m[1][1]])))
 out=[f'\\coordinate (p{i+1}) at ({x:.5f},{y:.5f});' for i,(x,y) in enumerate(coords)]
 out += [f'\\coordinate (b) at ({C[0]:.5f},{C[1]:.5f});',r'\draw[gray!45!atlaspaper] (p1)--(p3)--(p5)--cycle;']
 for (i,j),color in zip(m,['teal','gold,dashed','plum,dash dot']):out.append(f'\\draw[{color},line width=1.2pt] (p{i+1})--(b)--(p{j+1});')
 # if concurrence outside segment, draw polyline could overlap but still correct straight line
 for i in range(6):
  anchors=['below left','above left','below right','above right','above','below']; out.append(f'\\fill[navy] (p{i+1}) circle[radius=1.8pt] node[{anchors[i]},font=\\small,inner sep=1.4pt] {{$P_{i+1}$}};')
 out.append(r'\filldraw[fill=atlaspaper,draw=navy,line width=.7pt] (b) circle[radius=2pt];')
 (p/f'gold{n}.tex').write_text('\n'.join(out))
# verify exact normalized matching table over F11 and matching dictionaries
T=[[(0,1),(2,3),(4,5)],[(0,2),(1,4),(3,5)],[(0,3),(1,5),(2,4)],[(0,4),(1,3),(2,5)],[(0,5),(1,2),(3,4)]]
for m in T:
 lines=[L[tuple(sorted(e))] for e in m];assert dot(lines[0],cross(lines[1],lines[2]))!=0
# actual support pair table from alternating cycles
pairs=[]
for i,j in combinations(range(5),2):
 adj={v:[] for v in range(6)}
 for a,b in T[i]+T[j]:adj[a].append(b);adj[b].append(a)
 seq=[0];prev=None
 while len(seq)<6:
  nxt=next(n for n in adj[seq[-1]] if n!=prev and n not in seq);prev=seq[-1];seq.append(nxt)
 s=tuple(sorted(seq[::2]));t=tuple(sorted(seq[1::2]));m=[tuple(sorted((seq[k],seq[k+3]))) for k in range(3)]; lines=[L[e] for e in m]; assert dot(lines[0],cross(lines[1],lines[2]))==0
 pairs.append((i,j,s,t))
assert len({(s,t) for _,_,s,t in pairs})==10
print('Exact incidence and matching checks passed.')
print(pairs)
