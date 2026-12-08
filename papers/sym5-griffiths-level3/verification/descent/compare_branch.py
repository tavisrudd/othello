#!/usr/bin/env python3
import json
from pathlib import Path
from branch_sieve import OUT,Bcoeff,hom,outside_square
r=json.loads((OUT/'branch_sieve.json').read_text());conditions=json.loads((OUT/'branch_conditions.json').read_text())
a=[tuple(map(int,x.split())) for x in (OUT/'branch_cpp.txt').read_text().splitlines()]
assert sorted(a)==sorted(map(tuple,r['residue_survivors']))
final=[x for x in a if outside_square(hom(Bcoeff,x[0],x[1]),conditions['S2'])]
assert sorted(final)==sorted(map(tuple,r['survivors']))==[(0,1,30,640),(1728,1,3,2024)]
print('PASS both enumerations agree on all 153 residue survivors and the two final CM invariants')
