"""Evaluate the signed dyadic modular function on the two oriented CM vertices."""

import argparse
import hashlib
import json
from pathlib import Path

from sage.all import EllipticCurve, GF, PolynomialRing

from fricke_seed_toric_dyadic import checkerboard_pairs
from fricke_seed_toric_evaluation_curve import sign_labels
from fricke_seed_toric_marking_formula import moments, read
from fricke_seed_toric_transport import Q, canonical_sign, coordinates

HERE = Path(__file__).resolve().parent


def compute():
    chart = read('fricke_seed_toric_cm_transport.json')
    model = read('fricke_seed_toric_miller_model.json')
    formula = read('fricke_seed_toric_marking_formula.json')
    blocks = read('fricke_seed_toric_dyadic.json')['projector_signed_blocks']
    labels = sign_labels(checkerboard_pairs(),blocks)
    F = GF(Q)
    ring = PolynomialRing(F,'X')
    base = F.extension(ring(chart['base_modulus']),'a')
    field = F.extension(ring(chart['extension_modulus']),'u')
    embedding = field(chart['base_generator_embedding'])
    sqrt2 = canonical_sign(base(2).sqrt())
    constant, linear = formula['sqrt_delta_in_F349_sqrt2']
    scale = constant + linear * sqrt2
    assert scale**2 == formula['delta']
    def embed(x):
        return x.polynomial()(embedding)
    W = PolynomialRing(base,'t')(formula['W_ascending'])
    outputs=[]
    for row,old in zip(chart['midpoints'],model['cm_fibres']):
        E=EllipticCurve(field,[embed(base(c)) for c in row['base_curve_a4_a6']])
        x1,x2,x12=map(field,row['basis16_x_P_R_P_plus_R'])
        P,R=E.lift_x(x1),E.lift_x(x2)
        if (P+R)[0]!=x12:
            R=-R
        assert (P+R)[0]==x12
        v,w=map(tuple,row['ordered_lines16'])
        block,sign=labels[v,w]
        omitted=((v[0]+w[0])%2,(v[1]+w[1])%2)
        x,signed=moments(P,R,labels)[omitted]
        observed=sign*signed[block]
        assert x==embed(base(old['X0_2_coordinate']))
        incoming,outgoing=map(base,row['endpoints47'])
        assert incoming+outgoing==base(old['s']) and incoming*outgoing==base(old['p'])
        matches=[]
        for index,candidate in enumerate(old['candidate_lifts']):
            t,val=base(candidate['t']),base(candidate['v'])
            y=val/(incoming-outgoing)
            assert y**2==(1-2*t*t)*(t-1)
            if observed==embed(scale*y*W(t)):
                matches.append((index,t,val,y))
        (index,t,val,y),=matches
        outputs.append({'candidate_index_zero_based':index,'t':coordinates(t,6),'v':coordinates(val,6),
                        'signed_y':coordinates(y,6),'oriented_moment':coordinates(scale*y*W(t),6)})
    analytic = read('fricke_seed_toric_cm_class_lifts.json')['selected_lifts']
    assert len(outputs) == len(analytic) == 2
    for direct, independent in zip(outputs, analytic):
        assert list(direct['t']) == independent['t']
        assert [(-c) % Q for c in direct['v']] == independent['v']
    return {'field':'F349[a]/H_plus(a)', 'sqrt2_in_base':coordinates(sqrt2,6),
            'cm_vertices':outputs,
            'inputs_sha256':{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest()
                for name in ('fricke_seed_toric_cm_transport.json','fricke_seed_toric_marking_formula.json',
                             'fricke_seed_toric_dyadic.json','fricke_seed_toric_miller_model.json',
                             'fricke_seed_toric_cm_class_lifts.json')}}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    raw=(json.dumps(compute(),sort_keys=True,indent=2)+'\n').encode()
    path=Path(__file__).with_suffix('.json')
    if args.check:
        if raw!=path.read_bytes():
            raise ValueError('Marked CM coordinates differ from replay')
        print('Both marked CM coordinates verified')
    else:
        path.write_bytes(raw)


if __name__=='__main__':
    main()
