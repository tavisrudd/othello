"""C1354 Stage 2a, Task 1: exact (sympy) inputs to the degree bound and to the
kernel theorem.

  1. The Gauss-Manin matrix of (dX/Y, X dX/Y) equals the factored form used in
     kernel_certificate.py.
  2. Frames: at a = 2 the good frame omega' = (a-2)^(1/2) omega has
     Kodaira-Spencer coefficient (a-2) M01 = 1/(4(a+1)(a+2)), equal to 1/48 at
     a = 2; at a = oo, omega = w omega' with w = 1/a; at a = -1, -2 the BST
     model is minimal and nodal (Delta, c4 in family_data.out of Stage 1).
  3. Group cohomology of the integer monodromy (free group on the loops at
     -2, -1, 2; loop at oo is the inverse product): dim H^1 = 8 and
     dim of the parabolic subspace (locally coboundary at all four
     punctures) = 5.
  4. The lattice of admissible integral cocycle normalizations used for the
     Tate cocycle (printed for Task 2).

Replay: uv run -q --with sympy python exact_checks.py
"""
import sympy as sp

a, x = sp.symbols("a x")
A2 = 2 * a * (a - 2)
A4 = (a - 2) ** 2 * (a + 2) ** 2
f = x**3 + A2 * x**2 + A4 * x
fa, fx = sp.diff(f, a), sp.diff(f, x)
rows = []
for j in (0, 1):
    al, be, h0, h1, h2 = sp.symbols("al be h0 h1 h2")
    h = h0 + h1 * x + h2 * x**2
    expr = sp.expand(-sp.Rational(1, 2) * x**j * fa
                     - ((al + be * x + sp.diff(h, x)) * f - sp.Rational(1, 2) * h * fx))
    sol = sp.solve(sp.Poly(expr, x).all_coeffs(), [al, be, h0, h1, h2], dict=True)
    assert len(sol) == 1
    rows.append([sol[0][al], sol[0][be]])
M = sp.Matrix(rows)
D = 4 * (a - 2) * (a + 1) * (a + 2)
Mf = sp.Matrix([[-3 * a * (a + 2), 1], [-(a - 2) ** 2 * (a + 2) ** 2, 3 * a * (a + 2)]]) / D
print("1. GM matrix equals factored form:", sp.simplify(M - Mf) == sp.zeros(2, 2))
print("   trace:", sp.simplify(M.trace()))

ks2 = sp.factor((a - 2) * M[0, 1])
print("2. KS coefficient in good frame at a=2:", ks2, "value", ks2.subs(a, 2))
# KS at oo in frame omega' = a omega, eta' = eta / a (X = a^2 X'): coefficient of eta' in nabla omega'
w = sp.symbols("w")
ks_inf = sp.factor((a * M[0, 1] * a).subs(a, 1 / w) * (-1 / w**2))  # d/dw = -a^2 d/da
print("   KS coefficient at oo in frame (a omega, eta/a), d/dw:", ks_inf, " at w=0:", sp.limit(ks_inf, w, 0))


def sym3(Mi):
    P, Q = sp.symbols("P Q")
    pn = P * Mi[0][0] + Q * Mi[1][0]
    qn = P * Mi[0][1] + Q * Mi[1][1]
    mons = [P**3, P**2 * Q, P * Q**2, Q**3]
    new = [pn**3, pn**2 * qn, pn * qn**2, qn**3]
    return sp.Matrix(4, 4, lambda i, j: sp.Poly(sp.expand(new[i]), P, Q).coeff_monomial(mons[j]))


Ms = {"-2": [[1, 0], [-4, 1]], "-1": [[1, 1], [0, 1]], "2": [[-1, 0], [0, -1]]}
N = {k: sym3(v) for k, v in Ms.items()}
I4 = sp.eye(4)

# Z^1 = V^3 (cocycle values on free generators), B^1 = {((N_g - I) v)_g}
B = sp.Matrix.vstack(*[N[k] - I4 for k in ("-2", "-1", "2")])
dimB = B.rank()
print("3. dim Z^1 = 12, dim B^1 =", dimB, ", dim H^1 =", 12 - dimB)
# parabolic: cocycle value at each generator in image of (N_g - I); at oo the value of the
# product loop must lie in image of (N_oo - I).  Cocycle of product g1 g2 g3 (left action):
# c(g1 g2 g3) = c1 + N1 c2 + N1 N2 c3.
c = sp.symbols("c0:12")
cv = [sp.Matrix(c[4 * i:4 * i + 4]) for i in range(3)]
conds = []
gens = ("-2", "-1", "2")
for i, k in enumerate(gens):
    Im = (N[k] - I4).columnspace()
    comp = sp.Matrix.hstack(*Im).T.nullspace() if Im else [sp.eye(4)[:, r] for r in range(4)]
    for vec in comp:
        conds.append((vec.T * cv[i])[0])
prod_val = cv[0] + N["-2"] * cv[1] + N["-2"] * N["-1"] * cv[2]
Nprod = N["-2"] * N["-1"] * N["2"]
Im = (Nprod - I4).columnspace()
comp = sp.Matrix.hstack(*Im).T.nullspace() if Im else [sp.eye(4)[:, r] for r in range(4)]
for vec in comp:
    conds.append((vec.T * prod_val)[0])
C = sp.Matrix([[sp.diff(e, ci) for ci in c] for e in conds])
dimZpar = 12 - C.rank()
print("   local-coboundary conditions:", len(conds), " dim Z^1_par =", dimZpar,
      " dim H^1_par =", dimZpar - dimB)
print("   monodromy of the product loop (inverse of loop at oo), unipotent:", sp.Matrix(Ms["-2"]) * sp.Matrix(Ms["-1"]) * sp.Matrix(Ms["2"]))
