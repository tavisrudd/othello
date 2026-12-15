"""Independent symbolic transfer for T_k(m,n): subsets of an m x n grid (origin included) in which
every member has at most k strict predecessors. Built column by column, rows compressed."""
import sys, time
from itertools import product
import sympy as sp
from sympy.polys.matrices import DomainMatrix

u, v, x, y, t = sp.symbols("u v x y t")


def steps(state, k):
    """state = (counts of usable rows bottom-up, marks of the gaps g_0..g_r). Yields (new_rows, next_state)."""
    c, g = state
    r = len(c)
    cum = [0]
    for ci in c:
        cum.append(cum[-1] + ci)
    out = []

    # walk positions bottom-up: gap 0, row 1, gap 1, ..., row r, gap r
    def rec(pos, placed, rows, gaps, new):
        # rows: list of counts built so far; gaps: list of marks built so far (len(gaps) == len(rows) + 1 after a gap)
        if pos == 2 * r + 1:
            if placed:
                out.append((new, list(rows), list(gaps)))
            return
        if pos % 2 == 0:                                   # gap i
            i = pos // 2
            if not g[i]:
                rec(pos + 1, placed, rows, gaps + [0], new)
                return
            rec(pos + 1, placed, rows, gaps + [1], new)    # still to be used later
            a = 1
            while cum[i] + placed + a - 1 <= k:            # a new rows here, each holding one cell of this column
                for marks in product((0, 1), repeat=a + 1):
                    rws, gps = list(rows), list(gaps)
                    for j in range(a):
                        gps.append(marks[j])
                        rws.append(1)
                    gps.append(marks[a])
                    rec(pos + 1, placed + a, rws, gps, new + a)
                a += 1
        else:                                              # row i
            i = (pos + 1) // 2
            rec(pos + 1, placed, rows + [c[i - 1]], gaps, new)
            if cum[i] + placed <= k:
                rec(pos + 1, placed + 1, rows + [c[i - 1] + 1], gaps, new)

    rec(0, 0, [], [], 0)
    res = []
    for new, rows, gaps in out:
        tot, keep = 0, 0
        for ci in rows:
            if tot + ci <= k:
                tot += ci
                keep += 1
            else:
                break
        if any(gaps[keep + 1:]):
            continue                                       # a promised row could never be inserted
        res.append((new, (tuple(rows[:keep]), tuple(gaps[:keep + 1]))))
    return res


def solve(k):
    start = ((), (1,))
    idx, todo, trans = {start: 0}, [start], {}
    while todo:
        s = todo.pop()
        trans[s] = steps(s, k)
        for _, nxt in trans[s]:
            if nxt not in idx:
                idx[nxt] = len(idx)
                todo.append(nxt)
    n = len(idx)
    K = sp.QQ.frac_field(u, v)
    A = [[K.zero] * n for _ in range(n)]
    b = [[K.zero] for _ in range(n)]
    for s, i in idx.items():
        A[i][i] = K.one
        if not any(s[1]):
            b[i][0] = K.one
        for new, nxt in trans[s]:
            A[i][idx[nxt]] -= K.convert(u * v ** new)
    sol = DomainMatrix(A, (n, n), K).lu_solve(DomainMatrix(b, (n, 1), K))
    F = 1 + sol.to_Matrix()[0, 0]                          # empty set + nonempty compressed sets
    G = sp.cancel(sp.together(F.subs({u: x / (1 - x), v: y / (1 - y)}, simultaneous=True) / ((1 - x) * (1 - y))))
    return n, sp.factor(F), G


def brute(k, m, n):
    cells = [(i, j) for i in range(m) for j in range(n)]
    below = [sum(1 << b for b, e in enumerate(cells) if e != c and e[0] <= c[0] and e[1] <= c[1]) for c in cells]
    return sum(1 for M in range(1 << len(cells))
               if all(bin(M & below[i]).count("1") <= k for i in range(len(cells)) if M >> i & 1))


def series_coeffs(G, deg):
    num, den = sp.fraction(G)
    num, den = sp.Poly(num, x, y), sp.Poly(den, x, y)
    c0 = den.coeff_monomial((0, 0))
    co = {}
    dn = {mon: cf for mon, cf in den.terms()}
    nm = {mon: cf for mon, cf in num.terms()}
    for a in range(deg + 1):
        for b in range(deg + 1):
            val = nm.get((a, b), 0) - sum(cf * co.get((a - i, b - j), 0) for (i, j), cf in dn.items()
                                          if (i, j) != (0, 0) and i <= a and j <= b)
            co[(a, b)] = sp.Rational(val, c0)
    return co


s_, p_ = 1 - x - y, x * y
claimed = {0: (sp.Integer(1), s_), 1: (s_, s_ ** 2 + p_ * s_ - p_),
           2: (s_ * (s_ ** 2 + p_ * s_ - 2 * p_), s_ ** 4 + p_ * s_ ** 3 - p_ * s_ ** 2 - p_ * s_ - p_ ** 2)}
for k in range(int(sys.argv[1]) + 1):
    t0 = time.time()
    n, F, G = solve(k)
    num, den = sp.fraction(G)
    den = sp.expand(den)
    lead = sp.Poly(den, x, y).coeff_monomial((0, 0))
    num, den = sp.expand(num / lead), sp.expand(den / lead)
    co = series_coeffs(num / den, 7)
    lim = 4
    ok = all(co[(a, b)] == brute(k, a, b) for a in range(lim + 1) for b in range(lim + 1) if a * b <= 16)
    print(f"k={k}: {n} states, {time.time() - t0:.1f}s, series = exhaustive counts: {ok}; total degree of denominator",
          sp.Poly(den, x, y).total_degree())
    if k in claimed:
        cn, cd = claimed[k]
        print("   equals the stated rational function:", sp.simplify(num * cd - den * cn) == 0,
              "; denominator identical:", sp.expand(den - cd) == 0 or sp.expand(den + cd) == 0)
    else:
        print("   denominator:", sp.factor(den))
        print("   numerator:", sp.factor(num))
    d1 = sp.Poly(sp.expand(den.subs({x: t, y: t})), t)
    roots = sorted(r for r in (sp.N(z, 12) for z in d1.nroots(n=15)) if abs(sp.im(r)) < 1e-9 and sp.re(r) > 0)
    allr = sorted((abs(sp.N(z, 12)) for z in d1.nroots(n=15)))
    tk = sp.re(roots[0])
    print(f"   least positive pole t_k = {tk}, least modulus of any root = {allr[0]}, c_k = {-2 * sp.log(tk, 2).evalf(10)}",
          "; diagonal T_k(R,R), R=1..6:", [co[(a, a)] for a in range(1, 7)])
