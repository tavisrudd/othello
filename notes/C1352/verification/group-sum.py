"""Exact binary group-law evaluation of the reconstructed graph sum."""
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path

a, b = -1815, -29282
P = F(209,4), F(1089,8)
def plus(P,Q):
    if P is None: return Q
    if Q is None: return P
    x,y = P
    u,v = Q
    if x == u and y == -v: return None
    slope = (3*x*x+a)/(2*y) if P==Q else (v-y)/(u-x)
    new_x = slope*slope-x-u
    return new_x, slope*(x-new_x)-y

ans = None
for bit in format(216,'b'):
    ans=plus(ans,ans)
    if bit=='1': ans=plus(ans,P)
x,y=ans
assert y*y==x**3+a*x+b
point97=[v.numerator*pow(v.denominator,-1,97)%97 for v in ans]
expected=json.loads(Path(__file__).with_name("residue.json").read_text())["cm_point"]
assert point97==expected
# Unambiguous token serialization in signed lowercase hexadecimal; no 4,300-digit limitation.
words=[format(k,'x') for v in ans for k in [v.numerator,v.denominator]]
print(json.dumps(dict(multiplier=216,point_mod_97=point97,
                      coordinate_bits=[k.bit_length() for v in ans for k in [v.numerator,v.denominator]],
                      sha256_signed_hex_lines=sha256(('\n'.join(words)+'\n').encode()).hexdigest()),
                 sort_keys=True,indent=2))
