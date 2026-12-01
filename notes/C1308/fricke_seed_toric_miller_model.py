"""Check the quotient model and the two marked CM fibres for Miller evaluation."""

import argparse
import hashlib
import json
from pathlib import Path

from sage.all import EllipticCurve_from_j, GF, PolynomialRing, classical_modular_polynomial
from sage.schemes.elliptic_curves.ell_finite_field import supersingular_j_polynomial

from fricke_seed_toric_dyadic import checkerboard_pairs
from fricke_seed_toric_evaluation_curve import sign_labels

HERE = Path(__file__).resolve().parent
Q = 349


def vector(a):
    return list(map(int,a.polynomial().padded_list(6)))


def read(name):
    return json.loads((HERE/name).read_bytes())


def compute():
    dyadic = read('fricke_seed_toric_dyadic.json')
    labels = sign_labels(checkerboard_pairs(),dyadic['projector_signed_blocks'])
    directions = {(0,1),(1,0),(1,1)}
    omitted = {}
    for (v,w),(block,_) in labels.items():
        a,b = (tuple(x%2 for x in r) for r in (v,w))
        line, = directions-{a,b}
        assert omitted.setdefault(block,line)==line
    assert len(omitted)==12 and all(list(omitted.values()).count(a)==4 for a in directions)

    base = GF(Q)
    ring = PolynomialRing(base,'j')
    row, = [r for r in read('fricke_seed_heegner_residue.json')['mod_349'] if r['sqrt77_residue']==135]
    plus,minus = (ring(row[key]) for key in ('plus_ascending','minus_ascending'))
    k=base.extension(plus,'a')
    R=PolynomialRing(k,'X')
    X=R.gen()
    ordinary=(plus*minus).change_ring(k).roots(multiplicities=False)
    phi47=classical_modular_polynomial(47)
    # An endpoint j-value can repeat at supersingular midpoints. Keep track of
    # how much of the divisor support requires distinguishing branches upstairs.
    xbase=PolynomialRing(base,'b').gen()
    k2=base.extension(xbase**2-2,'b')
    Y=PolynomialRing(k2,'Y').gen()
    ss=supersingular_j_polynomial(Q,use_cache=False).change_ring(k2).roots(multiplicities=False)
    equal, simple, distinct_counts=0,0,[]
    for midpoint in ss:
        fibre=Y.parent()(phi47(midpoint,Y))
        multiplicities=[int(m) for root,m in fibre.roots() if root in ss]
        assert sum(multiplicities)==48
        simple_count=multiplicities.count(1)
        distinct_counts.append(len(multiplicities))
        equal+=24*sum(m*(m-1)//2 for m in multiplicities)
        simple+=24*simple_count*(simple_count-1)//2
    node_sheets=len(ss)*27072
    chains=read('fricke_seed_heegner_chains.json')
    outputs=[]
    for i,record in enumerate(chains['results']):
        shift=0 if i==0 else chains['adjacent_minus_frobenius_exponent']
        def read_j(coeff):
            return k(coeff)**(Q**shift)
        root1=read_j(record['initial_j'])
        root2=read_j(record['chain2'][3]['j'])
        assert root1!=root2
        left=R(phi47(root1,X))
        right=R(phi47(root2,X))
        midpoint, = [j for j in ordinary if left(j)==right(j)==0]
        assert plus(midpoint)*minus(midpoint)==0 and (plus(midpoint)==0)!=(plus(root1)==0)
        fibre=R(phi47(midpoint,X))
        assert all(fibre.derivative()(r)!=0 for r in (root1,root2))
        total,product=root1+root2,root1*root2
        assert (fibre % (X**2-total*X+product)).is_zero()
        E=EllipticCurve_from_j(midpoint)
        assert E.a1()==E.a2()==E.a3()==0
        possible=[]
        for r in (X**3+E.a4()*X+E.a6()).roots(multiplicities=False):
            A,B=3*r,3*r*r+E.a4()
            parameter=1-A*A/(4*B)
            assert 64*(4*parameter-1)**3/parameter==midpoint
            dual_parameter=1-(-2*A)**2/(4*(A*A-4*B))
            neighbour=64*(4*dual_parameter-1)**3/dual_parameter
            if neighbour not in ordinary:
                possible.append((parameter,neighbour))
        (parameter,vertical),=possible
        candidates=[]
        for t in sorted(((1-2*X**2)**2-parameter).roots(multiplicities=False),key=vector):
            discriminant=(1-2*t*t)*(t-1)*(total*total-4*product)
            vs=(X**2-discriminant).roots(multiplicities=False)
            for v in sorted(vs,key=vector):
                assert v!=0
                candidates.append({'t':vector(t),'v':vector(v)})
        assert candidates
        outputs.append({'midpoint_j':vector(midpoint),'unordered_47_endpoints':sorted(map(vector,(root1,root2))),
                        's':vector(total),'p':vector(product),'vertical_2_neighbour':vector(vertical),
                        'X0_2_coordinate':vector(parameter),'candidate_lifts':candidates})
    assert outputs[0]['midpoint_j']!=outputs[1]['midpoint_j']
    return {'field':'F349[a]/H_plus(a)', 'rows_in_order':['positive vertex','adjacent negative vertex'],
            'cm_fibres':outputs, 'supersingular_chart':{'total_sheets':node_sheets,
            'same_47_endpoint_j':equal, 'two_simple_endpoint_roots':simple,
            'sheets_requiring_47_branch_data':node_sheets-simple,
            'range_of_distinct_47_endpoints':[min(distinct_counts),max(distinct_counts)]},
            'input_sha256':{n:hashlib.sha256((HERE/n).read_bytes()).hexdigest() for n in (
                'fricke_seed_toric_dyadic.json','fricke_seed_heegner_residue.json','fricke_seed_heegner_chains.json')}}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    raw=(json.dumps(compute(),sort_keys=True,indent=2)+'\n').encode()
    path=Path(__file__).with_suffix('.json')
    if args.check:
        if raw!=path.read_bytes():
            raise ValueError('CM evaluation model differs from replay')
        print('CM evaluation model verified')
    else:
        path.write_bytes(raw)


if __name__=='__main__':
    main()
