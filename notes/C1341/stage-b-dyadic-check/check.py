"""Finite verification for the six-axis dyadic gluing."""
from itertools import product
import subprocess
import sys

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


LABELS = (5, 0, 1, 4, 2, 3)  # 5 denotes infinity on P^1(F_5).
GENERATORS = (
    tuple(LABELS.index(5 if x == 5 else (x+1) % 5) for x in LABELS),
    tuple(LABELS.index(0 if x == 5 else 5 if x == 0 else -pow(x, -1, 5) % 5) for x in LABELS),
)
J = sp.Matrix([[0, 1, 1, 0], [1, 0, 0, 1], [0, 1, 1, 1], [1, 0, 1, 1]])


def permute(vector, permutation, prime):
    full = (*vector, -sum(vector) % prime, 0)
    reordered = [0]*6
    for i, j in enumerate(permutation):
        reordered[j] = full[i]
    return tuple((entry-reordered[5]) % prime for entry in reordered[:4])


def orbit(start, prime):
    seen, frontier = {start}, [start]
    while frontier:
        vector = frontier.pop()
        for permutation in GENERATORS:
            image = permute(vector, permutation, prime)
            if image not in seen:
                seen.add(image)
                frontier.append(image)
    return sorted(seen)


def module_check(driver, prime):
    requests = []
    vectors = set(product(range(prime), repeat=4)) - {(0,)*4}
    remaining = vectors.copy()
    while remaining:
        images = orbit(min(remaining), prime)
        requests.append(images)
        remaining.difference_update(images)

    units = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    matrices = [sp.Matrix.hstack(*(sp.Matrix(permute(v, g, prime)) for v in units))
                for g in GENERATORS]
    pairs = list(product(range(4), repeat=2))
    constraints = []
    for matrix in matrices:
        for i, j in pairs:
            constraints.append([
                int((matrix[k, j] if a == i else 0)-(matrix[i, a] if k == j else 0))
                for a, k in pairs
            ])
    requests.append(constraints)

    def wire(rows):
        values = [str(v % prime) for row in rows for v in row]
        return f"{prime} {len(rows)} {len(rows[0])} {' '.join(values)}\n"

    output = subprocess.run(
        [driver], input="".join(map(wire, requests)), text=True,
        capture_output=True, check=True,
    )
    *ranks, centralizer_rank = map(int, output.stdout.split())
    assert len(ranks) == len(requests)-1 and set(ranks) == {4}
    assert centralizer_rank == {2: 14, 3: 15}[prime]
    if prime == 2:
        assert all(x % 2 == 0 for x in J*J+J+sp.eye(4))
        assert all(all(x % 2 == 0 for x in J*M-M*J) for M in matrices)
    print(f"D_{prime}: {len(vectors)} nonzero vectors, orbit count {len(ranks)}, "
          f"all spans rank 4, centralizer dimension {16-centralizer_rank}")


EXPONENTS = (
    (0, 0, 0, 0, 0, 0),
    (0, 0, 1, 1, 2, 2),
    (0, 1, 0, 2, 2, 1),
    (0, 1, 2, 0, 1, 2),
    (0, 2, 2, 1, 0, 1),
    (0, 2, 1, 2, 1, 0),
)


def mul4(left, right):
    return 0 if left == 0 or right == 0 else 1+(left+right-2) % 3


def apply4(matrix, vector):
    result = []
    for row in matrix:
        entry = 0
        for x, y in zip(row, vector, strict=True):
            entry ^= mul4(x,y)
        result.append(entry)
    return tuple(result)


def tao_check():
    perm = (0, 1, 2, 3, 5, 4)
    for j, k in product(range(6), repeat=2):
        differences = [(row[perm[k]]-row[perm[j]]) % 3 for row in EXPONENTS]
        assert [differences.count(i) for i in range(3)] == (
            [6, 0, 0] if j == k else [2, 2, 2]
        )
    H = 6*sp.eye(5)-sp.ones(5)
    smith = smith_normal_form(H, domain=sp.ZZ)
    assert [abs(smith[i,i]) for i in range(5)] == [1, 6, 6, 6, 6]

    # As in D_p, omit column 5 and take e_i-e_4 as basis of sum zero.
    reduced = [
        [(row[perm[i]]+1) ^ (row[perm[4]]+1) for i in range(4)]
        for row in EXPONENTS[1:]
    ]
    assert reduced == [[2,2,1,1],[3,0,3,1],[2,1,0,2],[3,1,1,0],[0,2,3,2]]
    conjugate = [[mul4(x,x) for x in row] for row in reduced]
    matrix_j = J.tolist()
    vectors = list(product(range(4), repeat=4))
    for matrix, root in ((reduced, 2), (conjugate, 3)):
        assert all(apply4(matrix,apply4(matrix_j,v)) ==
                   tuple(mul4(root,a) for a in apply4(matrix,v)) for v in vectors)
        kernel = {v for v in vectors if apply4(matrix,v) == (0,)*5}
        other_root = mul4(root,root)
        assert kernel == {
            v for v in vectors if apply4(matrix_j,v) == tuple(mul4(other_root,x) for x in v)
        }
        assert len(kernel) == 4**2

    zeta = sp.symbols("zeta")
    restriction = [
        zeta**row[perm[i]]-zeta**row[perm[4]]
        for row in EXPONENTS[1:] for i in range(4)
    ]
    assert all(sp.rem(x,zeta-1,zeta) == 0 for x in restriction)
    print("Tao: Gram 6I-J, Smith 1,6,6,6,6; conjugate F4 kernels each have 16 vectors")
    print("Tao at 3: radical restriction factors through zeta-1")


