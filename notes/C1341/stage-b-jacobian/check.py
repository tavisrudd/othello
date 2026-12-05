import itertools
import subprocess
import sys
from collections import defaultdict


def monomials(degree):
    return list(itertools.combinations_with_replacement(range(5), degree))


def multiply(a, b):
    out = defaultdict(int)
    for i, v in a.items():
        for j, w in b.items():
            out[tuple(sorted(i + j))] += v * w
    return out


def derivative(poly, variable):
    out = defaultdict(int)
    for monomial, coefficient in poly.items():
        if variable in monomial:
            index = monomial.index(variable)
            out[monomial[:index] + monomial[index + 1:]] += coefficient * monomial.count(variable)
    return out


def pencil():
    labels = [5, 0, 1, 4, 2, 3]

    def act(point, a, b, c, d):
        num, den = (a, c) if point == 5 else (a * point + b, c * point + d)
        return 5 if den % 5 == 0 else num * pow(den, -1, 5) % 5

    orbit = set()
    for a, b, c, d in itertools.product(range(5), repeat=4):
        if (a * d - b * c) % 5 == 1:
            orbit.add(tuple(sorted(labels.index(act(q, a, b, c, d)) for q in (5, 0, 1))))
    assert len(orbit) == 10
    coordinates = [{(i,): 1} for i in range(5)] + [{(i,): -1 for i in range(5)}]
    diagonal, orbit_sum = defaultdict(int), defaultdict(int)
    for coordinate in coordinates:
        for term, v in multiply(multiply(coordinate, coordinate), coordinate).items():
            diagonal[term] += v
    for i, j, k in orbit:
        for term, v in multiply(multiply(coordinates[i], coordinates[j]), coordinates[k]).items():
            orbit_sum[term] += v
    return diagonal, orbit_sum


class Native:
    def __init__(self, executable):
        self.process = subprocess.Popen(
            [executable], text=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE
        )

    def rows(self, prime, matrix, mode="rows"):
        width = len(matrix[0])
        values = " ".join(str(v % prime) for row in matrix for v in row)
        self.process.stdin.write(f"{prime} {mode} {len(matrix)} {width} {values}\n")
        self.process.stdin.flush()
        count, *flat = map(int, self.process.stdout.readline().split())
        assert len(flat) == count * width
        return [flat[i:i + width] for i in range(0, len(flat), width)]

    def rank(self, prime, matrix):
        return len(self.rows(prime, matrix))

    def close(self):
        self.process.stdin.close()
        assert self.process.wait() == 0


def evaluate(poly, point, p):
    total = 0
    for monomial, coefficient in poly.items():
        term = coefficient
        for index in monomial:
            term *= point[index]
        total += term
    return total % p


def verify(native, p, t, diagonal, orbit_sum):
    cubic = {key: diagonal[key] + t * orbit_sum[key] for key in monomials(3)}
    partials = [derivative(cubic, i) for i in range(5)]
    quadrics = monomials(2)

    def ideal(degree):
        terms = monomials(degree)
        result = []
        for partial in partials:
            for generator in monomials(degree - 2):
                product = multiply(partial, {generator: 1})
                result.append([product[key] for key in terms])
        return result

    assert native.rank(p, ideal(6)) == len(monomials(6))
    socle_rows = native.rows(p, ideal(5), mode="null")
    assert len(socle_rows) == 1
    socle = dict(zip(monomials(5), socle_rows[0], strict=True))
    pencil_form = [
        sum(orbit_sum[key] * socle[tuple(sorted(pair + key))] for key in monomials(3)) % p
        for pair in quadrics
    ]

    def symmetric_matrix(entries):
        coefficients = dict(zip(quadrics, entries, strict=True))
        return [[coefficients[tuple(sorted((i, j)))] for i in range(5)] for j in range(5)]

    assert native.rank(p, symmetric_matrix(pencil_form)) == 5
    fibres, selected = {}, []
    for lead in range(5):
        for tail in itertools.product(range(p), repeat=4 - lead):
            point = (0,) * lead + (1,) + tail
            gradient = [evaluate(partial, point, p) for partial in partials]
            scale = pow(next(value for value in gradient if value), -1, p)
            target = tuple(value * scale % p for value in gradient)
            tensor = [point[i] * point[j] * scale % p for i, j in quadrics]
            anchor = fibres.setdefault(target, tensor)
            if anchor is tensor:
                continue
            direction = [(v - w) % p for v, w in zip(tensor, anchor, strict=True)]
            if native.rank(p, selected + [direction]) == len(selected):
                continue
            assert native.rank(p, symmetric_matrix(direction)) == 2
            assert all(
                sum(v * partial[key] for v, key in zip(direction, quadrics)) % p == 0
                for partial in partials
            )
            selected.append(direction)
            if len(selected) == 10:
                break
        if len(selected) == 10:
            break
    assert len(selected) == 10
    assert native.rank(p, selected + [pencil_form]) == 10
    print(f"p={p} t={t} J6=210 socle=1 pencil=5 independent_rank_two=10")


native = Native(sys.argv[1])
diagonal, orbit_sum = pencil()
for prime in (7, 11):
    verify(native, prime, 3, diagonal, orbit_sum)
native.close()
