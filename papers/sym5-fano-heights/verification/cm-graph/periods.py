"""Taylor continuation for the plus-parity Hodge cocycle in X=u^2."""
import argparse
from math import comb

from flint import acb, acb_mat, acb_poly, acb_series, arb, arb_mat, ctx
import mpmath as mp


SCALE = 1000
BRANCH_LEADING = 223948800000
BRANCH_VALUE = 1346200212461322240
Z_CANDIDATE = [1366875, 1792125, 278550, 13810, 287, 1]


def connection_polynomials(center, step):
    """Denominator D=TLM and the three numerator polynomials in local t."""
    t = acb_poly([center - 5, step])
    l = acb_poly([5 * center - 729, 5 * step])
    m = l + 27*t
    a = (acb(-1)/12) * (l*m + 15*t*m + 64*t*l)
    b = acb_poly([arb(SCALE**2) / 36])
    c = (-acb(27*704**2) / (108*SCALE**2)) * m * (l + 243*t)
    return t*l*m, a*step, b*step, c*step


def initial_periods():
    """Elliptic periods and second-kind periods at real X=0."""
    zz = 0
    l = 5*zz - 729
    t = zz - 5
    m = l + 27*t
    A = -arb(27*704**2)*m*(l + 243*t)/SCALE**4
    B = arb(54*(-704)**3)*m*(l*l - 486*l*t - 19683*t*t)/SCALE**6
    # Trigonometric formula for the three real roots of x^3+Ax+B.
    s = (-A/3).sqrt()
    angle = (-B/(2*s**3)).acos()/3
    pi = arb.pi()
    e1 = 2*s*angle.cos()
    e2 = 2*s*(angle - 2*pi/3).cos()
    e3 = 2*s*(angle + 2*pi/3).cos()
    assert e1 > e2 > e3
    span = (e1-e3).sqrt()
    parameter = acb((e2-e3)/(e1-e3))
    w1 = parameter.elliptic_k()/span
    w3 = acb(0, 1)*(1-parameter).elliptic_k()/span
    eta1 = span*parameter.elliptic_e()-e1*w1
    eta3 = (eta1*w3-acb(0, pi)/2)/w1
    return [[4*w1, 4*w3], [-4*eta1, -4*eta3]]


def magnitude(z):
    return abs(z).abs_upper()


def add_error(z, bound):
    extra = arb(0, bound.abs_upper())
    return z + acb(extra, extra)


def poly_bound(poly, radius):
    return sum(magnitude(coefficient)*radius**i for i, coefficient in enumerate(poly)).upper()


def advance(center, step, initial, order):
    denominator, a, b, c = connection_polynomials(center, step)
    series = [[[], []], [[], []]]
    for r in range(2):
        for j in range(2):
            series[r][j].append(initial[r][j])

    for n in range(order - 1):
        for j in range(2):
            v = series[0][j]
            w = series[1][j]
            top = sum((a[k]*v[n-k]+b[k]*w[n-k]) for k in range(min(n, 2)+1))
            bottom = sum((c[k]*v[n-k]-a[k]*w[n-k]) for k in range(min(n, 2)+1))
            for k in range(1, min(n, 3)+1):
                top -= denominator[k]*(n-k+1)*v[n-k+1]
                bottom -= denominator[k]*(n-k+1)*w[n-k+1]
            v.append(top/((n+1)*denominator[0]))
            w.append(bottom/((n+1)*denominator[0]))

    # Cauchy tails with normalized segment variable |t|<=1, disc |t|<=2.
    radius = 2
    delta = magnitude(step)*radius
    poles = [acb(5), acb(27), acb(arb(729)/5)]
    gaps = [(abs(center-pole).abs_lower()-delta).lower() for pole in poles]
    assert all(gap > 0 for gap in gaps)
    denominator_lower = 160*gaps[0]*gaps[1]*gaps[2]
    bound_c = max(
        (poly_bound(a, radius)+poly_bound(b, radius)).upper(),
        (poly_bound(c, radius)+poly_bound(a, radius)).upper(),
    )/denominator_lower.lower()
    initial_bound = max(magnitude(x) for row in initial for x in row)
    value_bound = initial_bound*(radius*bound_c).exp()
    tail = 2*arb(2)**(-order)
    next_value = [[add_error(sum(component), value_bound*tail) for component in row]
                  for row in series]

    # Integrate the fifth tensor of periods times six rational source basis forms.
    # Omit the common positive 1/(64*SCALE^5) factor.
    abscissa = acb_series([center/27, step/27], prec=order)
    rational = step/acb_series([center-27, step], prec=order)
    p = acb_series(series[0][0], prec=order)
    q = acb_series(series[0][1], prec=order)
    integrals = []
    abscissa_bound = (magnitude(center)+delta)/27
    middle_bound = magnitude(step)*value_bound**5/gaps[1]
    source = rational
    for i in range(6):
        row = []
        for k in range(6):
            derivative = source * p**(5-k) * q**k
            total = sum(value/(n+1) for n, value in enumerate(derivative.coeffs()))
            row.append(add_error(total, middle_bound*abscissa_bound**i*tail))
        integrals.append(row)
        source *= abscissa
    return next_value, integrals


