"""Local data and exact root-number checks for two quadratic Fano fibres."""
from itertools import product
import json
from math import isqrt, prod

from sage.all import CyclotomicField, GF, NumberField, PolynomialRing, QQ, QuadraticField

from fricke_cycle_pair import parameter, velu_quotient


def dyadic_kernel_sign(t):
    x = PolynomialRing(QQ, "x").gen()
    # Primitive element sqrt(94) + sqrt(-3).
    field = NumberField(x**4 - 182*x**2 + 97**2, "b")
    b = field.gen()
    a, delta = (b + 97/b)/2, (b - 97/b)/2
    assert a*a == 94 and delta*delta == -3
    omega = (delta - 1)/2
    beta = 1 + a * omega**2
    assert beta * (1 - a * omega**2) == delta - 96*omega
    u = (-11 + a) * (1 + t*a) / (1 - t*a)
    z = parameter(u)
    kernel = (z - 5) * (z + 27)
    place, = field.primes_above(2)
    sign = int(field.hilbert_symbol(beta, kernel, place))
    support = set(field.ideal(beta).support()) | set(field.ideal(kernel).support())
    odd_product = prod(int(field.hilbert_symbol(beta, kernel, q))
                       for q in support if q != place)
    assert odd_product == sign
    return sign


def dyadic_gauss_sums(kernel_sign):
    # Units of Z[zeta_3]/16 modulo odd rational units.
    def canonical(pair):
        a, b = pair
        return min(((j*a) % 16, (j*b) % 16) for j in range(1, 16, 2))

    def multiply(left, right):
        a, b = left
        c, d = right
        return canonical((a*c - b*d, a*d + b*c - b*d))

    def powers(elem, count):
        result = [(1, 0)]
        for _ in range(1, count):
            result.append(multiply(result[-1], elem))
        return result

    units = [(a, b) for a, b in product(range(16), repeat=2) if a % 2 or b % 2]
    classes = {canonical(unit) for unit in units}
    assert len(classes) == 24
    tame, torsion = powers((0, 1), 3), powers((1, 2), 2)
    for generator in sorted(classes):
        wild = powers(generator, 5)
        if wild[4] != (1, 0):
            continue
        indices = {multiply(multiply(x, y), z): (i, j, k)
                   for i, x in enumerate(tame) for j, y in enumerate(torsion)
                   for k, z in enumerate(wild[:4])}
        if len(indices) == len(classes):
            break
    else:
        raise ArithmeticError("Unit quotient generators missing")

    root = CyclotomicField(48).gen()
    choices = []
    for tame_index, wild_index in product((1, 2), (1, 3)):
        sums = [0, 0, 0]
        for a, b in units:
            i, j, k = indices[canonical((a, b))]
            phase = 16*tame_index*i + (24 if kernel_sign == -1 else 0)*j + 12*wild_index*k
            for row, degree in enumerate((1, 3, 5)):
                sums[row] += root**((3*(2*a-b) - degree*phase) % 48)
        # q_M^(a/2)=16, and the unramified correction at 2^4 is one.
        normalized = [int(s/16) for s in sums]
        assert all(s == 16*v for s, v in zip(sums, normalized))
        choices.append(normalized)
    assert len(set(map(tuple, choices))) == 1
    return choices[0]


def tame_gauss_signs_at_47():
    field = GF(47**2, "y")
    generator = field.multiplicative_generator()
    root = CyclotomicField(12).gen()
    signs = []
    for degree in (1, 3, 5):
        buckets = [0] * 47
        element = field.one()
        for index in range(47**2 - 1):
            buckets[int(element.trace())] += root**((-index * degree) % 12)
            element *= generator
        assert len(set(buckets[1:])) == 1
        # The sum of all nontrivial additive phases in F_47 equals -1.
        # Each odd induced character contributes -1 on the uniformizer.
        sign = -(buckets[0] - buckets[1]) / 47
        assert sign in (1, -1)
        signs.append(int(sign))
    return signs


def example(t):
    field = QuadraticField(94, "a")
    a = field.gen()
    u = (-11 + a) * (1 + t*a) / (1 - t*a)
    assert u*u.galois_conjugate() == 27 and t % 115 == 0
    curve = velu_quotient(parameter(u)).codomain()
    local = {}
    for datum in curve.local_data():
        conductor = int(datum.conductor_valuation())
        if not conductor:
            continue
        prime = datum.prime()
        p = int(prime.smallest_integer())
        data = [int(prime.residue_class_degree()), str(datum.kodaira_symbol()),
                int(datum.discriminant_valuation()), conductor,
                bool(datum.has_split_multiplicative_reduction())]
        local.setdefault(p, []).append(data)
    local = {p: sorted(rows) for p, rows in sorted(local.items())}
    assert local[2] == [[1, "II", 10, 10, False]]
    assert local[47] == [[1, "II", 2, 2, False]]
    assert local[11] == [[2, "I0*", 6, 2, False]]
    assert 3 not in local
    level = isqrt(int(curve.conductor().norm())) * int(field.discriminant())
    assert level**2 == field.discriminant()**2 * curve.conductor().norm()
    assert (level & -level) == 2**8

    dyadic = dyadic_gauss_sums(dyadic_kernel_sign(t))
    at_47 = tame_gauss_signs_at_47()
    signs = {2: prod(dyadic), 11: -1, 47: prod(at_47)}
    for p, rows in local.items():
        if p in signs:
            continue
        if all(row[-1] for row in rows):
            assert len(rows) == 2 and all(row[3] == 1 for row in rows)
            signs[p] = -1
        else:
            assert p % 12 == 1 and all(row[1:4] == ["II", 2, 2] for row in rows)
            signs[p] = 1
    return {"t": t, "weight_two_level": level, "local_data_over_K": local,
            "dyadic_gauss_signs": dyadic, "gauss_signs_at_47": at_47,
            "finite_sym5_signs": signs,
            "archimedean_sym5_sign": 1, "global_sym5_sign": prod(signs.values())}


if __name__ == "__main__":
    reports = [example(t) for t in (0, -230)]
    assert [report["global_sym5_sign"] for report in reports] == [1, -1]
    print(json.dumps(reports, indent=2, sort_keys=True))
