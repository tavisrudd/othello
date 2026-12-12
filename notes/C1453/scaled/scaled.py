"""Finite C1453 scaled skewness checks. Emit canonical JSON or replay in memory."""
import json
import sys
from fractions import Fraction
from math import comb, factorial, isqrt, lcm, prod
from pathlib import Path

# b, ell (including order zero), prime
CASES = (
    ((1, 1, 1), (1, -2, 3, -4, 5, -6), 37),
    ((2, 3, 4, 6), (0, 1, -2, 0, -3), 29),
    ((1, 2, 3, 5), (-2, 5, 1, -3), 23),
    ((1, 24, 2, 2), (0, 0, 0, -1), 23),
    ((37, 1, 2, 4), (-1, 3, -5, 7, 0, -2), 37),
    ((1,) * 13 + (2,), (2, 1, -3, 4), 23),
    ((1,) * 13 + (23,), (1, -1, 5, -2), 23),
)


def require(test, label):
    if not test:
        raise ValueError(label)


def product(a, b, q):
    return [sum(a[i] * b[j-i] for i in range(j+1)) % q for j in range(len(a))]


def divide(a, b, q):
    require(b[0] == 1, "non-unit series head")
    out = []
    for j, v in enumerate(a):
        out.append((v - sum(b[i] * out[j-i] for i in range(1, j+1))) % q)
    return out


def universal(n, M, L, q):
    # t = v-1, t^2 + t^3/3 = y^2, t'(0) = 1. Solve degree d+1 for t_d.
    t = [0, 1] + [0] * (2*M+1)
    for d in range(2, 2*M+2):
        square = product(t, t, q)
        t[d] = -(3*square[d+1] + product(square, t, q)[d+1]) * pow(6, -1, q) % q
    # (1+t) f' = -(n-1)/2 t' f
    f = [1]
    for j in range(1, 2*M+1):
        c = sum(((1-n)*i - 2*(j-i)) * t[i] * f[j-i] for i in range(1, j+1))
        f.append(c * pow(2*j, -1, q) % q)
    pull = product(f, [i*t[i] for i in range(1, len(t))], q)
    return [pull[2*j] * prod(range(1, 2*j, 2)) * pow(L, j, q)
            * pow(6, -j, q) % q for j in range(M+1)]


def raw(x, M, q):
    one = [1] + [0]*M
    Q = one
    for u in x:
        Q = product(Q, [1, -u] + [0]*(M-1), q)
    powers = divide([-j*v for j, v in enumerate(Q)], Q, q)
    A = [prod(range(1, 6*j, 2)) * pow(216**j * factorial(2*j), -1, q) % q
         for j in range(M+1)]
    # h_j = j [z^j] log A
    h = divide([j*v for j, v in enumerate(A)], A, q)
    R = [1]
    for j in range(1, M+1):
        R.append(sum(h[i]*powers[i]*R[j-i] for i in range(1, j+1))
                 * pow(j, -1, q) % q)
    return R, h


def convert(s, shifts, q):
    out = [s[-1]]
    for a, b in reversed(list(zip(s[:-1], shifts))):
        tail = []
        for v in out:
            tail.append((v - b*(tail[-1] if tail else 0)) % q)
        out = [a] + tail
    return out


def strip(f, shifts, q):
    out = []
    for b in shifts:
        out.append(f[0])
        f = [(f[i] + (b*f[i-1] if i > 1 else 0)) % q for i in range(1, len(f))]
    return out + f


def adjoint(seed, neg, inv, pos, R, h, x, q):
    M = len(neg)
    # Undo strip in reverse order, restoring each head covector.
    g = [seed[-1]]
    for a, b in reversed(list(zip(seed[:-1], neg))):
        g = [a] + [(v + b*w) % q for v, w in zip(g, g[1:]+[0])]
    # Transpose multiplication by reciprocal transformed universal column.
    g = [sum(g[i+j]*inv[j] for j in range(M+1-i)) % q for i in range(M+1)]
    # Transpose Horner steps, outside in.
    bar = []
    for b in pos:
        bar.append(g[0])
        g = g[1:]
        for i in range(len(g)-2, -1, -1):
            g[i] = (g[i] - b*g[i+1]) % q
    bar.extend(g)
    # dR = R d(log R), d(sum x^j)/dx_i = j x_i^(j-1).
    coeff = [h[j]*sum(bar[k]*R[k-j] for k in range(j, M+1)) % q
             for j in range(1, M+1)]
    return [sum(c*pow(u, j, q) for j, c in enumerate(coeff)) % q for u in x]


