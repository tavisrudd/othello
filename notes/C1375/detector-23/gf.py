"""Minimal exact arithmetic in F_{p^N} = F_p[x]/(f), f the first monic irreducible of degree N
in a fixed deterministic search order.  Elements are tuples of N ints (low degree first).
Pure Python; written for C1375 detector-23 (no CAS dependency)."""
from itertools import product


def _ptrim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def _pmod(a, f, p):
    a = list(a)
    df = len(f) - 1
    inv_lead = pow(f[-1], -1, p)
    while len(a) - 1 >= df and a:
        c = (a[-1] * inv_lead) % p
        if c:
            sh = len(a) - 1 - df
            for i, fi in enumerate(f):
                a[sh + i] = (a[sh + i] - c * fi) % p
        a.pop()
        a = _ptrim(a) if a and a[-1] == 0 else a
    return _ptrim(a)


def _pmul(a, b, p):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                out[i + j] = (out[i + j] + ai * bj) % p
    return _ptrim(out)


def _psub(a, b, p):
    n = max(len(a), len(b))
    return _ptrim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(n)])


def _pgcd(a, b, p):
    a, b = _ptrim(a), _ptrim(b)
    while b:
        a, b = b, _pmod(a, b, p)
    return a


def _xpow_mod(e, f, p):
    """x^e mod f."""
    result, base = [1], [0, 1]
    while e:
        if e & 1:
            result = _pmod(_pmul(result, base, p), f, p)
        base = _pmod(_pmul(base, base, p), f, p)
        e >>= 1
    return result


def _prime_factors(n):
    out, d = [], 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def is_irreducible(f, p):
    """Rabin test for monic f (coefficient list, low first)."""
    N = len(f) - 1
    if _ptrim(_psub(_xpow_mod(p**N, f, p), [0, 1], p)):
        return False
    for q in _prime_factors(N):
        g = _pgcd(f, _psub(_xpow_mod(p ** (N // q), f, p), [0, 1], p), p)
        if len(g) > 1:
            return False
    return True


def first_irreducible(p, N):
    if N == 1:
        return [0, 1]
    for tail in product(range(p), repeat=N):  # tail = (c_0,...,c_{N-1}), c_0 varies slowest
        f = list(reversed(tail)) + [1]
        if f[0] and is_irreducible(f, p):
            return f
    raise ValueError("no irreducible")


class GF:
    def __init__(self, p, N):
        self.p, self.N = p, N
        self.mod = first_irreducible(p, N)
        self.q = p**N
        self.zero = (0,) * N
        self.one = (1,) + (0,) * (N - 1)
        self._nonres = None
        # reduction table: x^(N+k) for k = 0..N-2
        self._red = []
        cur = [0] * N + [1]
        for _ in range(N - 1):
            r = _pmod(cur, self.mod, p)
            self._red.append(tuple(r + [0] * (N - len(r))))
            cur = [0] + cur
        self.gen = tuple(([0, 1] + [0] * (N - 2))[:N]) if N > 1 else (0,)

    # --- constructors / predicates
    def c(self, n):
        return (n % self.p,) + (0,) * (self.N - 1)

    def is_prime_field(self, a):
        return all(v == 0 for v in a[1:])

    # --- ring ops
    def add(self, a, b):
        p = self.p
        return tuple((x + y) % p for x, y in zip(a, b))

    def sub(self, a, b):
        p = self.p
        return tuple((x - y) % p for x, y in zip(a, b))

    def neg(self, a):
        p = self.p
        return tuple((-x) % p for x in a)

    def smul(self, k, a):
        p = self.p
        return tuple((k * x) % p for x in a)

    def mul(self, a, b):
        N, p = self.N, self.p
        if N == 1:
            return ((a[0] * b[0]) % p,)
        out = [0] * (2 * N - 1)
        for i in range(N):
            ai = a[i]
            if ai:
                for j in range(N):
                    out[i + j] += ai * b[j]
        res = out[:N]
        for k in range(N - 1):
            ck = out[N + k] % p
            if ck:
                rk = self._red[k]
                for i in range(N):
                    res[i] += ck * rk[i]
        return tuple(v % p for v in res)

    def sq(self, a):
        return self.mul(a, a)

    def pow(self, a, e):
        result, base = self.one, a
        while e:
            if e & 1:
                result = self.mul(result, base)
            base = self.mul(base, base)
            e >>= 1
        return result

    def inv(self, a):
        if a == self.zero:
            raise ZeroDivisionError("inverse of zero")
        p = self.p
        # extended Euclid in F_p[x]
        r0, r1 = list(self.mod), _ptrim(list(a))
        s0, s1 = [], [1]
        while len(r1) > 1:
            # polynomial division r0 = qq*r1 + rem
            qq = [0] * (len(r0) - len(r1) + 1)
            rem = list(r0)
            inv_lead = pow(r1[-1], -1, p)
            while len(rem) >= len(r1) and rem:
                cft = (rem[-1] * inv_lead) % p
                sh = len(rem) - len(r1)
                qq[sh] = cft
                for i, ri in enumerate(r1):
                    rem[sh + i] = (rem[sh + i] - cft * ri) % p
                rem = _ptrim(rem)
            r0, r1 = r1, rem
            s0, s1 = s1, _psub(s0, _pmul(qq, s1, p), p)
        # r1 is a nonzero constant
        k = pow(r1[0], -1, p)
        s = [(k * v) % p for v in s1]
        s = _pmod(s, self.mod, p) if len(s) > self.N else s
        return tuple(s + [0] * (self.N - len(s)))

    def div(self, a, b):
        return self.mul(a, self.inv(b))

    def frob(self, a, k=1):
        return self.pow(a, self.p**k)

    # --- square roots (Tonelli-Shanks)
    def is_square(self, a):
        return a == self.zero or self.pow(a, (self.q - 1) // 2) == self.one

    def _nonresidue(self):
        if self._nonres is None:
            for coeffs in product(range(self.p), repeat=self.N):
                z = tuple(reversed(coeffs))
                if z != self.zero and not self.is_square(z):
                    self._nonres = z
                    break
        return self._nonres

    def sqrt(self, a):
        if a == self.zero:
            return self.zero
        q = self.q
        Q, S = q - 1, 0
        while Q % 2 == 0:
            Q //= 2
            S += 1
        z = self._nonresidue()
        M, c, t, R = S, self.pow(z, Q), self.pow(a, Q), self.pow(a, (Q + 1) // 2)
        while t != self.one:
            i, tt = 0, t
            while tt != self.one:
                tt = self.mul(tt, tt)
                i += 1
                if i == M:
                    raise ValueError("not a square")
            bb = c
            for _ in range(M - i - 1):
                bb = self.mul(bb, bb)
            M, c = i, self.mul(bb, bb)
            t, R = self.mul(t, c), self.mul(R, bb)
        assert self.mul(R, R) == a
        return R
