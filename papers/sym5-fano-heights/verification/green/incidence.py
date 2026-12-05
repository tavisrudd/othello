"""Dense incidence edge formulas for propagation of coefficient and degree bounds."""
from fractions import Fraction

PERMUTATIONS = (
    (4, 3, 2, 1, 0, 5),
    (2, 4, 0, 3, 1, 5),
    (1, 3, 0, 4, 2, 5),
    (2, 0, 4, 1, 3, 5),
    tuple(range(6)),
)


def incidence_forms(row, t, permutation):
    a, b, x, y, w = row
    vector = (a+x, a-x, b+y, b-y, -a-b+w, -a-b-w)
    p = [vector[i] for i in permutation]
    half = Fraction(1, 2)
    a, b = (p[0]+p[1])*half, (p[2]+p[3])*half
    x, y, w = (p[0]-p[1])*half, (p[2]-p[3])*half, (p[4]-p[5])*half
    return a*t+b*(t+3), -a*(t+3)-3*b, x*t, y, w


def elliptic_edge(rows, t, marking, permutation, label):
    (v, w, q, y, h), (V, W, Q, Y, H) = [
        incidence_forms(row, t, permutation) for row in rows
    ]
    determinant = v*W-V*w
    def select(first, second):
        return (
            (first*W-second*w).divide(determinant, label+" incidence determinant"),
            (v*second-V*first).divide(determinant, label+" incidence determinant"),
        )

    a, b = select(q, Q)
    c, d = select(y, Y)
    e, f = select(h, H)
    inverse_a = a.coerce(1).divide(a, label+" conic leading factor")
    a_inv_squared = inverse_a**2
    trace = (1-2*a*b)*a_inv_squared
    norm = b*b*a_inv_squared
    a.circuit.require((1-4*a*b).num, label+" distinct conic points")
    m, n = e+a*d+c*(inverse_a-b), f+b*d-c*b*b*inverse_a
    a.circuit.require((m*m*norm+m*n*trace+n*n).num, label+" nonzero residual ordinates")

    size = t*t+3*t+9
    alpha = t*(t+6)*(t*t-3*t-9)/size**3
    beta = ((t*t-3*t-9)*(2*t**4-6*t**3-54*t*t-54*t-81)/(t*t*size**3))
    scale = 18*(marking**2+3)/(marking-1)
    x_mul, x_shift, y_mul = alpha*scale**2, beta*scale**2/3, alpha*scale**3
    slope = m*(y_mul/x_mul)
    out_x = slope*slope-a.coerce(2*x_shift)-trace*x_mul
    out_y = slope*(a.coerce(x_shift)-out_x)-n*y_mul
    return out_x, out_y