def modular(x, L, ell, q):
    M, n = len(ell)-1, len(x)
    R, h = raw(x, M, q)
    pos = [L*(2*i+n-2)*pow(4, -1, q) % q for i in range(1, M+1)]
    neg = [-L*i % q for i in range(1, M+1)]
    inv = divide([1]+[0]*M, convert(universal(n, M, L, q), pos, q), q)
    c = strip(product(convert(R, pos, q), inv, q), neg, q)
    scale = [216**j * factorial(2*j) for j in range(M+1)]
    U = [v*s % q for v, s in zip(c, scale)]
    suffix = [prod(n-1+2*a for a in range(3*j, 3*M)) for j in range(M+1)]
    loss = [e*d*L**(M-j) for j, (e, d) in enumerate(zip(ell, suffix))]
    S = sum(a*u for a, u in zip(loss, U)) % q
    dx = adjoint([a*s % q for a, s in zip(loss, scale)], neg, inv, pos, R, h, x, q)
    return U, S, dx, [-u*u*d % q for u, d in zip(x, dx)]


def compositions(m, n):
    if n == 1:
        yield (m,)
    else:
        for j in range(m+1):
            for tail in compositions(m-j, n-1):
                yield (j,) + tail


def integer(a):
    require(a.denominator == 1, ("nonintegral", a))
    return a.numerator


def reference(b, L, M):
    """Unscaled Gaussian moments and their directional derivatives on each axis."""
    n = len(b)
    y = [Fraction(sum(b), v) for v in b]

    def normal(k):
        return factorial(2*k) // (2**k * factorial(k))

    def radial(k):
        return prod(n-1+2*i for i in range(k))

    def K(m, j):
        r = 2*(m-j)
        return comb(2*m, 2*j) * sum(comb(r, t)*3**t*normal(3*(m-j)-t)*radial(3*j+t)
                                    for t in range(r+1))

    rows, D = [], []
    for m in range(M+1):
        rhs = [Fraction(0)]*(n+1)
        for parts in compositions(m, n):
            term = factorial(2*m)*prod(normal(3*k)*v**k/factorial(2*k)
                                       for k, v in zip(parts, y))
            rhs[0] += term
            for i, k in enumerate(parts):
                rhs[i+1] -= k*y[i]*term
        for j, row in enumerate(rows):
            entry = K(m, j)
            rhs = [v-entry*z for v, z in zip(rhs, row)]
        D.append(K(m, m))
        rows.append([v/D[m] for v in rhs])
    U = [integer(L**j*d*row[0]) for j, (d, row) in enumerate(zip(D, rows))]
    def weighted(ell):
        loss = [L**M*D[M]*sum(e*v for e, v in zip(ell, col)) for col in zip(*rows)]
        S = integer(loss[0])
        G = [integer(L*v) for v in loss[1:]]
        dx = [integer(-g/(L*v)**2) for g, v in zip(G, y)]
        return S, dx, G

    return U, D, weighted


def run(b, ell, p):
    M = len(ell)-1
    require(p > 6*M+3 and all(p%i for i in range(2, isqrt(p)+1)), "prime")
    weights = [Fraction(v, sum(b)) for v in b]
    L = lcm(*(w.numerator for w in weights))
    x = [integer(L/w) for w in weights]
    U, D, weighted = reference(b, L, M)
    S, dx, G = weighted(ell)
    basis = [tuple(int(i == j) for i in range(M+1)) for j in range(M+1)]
    tests = []
    for seed in [ell] + basis:
        value, partial, grad = weighted(seed)
        tests.append((seed, U+[value]+partial+grad))
    bound = max(abs(v) for _, values in tests for v in values)
    k = 1
    while p**k <= 2*bound:
        k += 1
    for power in sorted({1, 2, k}):
        q = p**power
        for seed, expected in tests:
            u, s, d, g = modular(x, L, seed, q)
            actual = u+[s]+d+g
            require(actual == [a % q for a in expected], (b, seed, q, actual, expected))
            if power == k:
                require([a-q if 2*a > q else a for a in actual] == expected, "signed lift")
    return dict(b=b, ell=ell, p=p, k=k, L=L, x=x, D=D, U=U, S=S, dx=dx, G=G)


def main():
    rows = [run(*case) for case in CASES]
    cert = dict(schema="C1453-scaled-v1", rows=rows)
    data = (json.dumps(cert, sort_keys=True, separators=(",", ":"))+"\n").encode("ascii")
    if sys.argv[1:] == ["--check"]:
        require(Path(__file__).with_suffix(".json").read_bytes() == data, "certificate drift")
        print(f"OK {len(rows)} fixtures")
    elif not sys.argv[1:]:
        sys.stdout.buffer.write(data)
    else:
        raise SystemExit("usage: scaled.py [--check]")


if __name__ == "__main__":
    main()
