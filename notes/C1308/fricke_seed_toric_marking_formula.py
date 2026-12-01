"""Recover signed dyadic coordinates from the abscissas of order-sixteen torsion."""

import argparse
import hashlib
import json
from pathlib import Path

from sage.all import EllipticCurve, GF, PolynomialRing, prod

from fricke_seed_toric_dyadic import checkerboard_pairs, projective_lines
from fricke_seed_toric_evaluation_curve import sign_labels
from fricke_seed_toric_transport import Q, canonical_sign, coordinates, short_model

HERE = Path(__file__).resolve().parent


def read(name):
    return json.loads((HERE/name).read_bytes())


def moments(P, R, labels):
    """Signed cubic moments, one for each block in a chosen torsion frame."""
    E = P.curve()
    assert all(a==0 for a in E.a_invariants()[:3])
    roots = {(i,j):(8*(i*P+j*R))[0] for i,j in [(1,0),(0,1),(1,1)]}
    sums = {}
    for line in projective_lines(16):
        i,j = line
        point = i*P + j*R
        sums[line] = sum((m*point)[0] for m in (1,3,5,7))
    rows = {}
    for omitted,r in roots.items():
        A,B = 3*r,3*r*r+E.a4()
        x = 1-A*A/(4*B)
        scale = 2*(1-x)/A
        assert scale**2*B == 1-x
        traces = {line:scale*(value-4*r) for line,value in sums.items()}
        signed = {}
        for (v,w),(block,sign) in labels.items():
            # The missing two-line is the sum of the two marked two-lines.
            if ((v[0]+w[0])%2,(v[1]+w[1])%2) != omitted:
                continue
            signed[block] = signed.get(block,0) + sign*traces[v]**2*traces[w]
        assert len(signed) == 4
        rows[omitted] = (x,signed)
    return rows


def sample_nodes(labels):
    data = read('fricke_seed_toric_transport.json')
    F = GF(Q)
    X = PolynomialRing(F,'X').gen()
    base = F.extension(X**2-2,'t')
    large = F.extension(X.parent()(data['field_moduli']['16']),'v')
    t = canonical_sign(large(2).sqrt())
    twist = next(base.gen()+i for i in range(Q) if not (base.gen()+i).is_square())

    def descend(value):
        a,b = (value+value**Q)/2,(value-value**Q)/(2*t)
        assert a**Q==a and b**Q==b
        return base([a.polynomial()[0],b.polynomial()[0]])

    samples=[]
    for j,row in zip(data['nodes'],data['basis_x_coordinates_P_R_P_plus_R']['16']):
        short = short_model(base(j),twist)
        E = EllipticCurve(large,[a.polynomial()(t) for a in (short.a4(),short.a6())])
        a,b,c = map(large,row)
        P,R = E.lift_x(a),E.lift_x(b)
        if (P+R)[0]!=c:
            R=-R
        assert (P+R)[0]==c
        instance = moments(P,R,labels)
        samples.append([(descend(x),{b:descend(d) for b,d in signed.items()})
                        for x,signed in instance.values()])
    return base,samples


def compute():
    blocks = read('fricke_seed_toric_dyadic.json')['projector_signed_blocks']
    labels = sign_labels(checkerboard_pairs(),blocks)
    base,samples=sample_nodes(labels)
    F = GF(Q)
    ring = PolynomialRing(base,'X')
    X = ring.gen()
    values={}
    for row in samples:
        for x,signed in row:
            assert x not in values
            values[x] = prod(X-d**2 for d in signed.values()).list()
    assert len(values)==87
    t = PolynomialRing(F,'t').gen()
    candidate_x=(1-2*t**2)**2
    coefficients=[]
    for k in range(5):
        bound=6*(4-k)
        nodes=list(values)[:bound+1]
        f=ring.lagrange_polynomial([(x,values[x][k]) for x in nodes])
        assert all(f(x)==v[k] for x,v in values.items())
        assert all(c**Q==c for c in f.list())
        coefficients.append(t.parent()([c.polynomial()[0] for c in f.list()]))
    K=t.parent().fraction_field()
    Z=PolynomialRing(K,'Z').gen()
    polys=sum(c(candidate_x)*Z**i for i,c in enumerate(coefficients))
    branch=(1-2*t*t)*(t-1)
    choices=[]
    for root,m in polys.roots():
        if root.denominator()!=1:
            continue
        ratio,rem=t.parent()(root.numerator()).quo_rem(branch)
        if rem or not ratio:
            continue
        delta=ratio.leading_coefficient()
        ok,W=(ratio/delta).is_square(root=True)
        if ok:
            choices.append((int(delta),W.monic()))
    assert len(choices)==1, (polys.factor(),choices)
    delta,W=choices[0]
    # Fix a common model orientation over F349^2.
    scale=canonical_sign(base(delta).sqrt())
    local=[]
    for row in samples:
        blocks_out={}
        for x,signed in row:
            at_x=[a for a,m in ((1-2*X**2)**2-x).roots()]
            for b,d in signed.items():
                options=[a for a in at_x if d**2==delta*branch(a)*W(a)**2]
                assert len(options)==1 and W(options[0])!=0
                a=options[0]
                y=d/(scale*W(a))
                assert y*y==branch(a)
                blocks_out[b] = [coordinates(a,2),coordinates(y,2)]
        assert len(blocks_out)==12
        local.append([blocks_out[i] for i in range(12)])
    return {'delta':delta, 'W_ascending':list(map(int,W.list())),
            'sqrt_delta_in_F349_sqrt2':coordinates(scale,2),
            'quartic_coefficients_in_x_ascending':[list(map(int,c.list())) for c in coefficients],
            'positive_signed_block_t_y_by_transport_midpoint':local,
            'interpolation_fibres':len(values),
            'input_sha256':{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest()
                            for name in ('fricke_seed_toric_transport.json','fricke_seed_toric_dyadic.json')}}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    raw=(json.dumps(compute(),sort_keys=True,separators=(',',':'))+'\n').encode()
    path=Path(__file__).with_suffix('.json')
    if args.check:
        if raw!=path.read_bytes():
            raise ValueError('Signed marking formula differs from replay')
        print('Signed level-16 marking formula verified')
    else:
        path.write_bytes(raw)


if __name__=='__main__':
    main()
