#!/usr/bin/env python3
"""Independent finite-field node/secant and four-corner incidence checks."""
from itertools import product,combinations
from pathlib import Path
import argparse
parser=argparse.ArgumentParser()
parser.add_argument("--packet",type=Path,default=Path.cwd(),help="extracted manuscript root (default: current directory)")
packet=parser.parse_args().packet.resolve()
import re
P=11
terms=[((3,0,0,0,0),lambda t:t),((2,1,0,0,0),lambda t:t-3),((1,2,0,0,0),lambda t:-2*t-3),((0,3,0,0,0),lambda t:-t),((1,0,2,0,0),lambda t:3),((0,1,2,0,0),lambda t:-t),((1,0,0,2,0),lambda t:t),((0,1,0,2,0),lambda t:t+3),((0,0,1,1,1),lambda t:2*t),((1,0,0,0,2),lambda t:-t-3),((0,1,0,0,2),lambda t:-3)]
def monomial(x,e):
 v=1
 for a,b in zip(x,e):v=v*pow(a,b,P)%P
 return v
def derivative(x,t,indices):
 total=0
 for e,c in terms:
  ex=list(e); coeff=c(t)
  for j in indices:coeff*=ex[j];ex[j]=max(0,ex[j]-1)
  total+=coeff*monomial(x,ex)
 return total%P
def rank(a):
 a=[list(row) for row in a];r=0
 for c in range(len(a[0])):
  q=next((k for k in range(r,len(a)) if a[k][c]%P),None)
  if q is None:continue
  a[r],a[q]=a[q],a[r];a[r]=[v*pow(a[r][c]%P,-1,P)%P for v in a[r]]
  for k in range(len(a)):
   if k!=r:
    z=a[k][c];a[k]=[(v-z*w)%P for v,w in zip(a[k],a[r])]
  r+=1
  if r==len(a):break
 return r
for t,want in [(0,10),(-6,6)]:
 nodes=[]
 for pivot in range(5):
  for tail in product(range(P),repeat=4-pivot):
   x=(0,)*pivot+(1,)+tail
   if all(derivative(x,t,[j])==0 for j in range(5)):nodes.append(x)
 assert len(nodes)==want
 assert all(rank([[derivative(x,t,[j,k]) for k in range(5)] for j in range(5)])==4 for x in nodes)
 assert all(rank([a,b,c])==3 for a,b,c in combinations(nodes,3))
 for a,b in combinations(nodes,2):
  for q in range(P):assert derivative(tuple((x+q*y)%P for x,y in zip(a,b)),t,[])==0
 print(f't={t}: {len(nodes)} rational nodes, all rank-four Hessians; every pair is a secant; no three collinear.')
# Incidence intersection computed solely from plane equations at each node pair.
def matchings(xs):
 if not xs:yield ();return
 a=xs[0]
 for b in xs[1:]:
  for rest in matchings([x for x in xs if x not in (a,b)]):yield ((a,b),)+rest
planes=list(matchings(list(range(6))))
root=packet
components={};records=[]
for line in (root/'verification/wall/marked-incidences.txt').read_text().splitlines():
 nums=list(map(int,re.findall(r'\d+',line)))
 if line.startswith('component'):components[tuple(nums[:2])]=tuple(nums[2:])
 else:records.append(nums)
assert len(components)==21 and len(records)==45
seen=set()
for b,a,pa,pb,da,db in records:
 pts=[tuple(1 if mask>>j&1 else -1 for j in range(6)) for mask in [a,b]]
 containing=[];meeting=0
 for i,pairs in enumerate(planes):
  v=[tuple(pt[x]+pt[y] for pt in pts) for x,y in pairs]
  if all(x==0 for r in v for x in r):containing.append(1<<i)
  if all(v[i][0]*v[j][1]==v[i][1]*v[j][0] for i,j in combinations(range(3),2)):meeting|=1<<i
 assert containing==[pa,pb]
 dps=[m[1] for m in components if m[0]==0 and m[1]&meeting==m[1]]
 assert set(dps)=={da,db}
 p,q,r,s=[components[k] for k in [(pa,0),(pb,0),(0,da),(0,db)]]
 def delta(v,w):return tuple((x-y)%6 for x,y in zip(v,w))
 expected=lambda mask:{tuple(sign if mask>>j&1 else 0 for j in range(5)) for sign in [2,4]}
 assert delta(r,p) in expected(a) and delta(s,p) in expected(b)
 assert delta(r,p)==delta(q,s) and delta(s,p)==delta(q,r)
 seen.add((b,a))
assert seen==set(combinations([m for m in range(32) if m.bit_count()==3],2))
print('All 45 node pairs, opposite planes, both intermediate components, and signed corner differences verified independently.')
print('Boundary: rational-node search is not an algebraic-closure smoothness proof; witness offsets remain supplied inputs here.')
# Derive the implementation's half-cubic from the paper's PSL_2(F_5) triple orbit.
labels=[None,0,1,4,2,3]
group=set()
for a,b,c,d in product(range(5),repeat=4):
 if (a*d-b*c)%5!=1:continue
 image=[]
 for x in labels:
  num,den=(a,c) if x is None else ((a*x+b)%5,(c*x+d)%5)
  y=None if den==0 else num*pow(den,-1,5)%5
  image.append(labels.index(y))
 group.add(tuple(image))
assert len(group)==60
triples={tuple(sorted(p[i] for i in (0,1,2))) for p in group}
assert len(triples)==10
linear=[[1,0,1,0,0],[1,0,-1,0,0],[0,1,0,1,0],[0,1,0,-1,0],[-1,-1,0,0,1],[-1,-1,0,0,-1]]
def multiply(fs):
 out={(0,)*5:1}
 for f in fs:
  new={}
  for ex,co in out.items():
   for j,v in enumerate(f):
    if not v:continue
    e=list(ex);e[j]+=1;e=tuple(e)
    new[e]=new.get(e,0)+co*v
  out=new
 return out
p3={};g3={}
for i in range(6):
 for e,c in multiply([linear[i]]*3).items():p3[e]=p3.get(e,0)+c
for triple in triples:
 for e,c in multiply([linear[i] for i in triple]).items():g3[e]=g3.get(e,0)+c
actual0={e:2*c(0) for e,c in terms};actual1={e:2*(c(1)-c(0)) for e,c in terms}
clean=lambda d:{k:v for k,v in d.items() if v}
assert clean(p3)==clean(actual0) and clean(g3)==clean(actual1)
print('Exact polynomial coefficients: the code half-cubic is (p_3+t g_3)/2 for the stated label order and independently generated PSL_2(F_5) orbit.')
