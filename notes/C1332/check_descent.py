"""Exact bounded test of residual line descent and a local arithmetic example."""
import argparse
import hashlib
import json
from pathlib import Path

P = 5

def rank(rows):
    a = [[x % P for x in row] for row in rows]
    r = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        z = pow(a[r][j], -1, P)
        a[r] = [x*z % P for x in a[r]]
        for i in range(len(a)):
            if i != r:
                z = a[i][j]
                a[i] = [(x-z*y) % P for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r

def calculate():
    reps = [(1, t) for t in range(P)] + [(0, 1)]
    vecs = [(a, b) for a in range(P) for b in range(P) if a or b]
    def extend(f, v):
        a, b = v
        t, rep = (a, (1, b*pow(a,-1,P)%P)) if a else (b, (0,1))
        return pow(t,3,P)*f[reps.index(rep)] % P
    ev = [[pow(x,3-i,P)*pow(y,i,P)%P for x,y in reps] for i in range(4)]
    def moment(f):
        return [sum(extend(f,v)*v[i] for v in vecs)%P for i in range(2)]
    basis = [[int(i==j) for i in range(6)] for j in range(6)]
    moments = [moment(f) for f in basis]
    assert rank(ev)==4 and rank(moments)==2
    assert all(moment(f)==[0,0] for f in ev)
    checked = 0
    for a in range(P):
      for b in range(P):
       for c in range(P):
        for d in range(P):
         det = (a*d-b*c)%P
         if not det:
            continue
         inv = pow(det,-1,P)
         def act(f):
            return [det**2*extend(f,((d*x-b*y)*inv%P,(-c*x+a*y)*inv%P))%P for x,y in reps]
         assert rank(ev+[act(f) for f in ev])==4
         for f in basis:
            x,y = moment(f)
            assert moment(act(f)) == [det**2*(a*x+b*y)%P,det**2*(c*x+d*y)%P]
         checked += 1
    counts = {}
    for q in (3,5):
        direct = 1+sum((y*y+y-x*x*x+x)%q==0 for x in range(q) for y in range(q))
        character = 1+sum(1+(0 if (z:=(1+4*(x*x*x-x))%q)==0 else (1 if pow(z,(q-1)//2,q)==1 else -1)) for x in range(q))
        assert direct==character
        counts[str(q)] = {'points':direct, 'trace':q+1-direct}
    # General Weierstrass invariants for [a1,a2,a3,a4,a6]=[0,0,1,-1,0].
    b2,b4,b6,b8 = 0,-2,1,-1
    c4,c6 = b2*b2-24*b4, -b2**3+36*b2*b4-216*b6
    disc = -b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6
    assert (c4,c6,disc)==(48,-216,37)
    split = pow((-c6)%37,18,37)==1
    assert not split
    scalar = -37**2
    x, valuation = scalar-1,0
    while x%5==0:
        x//=5
        valuation+=1
    assert valuation==1
    assert counts['3']['trace']==-3 and counts['5']['trace']==-2
    assert pow((counts['3']['trace']**2-12)%5,2,5)==4
    assert pow(3,2,5)==4
    return {'schema':1,'ell':5,'curve':[0,0,1,-1,0],
      'representation':{'group_elements_checked':checked,'evaluation_rank':rank(ev),'moment_rank':rank(moments),'all_equivariance_checks':True},
      'arithmetic':{'c4':c4,'c6':c6,'discriminant':disc,'counts':counts,'bad_prime':37,'split_multiplicative':split,'invariant_frobenius':scalar,'v5_frobenius_minus_one':valuation},
      'ordinary':{'unit_root_mod5':3,'unit_root_order':4,'plus_dimension':2,'formal_chi_inertia_exponent':3,'formal_theta_inertia_exponent':2,'formal_character_field_ramification':2,'formal_character_field_residue_degree':2}}

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    args = parser.parse_args()
    target = Path(__file__).with_name('descent-certificate.json')
    content = json.dumps(calculate(),indent=2,sort_keys=True)+'\n'
    if args.check:
        assert target.read_text()==content
        print('Certificate replay passed: 480 matrices, two point-count methods, local arithmetic.')
    else:
        target.write_text(content)
        print('Certificate generated.')
