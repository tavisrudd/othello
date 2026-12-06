"""Second route to the counts at 23, sharing no code with density23.py.

Point counts are made by tabulating square roots (number of y with y^2 = f(x))
rather than by Euler's criterion; F_529 is built as F_23[r]/(r^2 - 5) (5 is a
non-square mod 23) instead of F_23[i]/(i^2 + 1); the forward roots are found by
testing all 529 elements of that model. Output is plain text, compared byte for
byte with independent.out by replay.sh.
"""
P = 23
NONSQ = 5  # r^2 = 5


def sqrt_count_table(p):
    table = [0] * p
    for y in range(p):
        table[y * y % p] += 1
    return table


SQ = sqrt_count_table(P)


def count_short(a, b):
    return 1 + sum(SQ[(x * x * x + a * x + b) % P] for x in range(P))


class G:
    """Element u + v r of F_23[r]/(r^2 - 5)."""
    __slots__ = ("u", "v")

    def __init__(self, u, v=0):
        self.u, self.v = u % P, v % P

    def __add__(self, o):
        o = o if isinstance(o, G) else G(o)
        return G(self.u + o.u, self.v + o.v)

    __radd__ = __add__

    def __mul__(self, o):
        o = o if isinstance(o, G) else G(o)
        return G(self.u * o.u + NONSQ * self.v * o.v, self.u * o.v + self.v * o.u)

    __rmul__ = __mul__

    def __pow__(self, n):
        r, b = G(1), self
        while n:
            if n & 1:
                r = r * b
            b = b * b
            n >>= 1
        return r

    def __eq__(self, o):
        return self.u == o.u and self.v == o.v

    def __hash__(self):
        return hash((self.u, self.v))

    def inverse(self):
        return self ** (P * P - 2)


FIELD = [G(u, v) for u in range(P) for v in range(P)]
SQUARES = {}
for y in FIELD:
    s = y * y
    SQUARES[s] = SQUARES.get(s, 0) + 1


def count529(a, b):
    return 1 + sum(SQUARES.get(x * x * x + a * x + b, 0) for x in FIELD)


def model(t):
    d = t + (-5)
    a = -27 * d * d * (t + 3) * (t + 27)
    b = 54 * d * d * d * (t + 27) * (t * t + 18 * t + (-27))
    return a, b


def j3(t):
    return (t + 27) * (t + 3) ** 3 * t.inverse()


def main():
    lines = []
    nons, plus, minus, js = 0, 0, 0, set()
    for a in range(P):
        for b in range(P):
            if (4 * a ** 3 + 27 * b * b) % P == 0:
                continue
            nons += 1
            tr = P + 1 - count_short(a, b)
            if tr in (3, -3):
                plus += tr == 3
                minus += tr == -3
                js.add(1728 * 4 * a ** 3 * pow(4 * a ** 3 + 27 * b * b, P - 2, P) % P)
    lines.append(f"nonsingular {nons} trace+3 {plus} trace-3 {minus} j {sorted(js)}")
    t = G(9)
    seq = [9]
    for _ in range(3):
        jj = j3(t)
        fricke = G(729) * t.inverse()
        roots = [x for x in FIELD if (x + 27) * (x + 243) ** 3 + (-1) * jj * x ** 3 == G(0)]
        forward = [x for x in roots if not x == fricke]
        rational = [x for x in forward if x.v == 0]
        sibs = [x for x in forward if x.v != 0]
        counts = sorted({count529(*model(s)) for s in sibs})
        lines.append(f"t {t.u} roots {len(roots)} forward_rational {[x.u for x in rational]} sibling_counts {counts}")
        t = rational[0]
        seq.append(t.u)
    lines.append(f"chain {seq}")
    lines.append(f"E points {1 + sum(SQ[(x ** 3 - x * x - 77 * x + 289) % P] for x in range(P))}")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
