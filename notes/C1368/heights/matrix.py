"""Local height coefficients in the three absolute family frames."""
import json
import re
from fractions import Fraction as Q
from pathlib import Path

root = Path(__file__).resolve().parent
native = (root/'local.txt').read_text()
tate = (root.parent/'tate19'/'native.txt').read_text()
corners = (root.parent/'tate19'/'corners-native.txt').read_text()
z, w, u = Q(-171), Q(-81,19), Q(3)
assert z*w == 729 and (w-5)/((3*u/z)**2*(z-5)) == -z/9
assert [z-5,w-5,z+27,w+27] == [-176,Q(-176,19),-144,Q(432,19)]
assert 'minor,204,3\n' in tate and 'secants,10,45,no_collinear_triples=1' in tate
assert len(re.findall(r'^corner,', corners, re.M)) == 45
assert len(re.findall(r'^plane19,', corners, re.M)) == 15
order = 7680
ternary = []
for name, t_order, norm in [('AA',2,1),('BB',4,243)]:
    val = Q(2*537477120*t_order,6*norm)
    height = val/order
    assert f'ternary {name} order={val} height/log3={height}' in native
    ternary.append(height)

# Geometric signed wall counts, transported through the labelled charts.
counts = [6356992,14319616,13910016,6455296,1392640]
geometric = json.loads((root.parent.parent/'C1349'/'tate29'/'corners.json').read_text())
assert counts == geometric['U_k']
weighted = sum(2**k * count for k, count in enumerate(counts,1))
relative = Q(weighted,4*243)*Q(4*2,32)
bb_mean = Q(-order*82080,243)
identity = bb_mean-relative
assert relative == Q(253952,3) and identity == -2678784
table = {2:(0,0,0),3:(ternary[0],0,ternary[1]),11:(0,0,0),19:(0,0,bb_mean/order)}
print(json.dumps({'local_height_over_log_p_AA_AB_BB': {p:list(map(str,row)) for p,row in table.items()},
                  'other_primes':['0','0','0'],'tate19_identity_BB':str(identity),
                  'tate19_relative_BB':str(relative)}, indent=2, sort_keys=True))
