"""Enclose the relative regulator quotient and bound its rational recovery denominator."""

import json

from sage.all import (ComplexBallField, EllipticCurve, Matrix, QQ, RealBallField, ZZ, factorial,
                      pari, set_random_seed, zero_matrix)

from selmer_descent_rows import HERE, Marking


def archimedean_blocks(sigma, conjugation, step):
    """Group embeddings into the infinite places of the fixed field of sigma^step."""
    places = []
    seen = set()
    for i in range(len(sigma)):
        if i in seen:
            continue
        orbit = set()
        j = i
        while j not in orbit:
            orbit.add(j)
            for _ in range(step):
                j = sigma[j]
        block = orbit | {conjugation[t] for t in orbit}
        places.append((block, len(block)//len(orbit)))
        seen.update(block)
    return places


def inclusion(smaller, larger):
    # Weighted logarithms have sum zero. Use the chart omitting the last place.
    rows = []
    for block, weight in larger[:-1]:
        j, = [i for i, (source, _) in enumerate(smaller) if block <= source]
        ratio = QQ(weight)/smaller[j][1]
        rows.append([ratio*(int(i == j)-int(j == len(smaller)-1))
                     for i in range(len(smaller)-1)])
    return Matrix(QQ, rows)


def class_number_bound(degree, complex_places, discriminant):
    # Minkowski gives a representative of each ideal class below this norm.
    bound = ZZ(((QQ(4)/3)**complex_places * factorial(degree) / ZZ(degree)**degree
                * (discriminant.isqrt()+1)).ceil())
    # The ideal counts at each norm are at most the degree-fold divisor function.
    return bound * (1+bound.nbits())**(degree-1)


def certificate():
    set_random_seed(0)
    marked = Marking(EllipticCurve([0, -1, 0, -77, 289]))
    polynomial = marked.field.defining_polynomial()
    nf = pari.nfinit(pari(polynomial))
    real_field = RealBallField(4096)
    complex_field = ComplexBallField(real_field.precision())
    roots = polynomial.roots(ring=complex_field, multiplicities=False)
    assert len(roots) == 48

    def match(z):
        i, = [i for i, x in enumerate(roots) if x.overlaps(z)]
        return i

    sigma = [match(marked.conjugates[1].polynomial()(x)) for x in roots]
    conjugation = [match(x.conjugate()) for x in roots]
    K, M2, M3, M = [archimedean_blocks(sigma, conjugation, step) for step in (1, 2, 3, 6)]
    assert [[w for _, w in places].count(1) for places in (K, M2, M3, M)] == [2, 2, 6, 6]
    assert [len(v) for v in (K, M2, M3, M)] == [5, 9, 15, 27]

    log_columns = []
    radius_sum = ZZ(0)
    for vector in json.loads((HERE / "selmer_unit_coordinates.json").read_text()):
        value = nf.nfbasistoalg(pari.Col([ZZ(x) for x in vector])).lift()
        function = polynomial.parent()(list(reversed(value.Vec().python())))
        logs = [abs(function(x)).log() for x in roots]
        upper = max(abs(v).upper() for v in logs)
        radius_sum += 2*ZZ(upper.ceil())
        for indices in (list(range(48)), sigma):
            column = [weight*logs[indices[min(block)]] for block, weight in M]
            assert sum(column).contains_zero()
            log_columns.append(column[:-1])
    logs = Matrix(real_field, log_columns).transpose()
    embedding = inclusion(K, M2).stack(-inclusion(K, M3)).stack(zero_matrix(QQ, 8, 4))
    projection = inclusion(M2, M).augment(inclusion(M3, M)).change_ring(real_field).augment(logs)
    assert all(x.contains_zero() for x in (projection*embedding.change_ring(real_field)).list())
    pivot = embedding.transpose().pivots()
    complement = [i for i in range(30) if i not in pivot]
    quotient = abs(projection.matrix_from_columns(complement).det()
                   / embedding.matrix_from_rows(pivot).det())
    gram = ((projection*projection.transpose()).det()
            / (embedding.transpose()*embedding).det()).sqrt()
    assert quotient > 0 and quotient.overlaps(gram)

    previous = json.loads((HERE / "selmer_descent_rows.json").read_text())["intermediate_fields"]
    d2, d3 = [abs(ZZ(previous[str(n)]["discriminant"])) for n in (16, 24)]
    dk = abs(ZZ(pari.nfdisc(pari(marked.octic.defining_polynomial()))))
    dm = abs(ZZ(nf[2]))
    conductor = 2**16*7**9*11**6
    assert dm*dk == conductor**2*d2*d3
    relative_index_bound = (1+1024*radius_sum)**8
    denominator = (class_number_bound(16, 7, d2)*class_number_bound(24, 9, d3)
                   * ZZ(6)**26 * relative_index_bound)
    digits = len(str(2*denominator**2))
    places = digits+20
    scale = ZZ(10)**places
    low = ZZ((scale*quotient).lower().floor())
    assert scale*quotient > low and scale*quotient < low+1
    assert scale*gram > low and scale*gram < low+1
    return {"absolute_conductor": str(conductor),
            "regulator_decimal_places": places, "scaled_regulator_floor": str(low),
            "relative_unit_index_upper_bound": str(relative_index_bound),
            "rational_denominator_upper_bound": str(denominator),
            "sufficient_absolute_decimal_width_exponent": digits}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
