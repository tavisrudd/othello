"""Exact chordal secant and marked-incidence first-order identities."""

from sympy import (
    I, Matrix, Poly, Rational, Symbol, binomial, cancel, diff, expand,
    fraction, invert, rem, symbols,
)

t, p, q = symbols("t p q", real=True)
branch_polynomial = t*t - 3*t - 9
mark = (t + 6)/t


def reduce(expression):
    numerator, denominator = fraction(cancel(expression))
    return rem(numerator*invert(denominator, branch_polynomial, t),
               branch_polynomial, t)


a, b, x, y, w = symbols("a b x y w")
variables = (a, b, x, y, w)
linear_w = -(t+3)*a - 3*b
linear_y = t*a + (t+3)*b
incidence_u = t*x/linear_w
conic = linear_w*linear_y - (t*x)**2
marked_cubic = (
    t*(a**3+a*a*b-2*a*b*b-b**3) - 3*a*b*(a+b)
    + (3*a-t*b)*x*x + linear_y*y*y + 2*t*x*y*w + linear_w*w*w
)

binary_x, binary_y = symbols("X Y")
monomial_scale = 1 + p*p
u_p = I*(1-p*p)/monomial_scale
y_p = 2*I*p/monomial_scale
m = t*t + 3*t + 9
point_p = Matrix([
    (-3*u_p*u_p-t-3)/m,
    ((t+3)*u_p*u_p+t)/m,
    u_p/t,
    y_p/t,
    -u_p*y_p/t,
]).applyfunc(lambda coordinate: reduce(monomial_scale**2*coordinate))
point_q = point_p.subs(p, q)
marked_matrix = Matrix([
    [expand(coordinate).coeff(p, index) for index in range(5)]
    for coordinate in point_p
])
quartic_coordinates = symbols("c0:5")
marked_point = dict(zip(variables, marked_matrix*Matrix(quartic_coordinates)))
c0, c1, c2, c3, c4 = quartic_coordinates
catalectic = c0*c2*c4 + 2*c1*c2*c3 - c0*c3*c3 - c1*c1*c4 - c2**3
catalectic_scale = 16*t/27 - Rational(32, 9)
assert reduce(marked_cubic.subs(marked_point)-catalectic_scale*catalectic) == 0


def marked_vector(binary_form):
    coefficients = Poly(binary_form, binary_x, binary_y)
    input_vector = Matrix([
        coefficients.coeff_monomial(binary_x**(4-index)*binary_y**index)
        / binomial(4, index)
        for index in range(5)
    ])
    return marked_matrix*input_vector


def incidence_velocity(point, other_point, shift):
    chart = dict(zip(variables, point))

    def directional_derivative(expression, direction):
        return reduce(sum(
            diff(expression, variable).subs(chart)*component
            for variable, component in zip(variables, direction)
        ))

    line_movement = reduce(
        -directional_derivative(conic, shift)
        / directional_derivative(conic, other_point)
    )
    incidence_movement = shift + line_movement*other_point
    ordinate_over_branch_root = reduce(
        directional_derivative(w+incidence_u*y, incidence_movement)
        / linear_w.subs(chart)
    )
    kappa = 144/(mark-1)
    velocity = reduce(
        2*incidence_u.subs(chart)
        *directional_derivative(incidence_u, incidence_movement)
        /(kappa*ordinate_over_branch_root)
    )
    return velocity, line_movement, ordinate_over_branch_root


P = binary_x + p*binary_y
Q = binary_x + q*binary_y
delta = q-p
shift_p = marked_vector(4*P*Q**3/delta**3)
shift_q = marked_vector(-4*P**3*Q/delta**3)
velocity_p, line_movement, ordinate_ratio = incidence_velocity(point_p, point_q, shift_p)
velocity_q, _, _ = incidence_velocity(point_q, point_p, shift_q)
assert reduce(line_movement.subs({p: 2, q: 3})) == -Rational(8, 5)
assert reduce(ordinate_ratio.subs({p: 2, q: 3})) == (
    Rational(4, 375)-4*t/1125
)
kappa = 144/(mark-1)
k = -t/48
assert reduce(
    diff(u_p*u_p, p).subs(p, 2)
    /(2*point_p[4].subs(p, 2)*kappa*ordinate_ratio.subs({p: 2, q: 3}))
    - k
) == 0
primitive = marked_vector(2*k*P**2*Q**2/delta**2)
assert reduce(velocity_p + velocity_q - 2*primitive[4]) == 0

marked_a, marked_b, marked_x, marked_y, marked_w = (
    marked_matrix[index, :] for index in range(5)
)
base = -marked_a-marked_b-marked_w
star = Matrix.vstack(
    marked_a+marked_x-base, marked_a-marked_x-base,
    marked_b+marked_y-base, marked_b-marked_y-base,
    -marked_a-marked_b+marked_w-base,
)
gram = Matrix(5, 5, lambda row, column: 12 if row == column else 6)
binary_pairing = Matrix(5, 5, lambda row, column:
                        (-1)**row/binomial(4, row) if row+column == 4 else 0)
inverse = star.inv().applyfunc(reduce)
pairing_scale = 9*t/2 + Rational(27, 2)
assert (inverse*gram*inverse.T-pairing_scale*binary_pairing).applyfunc(reduce).is_zero_matrix

print(f"Catalectic scale: {catalectic_scale}")
print(f"Untwisted elliptic scale k: {k}")
print(f"Polynomial minimal differential scale k^2: {reduce(k*k/(-704))}")
print("Generic chordal secant velocity: +2k P^2 Q^2/(q-p)^2 on edge 45.")
print(f"Star determinant: {reduce(star.det())}")
print(f"Binary pairing scalar: {pairing_scale}")
