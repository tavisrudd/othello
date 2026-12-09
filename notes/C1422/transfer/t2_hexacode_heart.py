"""C1422 transfer test T2 (exact, sympy): the golden eigenspace of the order-six conference matrix
reduced at the prime 2 of Z[phi] (residue field F_4), against the hexacode and the heart
H = (sum-zero)/<1> of F_2^6; and which of the five A5-stable halves of H (x) E[2] are stable under
the three possible reductions O/2 of a CM order."""
import itertools, os, sys, sympy as sp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python -I drops the script directory
from pencil import S
r5 = sp.sqrt(5)
def to_f4(x):
    """Reduce a + b*sqrt5 = (a-b) + 2b*phi in Z[phi]_(2) to F_4 = {0,1,w,w+1} encoded as (c0, c1)."""
    x = sp.nsimplify(sp.expand(x)); a = x.subs(r5, 0); b = sp.simplify((x - a) / r5)
    u, v = sp.Rational(a - b), sp.Rational(2 * b)
    assert u.q % 2 == 1 and v.q % 2 == 1, "not 2-integral"
    return (u.p * pow(u.q, -1, 2) % 2, v.p * pow(v.q, -1, 2) % 2)
def f4_add(x, y): return (x[0] ^ y[0], x[1] ^ y[1])
def f4_mul(x, y):  # w^2 = w + 1
    a, b = x; c, d = y
    return ((a & c) ^ (b & d), (a & d) ^ (b & c) ^ (b & d))
F4 = [(0, 0), (1, 0), (0, 1), (1, 1)]
def span(gens):
    words = set()
    for coeffs in itertools.product(F4, repeat=len(gens)):
        w = [(0, 0)] * 6
        for cf, g in zip(coeffs, gens):
            w = [f4_add(wi, f4_mul(cf, gi)) for wi, gi in zip(w, g)]
        words.add(tuple(w))
    return words
def wt_enum(code):
    out = {}
    for w in code:
        k = sum(1 for a in w if a != (0, 0)); out[k] = out.get(k, 0) + 1
    return dict(sorted(out.items()))
codes = {}
for sign in (1, -1):
    M = sp.Matrix(6, 6, lambda i, j: (sign * r5 if i == j else 0) + S[i][j])
    R, piv = M.rref(simplify=True)
    assert len(piv) == 3
    gens = [[to_f4(R[i, j]) for j in range(6)] for i in range(3)]
    code = span(gens); codes[sign] = code
    print(f"W_({'+' if sign > 0 else '-'}sqrt5) mod 2: pivots {piv}, |code| = {len(code)}, weight enumerator {wt_enum(code)}")
conj = lambda w: tuple(f4_mul(a, a) for a in w)
print("Frobenius conjugate of W_+ equals W_- :", {conj(w) for w in codes[1]} == codes[-1])
def herm(u, v):
    t = (0, 0)
    for a, b in zip(u, v): t = f4_add(t, f4_mul(a, f4_mul(b, b)))
    return t
print("W_+ Hermitian self-orthogonal:", all(herm(u, v) == (0, 0) for u in codes[1] for v in codes[1]))
one = tuple([(1, 0)] * 6)
sumzero = lambda w: (sum(a[0] for a in w) % 2, sum(a[1] for a in w) % 2) == (0, 0)
cls = lambda w: min(tuple(f4_add(a, l) for a in w) for l in F4)   # class modulo F_4 . all-ones
for sign in (1, -1):
    code = codes[sign]; sz = {w for w in code if sumzero(w)}
    print(f"sign {sign:+d}: all-ones in code: {one in code}; |code ∩ sum-zero| = {len(sz)}; "
          f"image in (sum-zero)/(F_4.1) has {len({cls(w) for w in sz})} elements")
inter = codes[1] & codes[-1]
print("|W_+ ∩ W_-| =", len(inter), "; contains all-ones:", one in inter)
img = lambda code: {cls(w) for w in code if sumzero(w)}
print("images of W_+ and W_- in H (x) F_4 (256 elements) meet in", len(img(codes[1]) & img(codes[-1])), "element(s); their sum has",
      len({cls(tuple(f4_add(a, b) for a, b in zip(x, y))) for x in codes[1] for y in codes[-1]}), "elements")
# A5 invariance under the permutation action (signs vanish mod 2): generators of PSL2(5) on labels 0..4, inf=5
tr = [1, 2, 3, 4, 0, 5]                      # x -> x + 1
inv = {0: 5, 5: 0, 1: 4, 4: 1, 2: 2, 3: 3}   # x -> -1/x
for name, g in (("x+1", tr), ("-1/x", [inv[i] for i in range(6)])):
    print(f"W_+ stable under the permutation {name}:", {tuple(w[g[i]] for i in range(6)) for w in codes[1]} == codes[1])
# Five F_4-lines of F_4 (x) E[2] = F_4^2 and their stability under 1 (x) g, g in M_2(F_2)
lines = {"rational [1:0]": ((1, 0), (0, 0)), "rational [0:1]": ((0, 0), (1, 0)), "rational [1:1]": ((1, 0), (1, 0)),
         "golden [1:w]": ((1, 0), (0, 1)), "golden [1:w^2]": ((1, 0), (1, 1))}
def act(g, v): return tuple(f4_add(f4_mul((g[i][0], 0), v[0]), f4_mul((g[i][1], 0), v[1])) for i in range(2))
def same_line(u, v): return any(tuple(f4_mul(l, a) for a in u) == v for l in F4[1:])
cases = {"2 inert, O/2 = F_4 (order-3 unit)": [[0, 1], [1, 1]], "2 split, O/2 = F_2 x F_2 (idempotent)": [[1, 0], [0, 0]],
         "2 ramified or even conductor, O/2 = F_2[e] (nilpotent)": [[0, 1], [0, 0]]}
for cname, g in cases.items():
    st = [n for n, v in lines.items() if act(g, v) == ((0, 0), (0, 0)) or same_line(act(g, v), v)]
    print(f"{cname}: stable sheets = {st}")
