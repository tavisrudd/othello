"""Exact rational sections, torsion fibres, reduction traces and rank comparisons."""
import json

from sage.all import EllipticCurve, GF, NumberField, PolynomialRing, QQ, ZZ


def section_checks():
    field = PolynomialRing(QQ, 's').fraction_field()
    s = field.gen()
    z = s*s
    d = z-5
    t = 6/(s-1)
    m = t*t+3*t+9
    v = PolynomialRing(field, 'v').gen()
    a, b = (-3*v-t-3)/m, ((t+3)*v+t)/m
    plane = t*(a**3+a*a*b-2*a*b*b-b**3)-3*a*b*(a+b)
    f = -plane-(3*a-t*b)*v/t**2
    q = t*((2*t+3)*v+t-3)/m
    y, w = (-(t+3)*v-t)/m, (-t*v+3)/m
    chord = (w+q*y) % (q*q-v)
    third = (chord[1]**2-f[2])/f[3] - (1-2*q[1]*q[0])/q[1]**2
    scale = 18*(z+3)/(s-1)
    x = scale**2*(f[3]*third+f[2]/3)
    h = -scale**3*f[3]*chord(third)
    assert x == 3*(s**4+22*s*s+96*s+153)
    assert h == 108*(s**4+8*s**3+30*s*s+88*s+81)
    curve = EllipticCurve(field, [-27*d**2*(z+3)*(z+27),
                                   54*d**3*(z+27)*(z*z+18*z-27)])
    point = curve(x,h)
    assert curve.discriminant() == 6**12*s**2*(z+27)**2*d**6
    rows = {}
    for n in [1,2,3,4,5,6,7,8,9,10,12]:
        numerator = curve.division_polynomial(n, x).numerator()
        # Even division polynomials can include 2-torsion factors. Use x(nP)
        # independently on every good candidate and compare rational zero sets.
        roots = sorted(a for a in numerator.roots(QQ, multiplicities=False)
                       if curve.discriminant()(a))
        poles = sorted(a for a in (n*point)[0].denominator().roots(QQ, multiplicities=False)
                       if curve.discriminant()(a))
        assert roots == poles == ([-3] if n % 3 == 0 else [])
        rows[str(n)] = [str(a) for a in roots]
    named = EllipticCurve(QQ, [-9,9])
    examples = []
    for value in [3,-3]:
        point_small = named(x(value)/144, h(value)/1728)
        multiple = 3*point_small
        assert (not multiple) == (value == -3)
        examples.append([value, str(point_small), str(multiple)])
    return {'good_rational_torsion_zeros': rows, 'at_opposite_parameters': examples}


def surface_traces(p, n):
    field = GF(p**n, name='k')
    cardinality = int(field.order())
    chi = {x: 0 if not x else 1 if x.is_square() else -1 for x in field}
    # At 0 and infinity the untwisted nodal fibres give the split-tangent signs.
    total = [chi[field(864*54*(-125)*27*(-27))] + chi[field(864*54)], 0]
    for z in field:
        if z == 0 or z == -27 or z == 5:
            continue
        d = z-5
        a, b = -27*d*d*(z+3)*(z+27), 54*d**3*(z+27)*(z*z+18*z-27)
        ap = -sum(chi[x**3+a*x+b] for x in field)
        assert ap == cardinality+1-EllipticCurve(field,[a,b]).cardinality()
        total[0] += ap
        total[1] += ap*chi[z]
    return [-QQ(i)/cardinality for i in total]


def rank_bounds():
    rows = []
    for p in (7,13):
        one, two = surface_traces(p,1), surface_traces(p,2)
        u = one[1]-2
        assert one[0] == 0 and two[0] == 2
        assert two[1] == u*u and two[1] != one[1]**2
        square_class = ZZ((u*u-4)*p*p).squarefree_part()
        rows.append({'p':p, 'first_moments':list(map(str,one)), 'second_moments':list(map(str,two)),
                     'twist_transcendental_trace':str(u), 'discriminant_class':int(square_class)})
    assert [r['discriminant_class'] for r in rows] == [-6,-3]
    return rows


def named_comparison():
    x = PolynomialRing(QQ, 'x').gen()
    field = NumberField(x**3-9*x+9,'a')
    root = EllipticCurve(QQ, [-9,9])
    assert root.cremona_label() == '324c1' and root.rank(proof=True) == 1
    point = root(-3,3)
    assert (3*point)[0] == -QQ(8)/9
    assert field.discriminant() == 81 and field.class_number(proof=True) == 1
    assert all(len(field.primes_above(p)) == 1 for p in (2,3))
    assert root.conductor() == 324 and root.root_number() == -1
    a = -28623928991398919165500467001947502452240040593445344054331428726899413
    b = (16366380970220279630250861194633604823688757308892533348*10**50
         + 75693440181143871885452358966522018914326964558817)
    record = EllipticCurve(QQ, [1,0,0,a,b])
    assert record.discriminant() % 29 and record.ap(29) == -10
    return {'division_field_discriminant':81, 'class_number':1,
            'rank_324c1':1, 'record_curve_trace_at_29':-10}


if __name__ == '__main__':
    print(json.dumps({'sections':section_checks(), 'surface_traces':rank_bounds(),
                      'named_curves':named_comparison()}, sort_keys=True, indent=2))
