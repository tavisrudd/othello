from itertools import product
import json

from sage.all import EllipticCurve, GF, NumberField, PolynomialRing, QQ, prime_range, prod


def cubic_identity():
    ring = PolynomialRing(QQ, names=('a', 'b', 'x', 'y', 'z', 't'))
    a, b, x, y, z, t = ring.gens()
    labels = (5, 0, 1, 4, 2, 3)  # 5 denotes infinity.
    vector = dict(zip(labels, (a+x, a-x, b+y, b-y, -a-b+z, -a-b-z)))

    def image(matrix, point):
        h, i, j, k = matrix
        n, d = (h, j) if point == 5 else (h*point+i, j*point+k)
        return n*pow(d, -1, 5) % 5 if d % 5 else 5

    triples = {tuple(sorted(image(matrix, p) for p in (5, 0, 1)))
               for matrix in product(range(5), repeat=4)
               if (matrix[0]*matrix[3]-matrix[1]*matrix[2]) % 5 == 1}
    original = sum(v**3 for v in vector.values()) + t*sum(
        prod(vector[p] for p in triple) for triple in triples)
    plane = t*(a**3+a*a*b-2*a*b*b-b**3)-3*a*b*(a+b)
    rewritten = (plane + (3*a-t*b)*x*x + (t*a+(t+3)*b)*y*y
                 - ((t+3)*a+3*b)*z*z + 2*t*x*y*z)
    assert len(triples) == 10 and original == 2*rewritten
    return original, sorted(tuple(labels.index(p) for p in triple) for triple in triples)


def check_smooth(original, field, parameter):
    original = original.change_ring(field)
    fibre = PolynomialRing(field, names=('a', 'b', 'x', 'y', 'z'))
    specialize = original.parent().hom([*fibre.gens(), fibre(parameter)], fibre)
    assert fibre.ideal(specialize(original).gradient()).dimension() == 0
