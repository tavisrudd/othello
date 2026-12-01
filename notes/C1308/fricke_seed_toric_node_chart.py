"""Separate all 47-line markings above the supersingular nodes by a kernel-polynomial value."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from sage.all import EllipticCurve, GF, PolynomialRing

from fricke_seed_toric_transport import Q, canonical_sign, coordinates, short_model

HERE = Path(__file__).resolve().parent


def compute():
    raw=(HERE/'fricke_seed_toric_transport.json').read_bytes()
    data=json.loads(raw)
    F=GF(Q)
    X=PolynomialRing(F,'X').gen()
    base=F.extension(X**2-2,'t')
    large=F.extension(X.parent()(data['field_moduli']['47']),'v')
    t=canonical_sign(large(2).sqrt())
    twist=next(base.gen()+c for c in range(Q) if not (base.gen()+c).is_square())
    rows=[]
    markings=[]
    for j_code,basis in zip(data['nodes'],data['basis_x_coordinates_P_R_P_plus_R']['47']):
        j=base(j_code)
        kappa=j/(1728-j)
        universal=EllipticCurve(base,[3*kappa,2*kappa])
        short=short_model(j,twist)
        scale=universal.a6()*short.a4()/(universal.a4()*short.a6())
        assert universal.a4()==scale**2*short.a4() and universal.a6()==scale**3*short.a6()
        prime_to_scalar=EllipticCurve(large,[short.a4().polynomial()(t),short.a6().polynomial()(t)])
        x,y,z=(large(row) for row in basis)
        P,R=prime_to_scalar.lift_x(x),prime_to_scalar.lift_x(y)
        if (P+R)[0]!=z:
            R=-R
        assert (P+R)[0]==z
        factorization=universal.division_polynomial(47).monic().factor()
        factors=[f for f,m in factorization if m==1 and f.degree()==23]
        assert len(factors)==48
        rows.append(factors)
        # Use slopes 0,...,46,infinity as in the marked Brandt representation.
        scale=scale.polynomial()(t)
        markings.append([scale*(a*P+R)[0] for a in range(47)]+[scale*P[0]])

    # A base-field constant keeps the generator equivariant for 349-Frobenius.
    # Checking all 48 values at each of the 29 midpoints certifies this choice.
    for c in range(Q):
        if all(len({f(base(c)) for f in row})==48 for row in rows):
            break
    else:
        raise ArithmeticError('No separating rational specialization')
    labels=[]
    for row,abscissas in zip(rows,markings):
        values=[]
        for x in abscissas:
            # Frobenius squared cycles through all 23 nonzero abscissas on the line.
            norm=(large(c)-x)**((Q**46-1)//(Q**2-1))
            a,b=(norm+norm**Q)/2,(norm-norm**Q)/(2*t)
            assert a**Q==a and b**Q==b
            values.append(base([a.polynomial()[0],b.polynomial()[0]]))
        assert set(values)=={f(base(c)) for f in row}
        labels.append([coordinates(v,2) for v in values])
    return {'base':'F349[t]/(t^2-2)', 'curve':'y^2=x^3+3*k*x+2*k, k=j/(1728-j)',
            'kernel_evaluation_argument':c,'labels_by_transport_node_and_slope':labels,
            'transport_sha256':sha256(raw).hexdigest()}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--check',action='store_true')
    args=p.parse_args()
    raw=(json.dumps(compute(),sort_keys=True,separators=(',',':'))+'\n').encode()
    path=Path(__file__).with_suffix('.json')
    if args.check:
        if raw!=path.read_bytes():
            raise ValueError('Normalized node labels differ from replay')
        print('All marked 47-line node labels verified')
    else:
        path.write_bytes(raw)


if __name__=='__main__':
    main()
