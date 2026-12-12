"""C1453 item 2. Exact finite checks. No external inputs."""
import argparse
import json
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import comb, factorial, lcm, prod
from pathlib import Path

M = 5
CASES = [(1, 1, 1), (1,) * 4, (1,) * 6, (1, 2, 4, 8),
         (1, 2, 3, 5), (2, 3, 4, 6), (1, 1, 2, 4, 5)]
D = range(M + 1)


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def radial(n, k):
    return prod(n - 1 + 2*i for i in range(k))


def normal(k):
    return prod(range(1, 2*k, 2))


def matrix(n):
    # Raw E[C^(2m)] as a function of sphere moments, packet 4.3.
    return [[comb(2*m, 2*j) * sum(
        comb(2*(m-j), l) * 3**l * normal(3*(m-j)-l) * radial(n, 3*j+l)
        for l in range(2*(m-j)+1)) for j in D] for m in D]


def triangular(p, K):
    raw = [1] + [0]*M
    for x in p:
        raw = [sum(comb(2*m, 2*j)*normal(3*j)*raw[m-j]/x**j
                   for j in range(m+1)) for m in D]
    a = []
    for m, row in enumerate(K):
        a.append((raw[m]-sum(x*y for x, y in zip(row, a)))/row[m])
    return raw, a


def mul(a, b):
    return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(len(a))]


def power(a, r):
    # Unit series, a b' = r a' b.
    check(a[0] == 1, "nonunit")
    b = [F(1)]
    for k in range(1, len(a)):
        b.append(sum(((r+1)*i-k)*a[i]*b[k-i] for i in range(1, k+1))/k)
    return b


def pullback(n):
    # v = 1 + y (1+(v-1)/3)^(-1/2), branch v'(0)=1.
    v = [F(1)]
    for _ in range(2*M+1):
        v.append(power([F(1)]+[x/3 for x in v[1:]], F(-1, 2))[-1])
    density = mul(power(v[:-1], F(1-n, 2)), [i*v[i] for i in range(1, len(v))])
    return [density[2*k]*normal(k)/6**k for k in D]


def raw_series(p):
    A = [F(normal(3*k), 216**k*factorial(2*k)) for k in D]
    log_der = mul([k*A[k] for k in D], power(A, -1))
    n = len(p)
    q = [n**(k+1) if len(set(p)) == 1 else sum(x**(-k) for x in p) for k in D]
    R = [F(1)]
    for k in range(1, M+1):
        R.append(sum(q[i]*log_der[i]*R[k-i] for i in range(1, k+1))/k)
    return R


def convert(s, shifts):
    # Horner steps s_i + w tail/(1+b_i w).
    t = [s[-1]]
    for i in reversed(range(M)):
        u = [s[i], t[0]]
        for x in t[1:]:
            u.append(x-shifts[i]*u[-1])
        t = u
    return t


def strip(t, shifts):
    s = []
    for b in shifts:
        s.append(t[0])
        t = [t[1]] + [x+b*y for x, y in zip(t[2:], t[1:])]
    return s+t


def reverse(ell, shifts, column, inverse, scale, raw_scale):
    # Transpose strip, convolution, Horner and both diagonal scalings.
    g = [ell[i]*scale[i] for i in D]
    h = [g[-1]]
    for i in reversed(range(M)):
        h = [g[i]] + [x+inverse[i]*y for x, y in zip(h, h[1:]+[0])]
    h = mul(h[::-1], power(column, -1))[::-1]
    out = []
    for i, b in enumerate(shifts):
        out.append(h[0]/raw_scale[i])
        for j in range(len(h)-1, 1, -1):
            h[j-1] -= b*h[j]
        h = h[1:]
    return out + [h[0]/raw_scale[M]]


def subset(p):
    n = len(p)
    bits = [1 << i for i in range(n)]
    w = dict(zip(bits, p))
    previous = {}
    moments = []
    for k in range(2*M+1):
        rows = {}
        if k % 2 == 0:
            s = F(1)
            if k:
                d = 3*k+n-1
                pair_sum = sum(w[j]*sum(w[h]*previous[i ^ j ^ h] for h in bits)
                               / (w[i]+w[j]) for i in bits for j in bits if j != i)
                s = 3*k*pair_sum/(d-(n-1))
            moments.append(s)
            rows[0] = s
        for size in range(1 if k % 2 else 2, n+1, 2):
            for A in combinations(bits, size):
                mask = sum(A)
                J = sum(w[i]*previous[mask ^ i] for i in bits) if k else 0
                L = sum(w[i]*rows[mask ^ i ^ j] for i in A for j in A if i != j)
                rows[mask] = (-3*k*J-L)/((3*k+n+size-3)*sum(w[i] for i in A))
        if k % 2:
            check(sum(w[i]*rows[i] for i in bits) == 0, "singleton")
        else:
            check(s+sum(w[j]*rows[i+j] for i in bits for j in bits if i != j) == 0,
                  "empty row")
        previous = rows
    return moments


