"""Exact endpoint velocities and joining-pair determinant at the five-cusp fibre."""

from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
from runpy import run_path

from sympy import Matrix, Poly, Rational, Symbol, cancel, diff, fraction, invert, rem, symbols

with redirect_stdout(StringIO()):
    data = run_path(str(Path(__file__).with_name("check_stage_b_limits.py")))
t, field, positions = data["t"], data["minimal"], data["positions"]
mobius = data["mobius"]
cusps = [Matrix(point) for point in data["points"]]


def reduce(expression):
    numerator, denominator = fraction(cancel(expression))
    return rem(numerator*invert(denominator, field, t), field, t)


def reduced(matrix):
    return matrix.applyfunc(reduce)


def marked(point):
    xa, xb, xc, xd, xe, xf = point
    return reduced(Matrix([(xa+xb)/2, (xc+xd)/2, (xa-xb)/2, (xc-xd)/2, (xe-xf)/2]))


permutations = sorted({
    tuple(positions.index(mobius(matrix, q)) for q in positions)
    for matrix in product(range(5), repeat=4)
    if (matrix[0]*matrix[3]-matrix[1]*matrix[2]) % 5 == 1
})


def action(permutation, vector):
    return Matrix([vector[permutation.index(index)] for index in range(6)])


def cusp_index(point):
    return next(
        index for index, cusp in enumerate(cusps)
        if all(reduce(point[0]*cusp[j]-cusp[0]*point[j]) == 0 for j in range(1, 6))
    )


a, b, x, y, w = symbols("a b x y w")
coordinates = (a, b, x, y, w)
linear_w, linear_y = -(t+3)*a-3*b, t*a+(t+3)*b
u_incidence = t*x/linear_w
conic = linear_w*linear_y-t*t*x*x
cubic = (
    t*(a**3+a*a*b-2*a*b*b-b**3) - 3*a*b*(a+b)
    + (3*a-t*b)*x*x + linear_y*y*y + 2*t*x*y*w + linear_w*w*w
)
v_cusp = 7*t/9-Rational(1, 3)
kappa = -432/((t+6)/t-1)
leading = -91*t/729-Rational(20, 243)


def at(expression, point):
    return reduce(expression.subs(dict(zip(coordinates, point)), simultaneous=True))


def directional(expression, point, direction):
    return reduce(sum(at(diff(expression, variable), point)*entry
                      for variable, entry in zip(coordinates, direction)))


# The special incidence polynomial has a triple root at v_cusp.
v = Symbol("v")
m = t*t+3*t+9
a_v, b_v = (-3*v-t-3)/m, ((t+3)*v+t)/m
p_0 = cubic.subs({x: 0, y: 0, w: 0})
f = -p_0.subs({a: a_v, b: b_v}, simultaneous=True)-(3*a_v-t*b_v)*v/t**2
assert reduce(f-leading*(v-v_cusp)**3) == 0

first, second = cusps[:2]
hessian = Matrix(5, 5, lambda i, j: at(diff(cubic, coordinates[i], coordinates[j]),
                                     marked(first)))
polar = reduced(Matrix([
    (marked(second).T*hessian*marked(cusp))[0] for cusp in cusps[2:]
]))
pivot = next(i for i, entry in enumerate(polar) if entry)
polar_basis = [
    reduced(polar[pivot]*cusps[index+2]-polar[index]*cusps[pivot+2])
    for index in range(3) if index != pivot
]
restricted = reduced(Matrix(2, 2, lambda i, j:
                            (marked(polar_basis[i]).T*hessian*marked(polar_basis[j]))[0]))
assert any(restricted) and reduce(restricted.det()) == 0
transverse = next(vector for index, vector in enumerate(polar_basis) if restricted[index, index])
radical_coefficients = Matrix([-restricted[0, 1], restricted[0, 0]])
assert any(radical_coefficients)
radical = reduced(Matrix.hstack(*polar_basis)*radical_coefficients)
swap = next(
    g for g in permutations
    if cusp_index(action(g, first)) == 1 and cusp_index(action(g, second)) == 0
)
swap_scale = reduce(second[0]/action(swap, first)[0])
transverse_2 = reduced(swap_scale*action(swap, transverse))
radical_2 = reduced(swap_scale*action(swap, radical))


