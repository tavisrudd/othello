def add(P, Q, a, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    X, Y = Q
    if x == X and (y + Y) % p == 0:
        return None
    slope = ((3*x*x+a)*pow(2*y, -1, p) if P == Q else
             (Y-y)*pow(X-x, -1, p)) % p
    r = (slope*slope-x-X) % p
    return (r, (slope*(x-r)-y) % p)


def mul(n, P, a, p):
    Q = None
    while n:
        if n & 1:
            Q = add(Q, P, a, p)
        P = add(P, P, a, p)
        n //= 2
    return Q


def curve(z, p):
    d = z - 5
    root = (-27*d*d*(z+3)*(z+27), 54*d**3*(z+27)*(z*z+18*z-27))
    quotient = (-27*d*d*(z+27)*(z+243), 54*d**3*(z+27)*(z*z-486*z-19683))
    return tuple(v % p for v in root), tuple(v % p for v in quotient)


def points(a, b, p):
    assert (4*a**3+27*b*b) % p
    square = {}
    for y in range(p):
        square.setdefault(y*y % p, []).append(y)
    return [(x, y) for x in range(p) for y in square.get((x**3+a*x+b) % p, [])]


def on_curve(P, a, b, p):
    return P is None or (P[1]**2-P[0]**3-a*P[0]-b) % p == 0


def velu(P, a, b, t, p):
    if P is None or P[0] == t:
        return None
    x, y = P
    v = (3*t*t+a) % p
    u = (t**3+a*t+b) % p
    d = pow((x-t) % p, -1, p)
    return ((x+2*v*d+4*u*d*d) % p,
            y*(1-2*v*d*d-8*u*d*d*d) % p)


def scale(P, c, p):
    if P is None:
        return None
    return (P[0]*pow(c, -2, p) % p, P[1]*pow(c, -3, p) % p)