def integrate_path(vertices, order):
    transfer = initial_periods()
    integrated = [[acb(0) for _ in range(6)] for _ in range(6)]
    poles = [acb(5), acb(27), acb(arb(729)/5)]
    steps = 0
    for start, end in zip(vertices, vertices[1:]):
        # Bisect a rational line segment until the Cauchy disc is contained
        # in the complement of the four punctures.
        todo = [(start, end)]
        while todo:
            start, end = todo.pop()
            step = end-start
            if step.is_zero():
                continue
            distance = min(abs(start-p).abs_lower() for p in poles)
            if magnitude(step)*4 > distance:
                middle = (start+end)/2
                todo.extend([(middle, end), (start, middle)])
                continue
            transfer, local = advance(start, step, transfer, order)
            integrated = [[x+y for x, y in zip(row, extra)] for row, extra in zip(integrated, local)]
            steps += 1

    return transfer, integrated, steps


def trace_loop(pole, radius, order):
    base = initial_periods()
    I = acb(0, 1)
    corner = pole + I*radius
    stem = [acb(0), 12*I, pole+12*I, corner]
    vertices = stem + [
        corner-radius, corner-radius-2*I*radius,
        corner+radius-2*I*radius, corner+radius, corner,
    ] + list(reversed(stem[:-1]))
    transfer, integrated, steps = integrate_path(vertices, order)

    # Columns are elliptic periods of the two transported integral cycles.
    det = base[0][0]*base[1][1]-base[0][1]*base[1][0]
    inverse = [[base[1][1]/det, -base[0][1]/det], [-base[1][0]/det, base[0][0]/det]]
    monodromy = [[sum(inverse[i][k]*transfer[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    integers = []
    for row in monodromy:
        integer_row = []
        for entry in row:
            integer = entry.real.unique_fmpz()
            assert integer is not None and entry.imag.contains(0)
            integer_row.append(int(integer))
        integers.append(integer_row)
    assert integers[0][0]*integers[1][1]-integers[0][1]*integers[1][0] == 1
    print("loop", pole.str(16, radius=False), "steps", steps, "monodromy", integers, flush=True)
    return integers, integrated


def sym_five(matrix):
    result = []
    for k in range(6):
        row = [0]*6
        for i in range(6-k):
            for j in range(k+1):
                row[i+j] += (
                    comb(5-k, i)*comb(k, j)*matrix[0][0]**(5-k-i)
                    * matrix[1][0]**i*matrix[0][1]**(k-j)*matrix[1][1]**j
                )
        result.append(row)
    return result


def candidate():
    """Exact 11664*T^5 times the proposed monic z polynomial."""
    l, t = acb_poly([-729, 5]), acb_poly([-5, 1])
    p = 11664*sum(c*l**i*t**(5-i) for i, c in enumerate(Z_CANDIDATE))
    assert p[5] == BRANCH_LEADING and p(27) == BRANCH_VALUE
    return [p[i].real*27**i/(BRANCH_LEADING*27**5) for i in range(6)]


def system(loops):
    matrix = []
    right = []
    candidate_right = []
    num = arb(BRANCH_VALUE)/(BRANCH_LEADING*27**5)
    coeffs = candidate()
    for monodromy, integrals in loops:
        sym = sym_five(monodromy)
        for j in range(6):
            columns = [row[j] for row in integrals]
            shaped = [column-columns[0] for column in columns[1:5]]
            matrix.append([v.real for v in shaped] + [-v.imag for v in shaped]
                          + [arb(sym[j][k] - (j == k)) for k in range(6)])
            right.append(-((num-1)*columns[0]+columns[5]).real)
            candidate_right.append(-sum(c*x for c, x in zip(coeffs, columns)).real)
    return matrix, right, candidate_right


def mp_point(x):
    return mp.mpf(x.mid().str(mp.mp.dps+10, radius=False))


def diagnostics(matrix, right, candidate_right):
    mat = mp.matrix([[mp_point(x) for x in row] for row in matrix])
    _, singular, _ = mp.svd(mat)
    coeffs = candidate()
    enclosure_mat = arb_mat(matrix)
    enclosure_rhs = arb_mat([[value] for value in right])
    transpose = enclosure_mat.transpose()
    normal_matrix = transpose*enclosure_mat
    enclosure = normal_matrix.solve(transpose*enclosure_rhs)
    discrepancy = max(
        abs(acb(enclosure[i, 0]-coeffs[i+1], enclosure[i+4, 0])).abs_upper()
        for i in range(4)
    )
    nonsingular = not normal_matrix.det().contains(0)
    assert nonsingular
    print("smallest singular value (midpoint):", mp.nstr(singular[singular.rows - 1, 0], 10))
    print("normal matrix determinant excludes zero:", nonsingular)
    print("certified least-squares coefficient discrepancy bound:", discrepancy.str(12))
    middle = [acb(enclosure[i, 0], enclosure[i+4, 0]) for i in range(4)]
    for i, value in enumerate(middle, 1):
        print(f"normalized X coefficient {i}:", value.str(32))

    total = arb(BRANCH_VALUE)/(BRANCH_LEADING*27**5)
    p_coeffs = [total-1-sum(middle), *middle, acb(1)]
    z_num = (acb(1)/27)*acb_poly([-729, 5])
    z_den = acb_poly([-5, 1])
    z_polynomial = sum(c*z_num**i*z_den**(5-i) for i, c in enumerate(p_coeffs))
    z_monic = (1/z_polynomial[5])*z_polynomial
    coefficient_error = max(abs(z_monic[i]-c).abs_upper() for i, c in enumerate(Z_CANDIDATE))
    print("monic z coefficients (midpoints):", [z_monic[i].real.mid().str(24) for i in range(6)])
    print("certified monic z discrepancy bound:", coefficient_error.str(12))

    integer_columns = [row[8:] for row in matrix]
    candidate_mat = arb_mat(integer_columns)
    candidate_rhs = arb_mat([[value] for value in candidate_right])
    transpose = candidate_mat.transpose()
    candidate_solution = (transpose*candidate_mat).solve(transpose*candidate_rhs)
    fixed_primitive = [candidate_solution[i, 0].mid() for i in range(6)]
    residuals = [
        sum(x*y for x, y in zip(row, fixed_primitive))-value
        for row, value in zip(integer_columns, candidate_right)
    ]
    print("candidate reality residual upper bound:", max(abs(val).abs_upper() for val in residuals).str(12))
    return p_coeffs, [-enclosure[i, 0] for i in range(8, 14)]


def hodge_columns(p, q):
    pbar, qbar = p.conjugate(), q.conjugate()
    columns = []
    for k in range(6):
        column = []
        for r in range(6):
            coordinate = sum(
                comb(5-r,k-j)*comb(r,j)*p**(5-r-k+j)*q**(r-j)
                * pbar**(k-j)*qbar**j
                for j in range(max(0,k+r-5),min(r,k)+1)
            ) / comb(5,k)
            column.append(coordinate)
        columns.append(column)
    return columns


def real_lift_sample(coeffs, initial, order, u):
    """Compute the derivative of the full-trace A model."""
    I = acb(0, 1)
    X = u**2
    periods, integrals, steps = integrate_path(
        [acb(0), 12*I, X+12*I, acb(X)], order
    )
    # Restore the omitted real scale and convert the third Tate twist
    # to ordinary real Betti coordinates.
    scale = BRANCH_LEADING*27**5/(64*arb(SCALE)**5*(2*arb.pi()*I)**3)
    v = [scale*(initial[r]+sum(coeffs[i]*integrals[i][r] for i in range(6)))
         for r in range(6)]
    p, q = periods[0]
    columns = hodge_columns(p, q)
    matrix = acb_mat(columns).transpose()
    components = matrix.solve(acb_mat([[x-x.conjugate()] for x in v]))
    # The antiholomorphic-line coefficient of ∂_X(p,q) comes from TLM b.
    denominator, _, b, _ = connection_polynomials(acb(X), acb(1))
    eta_p, eta_q = periods[1]
    antiholomorphic_coefficient = b[0]/denominator[0] * (p*eta_q-q*eta_p)/(p*q.conjugate()-q*p.conjugate())
    derivative = [-6*u*components[2,0]*antiholomorphic_coefficient*component
                  for component in columns[3]]
    return (p, q), derivative, steps


def cup(left, right):
    return sum((-1)**k*comb(5,k)*left[k]*right[5-k] for k in range(6))


def density(left, right):
    I = acb(0, 1)
    rho = 2*I*(cup(left, [x.conjugate() for x in right])
               + cup(right, [x.conjugate() for x in left]))
    assert rho.imag.contains(0)
    return rho.real


def print_sample(derivative, steps):
    # dσ/d(Re u) and dσ/d(Im u) follow by adding conjugate terms.
    print("sample u=7 transport steps:", steps)
    print("sample derivative dσ/d(Re u):", [((2*x.real).str(25)) for x in derivative])
    print("sample derivative dσ/d(Im u):", [((-2*x.imag).str(25)) for x in derivative])
    rho = 4*acb(0, 1)*cup(derivative, [x.conjugate() for x in derivative])
    assert rho.imag.contains(0)
    print("sample AA Haar curvature density at u=7:", rho.real.str(25))


def mixed_sample(coeffs, initial, order, target_e, a_derivative):
    u = arb(7)
    r = -27/u
    source_e, a_reciprocal_derivative, steps = real_lift_sample(coeffs, initial, order, r)
    print("reciprocal transport steps:", steps)
    # Ψ_*ω_r=-(u/3)ω_u with the chosen reciprocal twist isomorphism.
    # Solve for its real matrix on elliptic period evaluations.
    source = arb_mat([[z.real for z in source_e], [z.imag for z in source_e]])
    target = [-(u/3)*z for z in target_e]
    image = source.solve(arb_mat([[z.real for z in target], [z.imag for z in target]]))
    coefficients = [[image[j, i].unique_fmpz() for j in range(2)] for i in range(2)]
    assert all(x is not None for row in coefficients for x in row)
    coefficients = [[int(x) for x in row] for row in coefficients]
    assert coefficients[0][0]*coefficients[1][1]-coefficients[0][1]*coefficients[1][0] == 3
    print("degree-three pushforward on elliptic evaluations:", coefficients)
    sym = sym_five(list(zip(*coefficients)))
    factor = (27/u**2) / 3**5
    b_derivative = [factor*sum(entry*x for entry, x in zip(row, a_reciprocal_derivative))
                    for row in sym]
    print("sample AB Haar curvature density at u=7:", density(a_derivative, b_derivative).str(25))
    print("sample BB Haar curvature density at u=7:", density(b_derivative, b_derivative).str(25))
    # Projection formula independently predicts the diagonal scale:
    # Sym^5 Ψ_* dilates Q by 3^5.
    independent = (27/u**2)**2/3**5 * density(a_reciprocal_derivative, a_reciprocal_derivative)
    assert independent.overlaps(density(b_derivative, b_derivative))
    print("sample BB from diagonal scale at u=7:", independent.str(25))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--digits", type=int, default=170)
    parser.add_argument("--order", type=int, default=360)
    parser.add_argument("--mixed", action="store_true")
    args = parser.parse_args()
    ctx.dps = args.digits
    ctx.cap = args.order
    mp.mp.dps = args.digits - 10
    loops = [trace_loop(pole, radius, args.order)
             for pole, radius in [(acb(5), 2), (acb(27), 4), (acb(arb(729)/5), 10)]]
    matrices = [mp.matrix(monodromy) for monodromy, _ in loops]
    assert matrices[2]*matrices[1]*matrices[0] == -mp.eye(2)
    coeffs, initial = diagnostics(*system(loops))
    target_e, derivative, steps = real_lift_sample(coeffs, initial, args.order, 7)
    print_sample(derivative, steps)
    if args.mixed:
        mixed_sample(coeffs, initial, args.order, target_e, derivative)


if __name__ == "__main__":
    main()