def torsion_check():
    x, z, u, v = sp.symbols("x z u v")
    d = z-5
    A = -27*d**2*(z+27)*(z+243)
    B = 54*d**3*(z+27)*(z**2-486*z-19683)
    f = x**3+A*x+B
    discriminant = 11664**2*z**3*d**6*(z+27)**2
    assert sp.expand(sp.discriminant(f,x)-discriminant) == 0
    assert sp.Poly(f.subs(z,1),x,modulus=5) == sp.Poly(x**3+x-1,x,modulus=5)
    assert sp.Poly(f.subs(z,1),x,modulus=5).is_irreducible

    x3 = -9*d*(z+27)
    psi3 = 3*x**4+6*A*x**2+12*B*x-A**2
    cubic, remainder = sp.div(psi3,3*(x-x3),x)
    assert remainder == 0
    expected = sp.Poly(x**3-6*x**2-6*x-5,x,modulus=13)
    assert sp.Poly(cubic.subs(z,1),x,modulus=13) == expected and expected.is_irreducible
    good_shift = (x3+192)/576-3
    assert sp.expand(good_shift-sp.Rational(4,3)+(z+11)**2/64) == 0
    w = 729/z
    twist_squared = 9*(5*z-729)/(z**2*d)
    assert sp.cancel(3*(w-5)*(w+27)/twist_squared-x3) == 0
    print("Torsion: 2-discriminant square on marking cover; simple cubic controls at 5,13")
    print("Torsion: actual reciprocal 3-line and dyadic x-shift identities")

    q, ell, h, kappa, pi = sp.symbols("q ell h kappa pi")
    model = (-h/2)**2+h*(-h/2)-(h*q/2)**3-2*kappa*(h*q/2)**2-ell*h*q/2
    formal = sp.cancel(-8*model/h**3)
    assert sp.cancel(formal-(q**3+4*kappa*q**2/h+4*ell*q/h**2+2/h)) == 0
    scaled = sp.expand(formal.subs({q:pi*q, kappa:pi**2, ell:pi*ell}))
    # Replace the rational constants 2 and 4 by their matching powers of pi.
    terms = [sp.cancel(scaled.coeff(q,j)/pi**3) for j in range(4)]
    assert terms == [2/(h*pi**3),4*ell/(pi*h**2),4*pi/h,1]
    expected_terms = [1/h,ell*pi**5/h**2,pi**7/h,1]
    assert all(
        sp.rem(sp.together(term-expected).as_numer_denom()[0],pi**3-2,pi) == 0
        for term,expected in zip(terms,expected_terms,strict=True)
    )
    assert sp.cancel((5*u**2-729)/(u**2-5)+11).subs(u,7+2*v).cancel() == (
        16*v*(7+v)/(11+7*v+v*v)
    ).cancel()
    # Fixed C1339 change x_short=576*x-192, y_short=24^3*y.
    C = (3*192**2+A)/576**2
    D = (-192**3-192*A+B)/576**3
    assert C.subs(z,-11) == -77 and D.subs(z,-11) == 289
    zv = -11+16*v*(7+v)/(11+7*v+v*v)
    U = sp.cancel((((18+3*C+D)/4-19).subs(z,zv))/(2*v))
    assert U.subs(v,0) == -sp.Rational(161,11)
    print("Dyadic model: formal 2-torsion cubic, pi^5 and pi^7 corrections, full-disc parameter")
    print("Dyadic cover: h²=19+2vU(v), U(0)=−161/11")


if __name__ == "__main__":
    for field in (2,3):
        module_check(sys.argv[1],field)
    tao_check()
    torsion_check()
