"""Test elliptic Kummer localizations of exact K-rational points.

Input is a JSON list of points on the certified minimal model. Each point has
``x`` and ``y`` arrays [rational, rational], representing x0+x1*sqrt(94), or
``{"infinity": true}``. Seven-localization is tested on 4P; the two primes
above 349 are tested on 50P. Local controls are p-adic points, not global
Mordell--Weil witnesses.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path

from sage.all import EllipticCurve, GF, PolynomialRing, QQ, Qp, QuadraticField
from fricke_seed_product_order import canonical_json

HERE = Path(__file__).resolve().parent


def compute(points):
    source = (HERE/'fricke_seed_quadratic_rank.json').read_bytes()
    data = json.loads(source)
    K = QuadraticField(94,'a')
    a = K.gen()
    def element(pair):
        return K(QQ(pair[0]))+a*QQ(pair[1])
    E = EllipticCurve(K,[element(row) for row in data['minimal_ainvs_ascending_in_sqrt94']])
    primes7 = K.primes_above(7)
    assert len(primes7) == 1 and primes7[0].residue_class_degree() == 2
    primes349 = {int(pr.residue_field()(a)):pr for pr in K.primes_above(349)}
    assert set(primes349) == {73,276}

    def exact_nonzero(point, multiplier, prime):
        result = multiplier*point
        if result.is_zero():
            return False
        x,y = result[0],result[1]
        if x.valuation(prime) < 0:
            return False
        if y.valuation(prime) < 0:
            raise ArithmeticError('Insufficient integral reduction')
        residue = prime.residue_field()
        xx,yy = residue(x),residue(y)
        aa = [residue(c) for c in E.ainvs()]
        dx = aa[0]*yy-3*xx*xx-2*aa[1]*xx-aa[3]
        dy = 2*yy+aa[0]*xx+aa[2]
        if dx == dy == 0:
            raise ArithmeticError('Multiple has singular reduction')
        return True

    def exact_tests(point):
        return {'seven_nonzero':exact_nonzero(point,4,primes7[0]),
                '349_nonzero':{str(r):exact_nonzero(point,50,prime)
                               for r,prime in sorted(primes349.items())}}

    # The prescribed 3-isogeny becomes an endomorphism after conjugation.
    conjugate = EllipticCurve(K,[c.galois_conjugate() for c in E.ainvs()])
    x = PolynomialRing(K,'x').gen()
    kernel = element(data['kernel_x_ascending_in_sqrt94'])
    phi = E.isogeny(x-kernel)
    fricke = phi.codomain().isomorphism_to(conjugate)*phi
    def pi(point):
        image = fricke(point)
        return E([c.galois_conjugate() for c in image])

    global_results = []
    for row in points:
        point = E(0) if row.get('infinity') else E(element(row['x']),element(row['y']))
        other = pi(point)
        assert pi(other) == 3*point
        values, transformed = exact_tests(point),exact_tests(other)
        assert values['seven_nonzero'] == transformed['seven_nonzero']
        assert values['349_nonzero']['73'] == transformed['349_nonzero']['276']
        assert values['349_nonzero']['276'] == transformed['349_nonzero']['73']
        global_results.append({'point':values,'fricke_point':transformed,
                               'fricke_square_checked':True})

    def local_control(p, branch, x0):
        Q = Qp(p,prec=30)
        if p == 7:
            ring = PolynomialRing(Q,'T')
            field = Q.extension(ring.gen()**2-94,names='a')
            root = field.gen()
            multiplier = 4
        else:
            field = Q
            root = Q(94).sqrt()
            if int(root.residue()) != branch:
                root = -root
            assert int(root.residue()) == branch
            multiplier = 50
        curve = EllipticCurve(field,[field(QQ(row[0]))+root*field(QQ(row[1]))
                                     for row in data['minimal_ainvs_ascending_in_sqrt94']])
        xx = field(x0)
        rhs = xx**3+curve.a2()*xx**2+curve.a4()*xx+curve.a6()
        assert rhs.is_square()
        yy = rhs.sqrt()
        point = curve(xx,yy)
        def test(P):
            multiple = multiplier*P
            if multiple.is_zero() or multiple[0].valuation() < 0:
                return False
            X,Y = multiple[0],multiple[1]
            assert X.precision_absolute() > 0 and Y.precision_absolute() > 0
            xr,yr = X.residue(),Y.residue()
            aa = [c.residue() for c in curve.ainvs()]
            dx = aa[0]*yr-3*xr*xr-2*aa[1]*xr-aa[3]
            dy = 2*yr+aa[0]*xr+aa[2]
            assert dx != 0 or dy != 0
            return True
        assert test(point) and not test(7*point)
        return {'prime':p,'sqrt94_residue':branch,'control_x':x0,
                'positive_nonzero':True,'seven_multiple_nonzero':False}
    controls = [local_control(7,None,0),local_control(349,73,0),local_control(349,276,3)]
    return {'schema':1,'curve_source_sha256':sha256(source).hexdigest(),
            'local_controls':controls,'global_results':global_results}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--points',type=Path)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    if args.points and args.check:
        parser.error('--check uses the deterministic local controls only')
    points=json.loads(args.points.read_text()) if args.points else []
    output=canonical_json(compute(points))
    if args.check:
        if output != Path(__file__).with_suffix('.json').read_bytes():
            raise SystemExit('Point local certificate differs from replay')
        print('Point local certificate verified')
    else:
        print(output.decode(),end='')


if __name__=='__main__':main()
