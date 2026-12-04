"""Check the polynomial discriminant and Gauss–Manin reduction exactly."""

from fractions import Fraction


A_SCALE = -27 * 704**2
B_SCALE = 54 * (-704)**3
H_SCALE = 1728 * 4 * A_SCALE**3


def model(u):
    t = u*u - 5
    l = 5*u*u - 729
    m = l + 27*t
    n = l + 243*t
    q = l*l - 486*l*t - 19683*t*t
    t_prime = 2*u
    l_prime = 10*u
    m_prime = l_prime + 27*t_prime
    n_prime = l_prime + 243*t_prime
    q_prime = 2*l*l_prime - 486*(l_prime*t + l*t_prime) - 39366*t*t_prime
    a = A_SCALE*m*n
    b = B_SCALE*m*q
    a_prime = A_SCALE*(m_prime*n + m*n_prime)
    b_prime = B_SCALE*(m_prime*q + m*q_prime)
    return t, l, m, a, b, a_prime, b_prime


def connection_numerator(a, b, a_prime, b_prime):
    return 3*(3*b*a_prime - 2*a*b_prime)


def check_reduction(j, a, b, a_prime, b_prime, c, d):
    # Coefficients of R cancel x^4, x^3, and x^2 in
    # (c + dx)F + R_x F - RF_x/2 for F = x^3 + ax + b.
    r0 = Fraction(-4*d*a + j*a_prime, 3)
    r1 = 2*c
    r2 = -2*d
    x_coefficient = c*a + d*b + r1*a/2 + 2*r2*b
    constant = c*b + r1*b - r0*a/2
    assert x_coefficient == Fraction(-(1-j)*a_prime-j*b_prime, 2)
    assert constant == Fraction(-(1-j)*b_prime, 2)


# A common denominator turns each assertion into a polynomial identity.
# The displayed degrees are bounds before substituting any cancellation.
t, l, m, a, b, a_prime, b_prime = model(1)
k = Fraction(connection_numerator(a, b, a_prime, b_prime), 2*H_SCALE*l*l*m)
for u in range(20):
    t, l, m, a, b, a_prime, b_prime = model(u)
    h = 4*a**3 + 27*b**2
    h_prime = 12*a*a*a_prime + 54*b*b_prime
    assert h == H_SCALE*t*l**3*m*m  # Degree at most 12.
    numerator = connection_numerator(a, b, a_prime, b_prime)
    assert numerator == 2*H_SCALE*k*u*l*l*m  # Degree at most 9.
    diagonal = Fraction(-h_prime, 12*h)
    upper = Fraction(numerator, 2*h)
    check_reduction(0, a, b, a_prime, b_prime, diagonal, upper)
    check_reduction(1, a, b, a_prime, b_prime, Fraction(a*upper, 3), -diagonal)

print(f'H/(T L^3 M^2) = {H_SCALE}')
print(f'b T L M/u = {k}')
print('Both de Rham reductions agree as polynomial identities (20 nodes, degree at most 19).')
