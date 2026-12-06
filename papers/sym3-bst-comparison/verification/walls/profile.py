"""Signed addition boxes and the periodic valuation profile at the I4 cusp."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import gcd, ceil, floor
import json

from quadrature import cross, dot, reference_weights, sub, torus_weights


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def scale(k,a):
    return tuple(k*x for x in a)


def edges():
    result = []
    for vertex in product((-1,1), repeat=3):
        if vertex[0]*vertex[1]*vertex[2] != 1:
            continue
        for j in range(3):
            k = (j+1)%3
            if vertex[j] != 1:
                continue
            d = [0,0,0]
            d[j], d[k] = -2*vertex[j], 2*vertex[k]
            result.append((vertex,tuple(d)))
    assert len(result)==6
    return result


def canonical_box(b,d,e):
    axes = []
    for v in (d,e):
        if next(i for i in v if i) < 0:
            b = add(b,v)
            v = scale(-1,v)
        axes.append(v)
    return (tuple(i%4 for i in b), *sorted(axes))


def boxes():
    signed = Counter()
    for perm in permutations(range(3)):
        parity = (-1)**sum(x>y for i,x in enumerate(perm) for y in perm[i+1:])
        for eps in product((-1,1),repeat=3):
            chi = parity*eps[0]*eps[1]*eps[2]
            def transform(v):
                return tuple(v[j]*s for j,s in zip(perm,eps))
            for b,d in edges():
                for c,e in edges():
                    base, other = add(b,transform(c)), transform(e)
                    if not any(cross(d, other)):
                        continue
                    for inv in (-1,1):
                        key = canonical_box(scale(inv,base),scale(inv,d),scale(inv,other))
                        signed[key] += chi
    return {key: val for key,val in signed.items() if val}


def wall_groups(signed):
    result = defaultdict(list)
    for (b,d,e), coeff in signed.items():
        cr = cross(d,e)
        index = gcd(*cr)
        n = tuple(v//index for v in cr)
        if next(x for x in n if x)<0:
            n = scale(-1,n)
        i,j = next((i,j) for i in range(3) for j in range(i+1,3) if d[i]*e[j]!=d[j]*e[i])
        result[n].append((b,d,e,coeff*index,i,j))
    return result


def multiplicity(point,rectangles):
    weight = 0
    for b,d,e,m,i,j in rectangles:
        # Enumerate every lift of the query in the bounding box of this tile.
        lifts = []
        for x,origin,h,k in zip(point,b,d,e):
            lo = origin + min(0,h)+min(0,k)
            hi = origin + max(0,h)+max(0,k)
            lifts.append(range(ceil((lo-x)/4),floor((hi-x)/4)+1))
        det = d[i]*e[j]-d[j]*e[i]
        for shift in product(*lifts):
            w = sub(add(point,scale(4,shift)),b)
            u,v = (w[i]*e[j]-w[j]*e[i])/det, (d[i]*w[j]-d[j]*w[i])/det
            if not (0<=u<=1 and 0<=v<=1 and add(scale(u,d),scale(v,e))==w):
                continue
            assert 0<u<1 and 0<v<1, "path meets the boundary of a box"
            weight += m
    return weight


def curvature(base,target,groups):
    """Valuation at target minus its affine extrapolation from base."""
    delta = sub(target,base)
    correction = F(0)
    for n,rectangles in groups.items():
        start,end = dot(n,base),dot(n,target)
        assert start%2 != 0
        for k in range(floor(min(start,end)/2)+1,ceil(max(start,end)/2)):
            lam = (2*k-start)/(end-start)
            p = add(base,scale(lam,delta))
            correction -= (1-lam)*abs(end-start)*multiplicity(p,rectangles)
    return correction


def profile(base, points, groups):
    grad = []
    for j in range(3):
        wrap = tuple(t+(4 if i==j else 0) for i,t in enumerate(base))
        grad.append(-curvature(base,wrap,groups)/4)
    vals = {x: curvature(base,x,groups)+dot(grad,sub(x,base)) for x in points}
    origin = vals[(0,0,0)]
    return {x: v-origin for x,v in vals.items()}


def main():
    ws,cells = torus_weights()
    reference,_ = reference_weights()
    assert sum(reference.values())==8 and all(x>0 for x in ws.values())
    assert all(sum(w*p[i] for p,w in reference.items())==8 for i in range(3))
    assert sum(ws.values())==1
    signed = boxes()
    groups = wall_groups(signed)
    def calc(nums,den):
        return profile(tuple(F(n,den) for n in nums),ws,groups)
    first = calc((11,37,89),149)
    assert first==calc((101,41,17),211)
    mean = sum(w*first[x] for x,w in ws.items())
    assert mean == -576
    print(json.dumps({"edges":edges(),"signed_tiles":len(signed),
                      "normal_directions":sorted(groups),"cells_per_cube":cells,
                      "profile":[[list(map(str,x)),str(ws[x]),str(first[x])] for x in sorted(ws)],
                      "identity_normalized_mean":str(mean)}, indent=2))


if __name__=="__main__":
    main()
