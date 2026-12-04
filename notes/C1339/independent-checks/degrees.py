#!/usr/bin/env python3
"""Independent Cauchy--Binet expansion of pole degrees; no wall counter imports."""
from itertools import permutations, combinations
from pathlib import Path
import argparse
parser=argparse.ArgumentParser()
parser.add_argument("--packet",type=Path,default=Path.cwd(),help="extracted manuscript root (default: current directory)")
packet=parser.parse_args().packet.resolve()
import lzma
P=packet
perms=list(permutations(range(4)))
parity=lambda p: (-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
cache={}
for name,scale1,scale2 in [('ZZ',36,36),('ZW',36,12),('WW',12,12)]:
 for mask in range(32):
  degrees=[]
  for omit in range(5):
   rows=[j for j in range(5) if j!=omit]
   left=[[scale1*(1+(i==j)) for j in rows] for i in rows]
   signs=[1-2*((mask>>i)&1) for i in rows]
   right=[[scale2*(int(i==j)+signs[i]*signs[j]) for j in range(4)] for i in range(4)]
   val=0
   for p in perms:
    for selected in combinations(range(4),2):
     term=parity(p)
     for i in range(4): term*= (left if i in selected else right)[i][p[i]]
     val+=term
   assert val%81==0
   degrees.append(val//81)
  cache[name,mask]=degrees
rows=0
with lzma.open(P/'verification/data/full-anchors.txt.xz','rt') as f:
 for line in f:
  words=line.split()
  assert list(map(int,words[5:10]))==cache[words[1],int(words[3])]
  rows+=1
assert rows==11520
print('Independent Gram/Cauchy--Binet pole degrees agree on all 11,520 rows.')
print('No supplied degrees, wall crossings, normals or orbit reductions used to compute degrees.')