def incidence_jet(point, other, movement, other_movement, parameter, endpoint):
    central = reduced(point+parameter*other)
    value = at(u_incidence**2, central)
    if reduce(value-v_cusp):
        raw_x = reduce(kappa**2*leading*(value-v_cusp))
        raw_y = reduce(kappa**3*leading*at((w+u_incidence*y)/linear_w, central))
        return None, 0, 0, reduce(-2*raw_x/raw_y)
    assert parameter == 0
    shift = reduced(movement+parameter*other_movement)
    conic_movement = directional(conic, central, other)
    assert conic_movement
    adjusted = reduced(shift-directional(conic, central, shift)*other/conic_movement)
    v_derivative = directional(u_incidence**2, central, adjusted)
    r_derivative = directional((w+u_incidence*y)/linear_w, central, adjusted)
    velocity = reduce(v_derivative/(kappa*r_derivative)) if r_derivative else None
    return endpoint, v_derivative, r_derivative, velocity


def edge(point, other, movement, other_movement):
    # Each checked projected line has two distinct roots. Any root over
    # the singular elliptic point v_cusp occurs at one endpoint only.
    parameter = Symbol("parameter")
    polynomial = Poly(at(conic, reduced(point+parameter*other)), parameter)
    if polynomial.degree() == 1:
        root = reduce(-polynomial.nth(0)/polynomial.nth(1))
        return (incidence_jet(point, other, movement, other_movement, root, 0),
                incidence_jet(other, point, other_movement, movement, 0, 1))
    assert polynomial.degree() == 2 and polynomial.nth(0) == 0
    root = reduce(-polynomial.nth(1)/polynomial.nth(2))
    assert root
    return (incidence_jet(point, other, movement, other_movement, 0, 0),
            incidence_jet(point, other, movement, other_movement, root, 0))


def rotate_edge(index, vectors):
    permutation = next(g for g in permutations if g[4] == index and g[5] == 5)
    inverse = tuple(permutation.index(j) for j in range(6))
    return [marked(action(inverse, vector)) for vector in vectors]


transverse_jets = [
    edge(*rotate_edge(i, [first, second, transverse, transverse_2]))
    for i in range(5)
]
radical_jets = [
    edge(*rotate_edge(i, [first, second, radical, radical_2]))
    for i in range(5)
]
velocities = Matrix([reduce(sum(jet[3] for jet in jets)) for jets in transverse_jets])
assert velocities == Matrix([
    -7*t/648-Rational(5, 216), 0, 7*t/648-Rational(1, 54),
    7*t/648+Rational(5, 216), 7*t/648-Rational(1, 54),
])
first_rank = radical_jets[0][0][1]
second_rank = radical_jets[4][1][1]
assert tuple(jet[0] for jet in radical_jets[0]) == (0, None)
assert tuple(jet[0] for jet in radical_jets[4]) == (None, 1)
assert first_rank == (50388480-59626368*t)/343
assert second_rank == (78941952*t+42830208)/343
assert first_rank and second_rank

limiting_slopes = Matrix.zeros(5, 2)
for i, (radical_edge, transverse_edge) in enumerate(zip(radical_jets, transverse_jets)):
    for (endpoint, v_radical, r_radical, _), (other_endpoint, _, r_transverse, _) in zip(
        radical_edge, transverse_edge
    ):
        assert endpoint == other_endpoint and r_radical == 0
        if endpoint is not None:
            limiting_slopes[i, endpoint] += reduce(v_radical/(kappa*r_transverse))
limiting_slopes = reduced(limiting_slopes)

basis = Matrix.hstack(*cusps)
dual = reduced(basis*(basis.T*basis).inv())


def star(vector):
    return Matrix([vector[i]-vector[5] for i in range(5)])


for i in range(2):
    direction = star(basis[:, i])
    comparison = Matrix.hstack(limiting_slopes[:, i], direction)
    assert any(limiting_slopes[:, i])
    assert all(reduce(comparison.extract([j, k], [0, 1]).det()) == 0
               for j in range(5) for k in range(j+1, 5))

bare_determinant = reduce(Matrix.hstack(
    velocities, star(basis[:, 0]), star(basis[:, 1]), star(dual[:, 0]), star(dual[:, 1])
).det())
assert bare_determinant == -Rational(1, 16)
print(f"Joining-pair velocity: {list(velocities)}")
print(f"Independent radical v-derivatives on edge 05 and edge 45: {first_rank}, {second_rank}")
print("Both limiting holomorphic tangent lines agree with their own cusp star lines.")
print(f"Projected joining-pair determinant, bare duals: {bare_determinant}")
print(f"Projected joining-pair determinant, cup factor normalized: {6**2*bare_determinant}")