def wick(p):
    # Integrate residual monomials directly by pairing the first remaining leg.
    n = len(p)
    canonical = (lambda e: tuple(sorted(e))) if len(set(p)) == 1 else tuple

    @cache
    def pair(counts):
        if not any(counts):
            return F(1)
        i = next(j for j, x in enumerate(counts) if x)
        left = list(counts)
        left[i] -= 1
        total = F(0)
        for j, count in enumerate(left):
            if count:
                left[j] -= 1
                total += count*((1/p[i] if i == j else 0)-1)*pair(canonical(left))
                left[j] += 1
        return total

    terms = {(0,)*n: F(1)}
    result = []
    for k in range(2*M+1):
        if k % 2 == 0:
            result.append(sum(c*pair(e) for e, c in terms.items())/radial(n, 3*k//2))
        if k == 2*M:
            break
        new = {}
        for e, c in terms.items():
            for i, x in enumerate(p):
                key = canonical(e[:i]+(e[i]+3,)+e[i+1:])
                new[key] = new.get(key, 0)+x*c
        terms = new
    pair.cache_clear()
    return result


def bits(values):
    return [max(abs(x.numerator).bit_length() for x in values),
            max(x.denominator.bit_length() for x in values)]


def run(b):
    p = [F(i, sum(b)) for i in b]
    n = len(p)
    K = matrix(n)
    raw, a = triangular(p, K)
    raw_scale = [216**k*factorial(2*k) for k in D]
    scale = [F(raw_scale[k], K[k][k]) for k in D]
    R = raw_series(p)
    check([R[k]*raw_scale[k] for k in D] == raw, "Gaussian series")
    shifts = [F(2*i+n-2, 4) for i in range(1, M+1)]
    inverse = list(range(-1, -M-1, -1))
    I = pullback(n)
    column = convert(I, shifts)
    transformed = convert(R, shifts)
    quotient = mul(transformed, power(column, -1))
    c = strip(quotient, inverse)
    check([c[k]*scale[k] for k in D] == a, "factorial pullback")
    check(subset(p) == a, "subset")
    check(wick(p) == a, "Wick")
    if len(set(b)) == 1:
        check(a[1] == F(6*(n-2), (n+1)*(n+3)), "equal variance")
        if n == 3:
            check(a == [F(comb(2*k, k), 8**k) for k in D], "circle")
        if n == 4:
            check(a == [F(36**k*normal(k)**3, radial(4, 3*k)) for k in D], "xyz")

    adj = []
    for i in D:
        ell = [F(i == j) for j in D]
        g = reverse(ell, shifts, column, inverse, scale, raw_scale)
        check([sum(g[m]*K[m][j] for m in D) for j in D] == ell, "dual identity")
        adj.extend(g)
    L = lcm(*(x.numerator for x in p))
    for k in D:
        check(prod(b)**k % raw[k].denominator == 0, "raw denominator")
        check(L**k % raw[k].denominator == 0, "reduced raw denominator")
        check((L**k*K[k][k]) % a[k].denominator == 0, "diagonal denominator")
        check(all(K[k][j] % K[j][j] == 0 for j in range(k+1)), "column divisibility")
        check((sum(b)**(2*k)*prod(b)**(3*k)*K[k][k]) % a[k].denominator == 0,
              "Wick denominator")
    stages = dict(raw=raw, R=R, I=I, TI=column, TR=transformed, quotient=quotient,
                  c=c, sphere=a, K=sum(K, []), reverse=adj)
    return dict(b=b, even=list(map(str, a)), bits={name: bits(v) for name, v in stages.items()})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    cert = dict(schema="C1453-sphere-v1", M=M, cases=[run(b) for b in CASES])
    data = (json.dumps(cert, sort_keys=True, separators=(",", ":"))+"\n").encode("ascii")
    if args.check:
        check(Path(__file__).with_suffix(".json").read_bytes() == data, "certificate mismatch")
        print("Verified", len(CASES), "cases through degree", 2*M)
    else:
        print(data.decode("ascii"), end="")
