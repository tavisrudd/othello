"""Check the signs, torsion bound and marked local norm for the trace-one equation."""
import json
from hashlib import sha256
from pathlib import Path
from sage.all import AA, GF, QQ, ZZ, EllipticCurve, PolynomialRing, gcd, matrix, pari, vector

HERE = Path(__file__).resolve().parent


def halving_reductions(places):
    reductions = []
    for prime, base_root, expected_order in ((17, 10, 16), (29, 3, 28)):
        field = GF(prime)
        ring = PolynomialRing(field, "x")
        entries = [row for row in places[str(prime)] if row[0] == base_root]
        assert len(entries) == 3
        shifts = [1 / field(d * r * r) for _, _, r, _, d in entries]
        assert len(set(shifts)) == 3
        f = ring.one()
        for shift in shifts:
            f *= ring.gen() + shift
        curve = EllipticCurve(field, [0, f[2], 0, f[1], f[0]])
        order = 1 + sum(sum(y*y == f(x) for y in field) for x in field)
        assert order == curve.cardinality() == expected_order
        reductions.append(dict(prime=prime, base_root=base_root,
                               shifts=sorted(map(int, shifts)), cardinality=int(order)))
    return reductions


def marked_norm_residue():
    field = GF(349)
    ring = PolynomialRing(field, "z")
    z = ring.gen()
    polynomial = z*z - 5*z + 1
    assert polynomial.is_irreducible()
    residue = GF(349**2, name="w", modulus=polynomial)
    w = residue.gen()
    b = field(4) / (field(5) + 2)
    assert b == 4*w/(1+w)**2
    assert not b.is_square() and not (1-b).is_square()
    assert w**350 == 1 and all(w**(350//p) != 1 for p in (2, 5, 7))
    symbols = set()
    for k in (1, 3, 5, 9, 11, 13):
        value = w**k
        product = field(4*value/(1+value)**2)
        assert not product.is_square() and not (1-product).is_square()
        x = (product/4)**(pow(7, -1, 348))
        assert 4*x**7 == product
        symbols.add(value**50)
    assert len(symbols) == 6 and 1 not in symbols
    return dict(trace=5, order=350, norm_product_residue=int(b),
                seventh_power_test=list(map(int, (w**50).polynomial().list())),
                independent_pairs_including_trivial=(1+len(symbols))**2)


def jacobian_reduction(prime, d):
    field = GF(prime)
    ring = PolynomialRing(field, "x")
    polynomial = (1-4*ring.gen()**7)/field(d)
    characteristic = pari.hyperellcharpoly(pari(polynomial))
    coefficients = [int(c) for c in characteristic.Vec()]
    counts = []
    traces = []
    for n in (1, 2, 3):
        size = prime**n
        if gcd(7, size-1) == 1:
            count = size+1
        else:
            extension = GF(size, name="b")
            step = extension.multiplicative_generator()**7
            power = extension.one()
            constant = extension(d)
            count = 1 + 2*int(constant.is_square())
            for _ in range((size-1)//7):
                value = (1-4*power)/constant
                count += 7*(1 if not value else 2*int(value.is_square()))
                power *= step
            assert power == 1
        counts.append(count)
        traces.append(size+1-count)
        assert traces[-1]+sum(coefficients[j]*traces[n-1-j] for j in range(1, n))+n*coefficients[n] == 0
    assert coefficients[0] == 1 and all(coefficients[6-j] == prime**(3-j)*coefficients[j] for j in range(3))
    return dict(prime=prime, radicand=d, point_counts=counts,
                frobenius_descending=coefficients, jacobian_order=sum(coefficients))


def surface_character():
    curve = EllipticCurve([1, -1, 0, -2, -1])
    assert curve.discriminant() == -343 and curve.conductor() == 49
    isogeny, = curve.isogenies_prime_degree(7)
    kernel = isogeny.kernel_polynomial()
    assert list(kernel) == [-1, -2, 1, 1]
    field = GF(3**6, name="u")
    reduced = curve.change_ring(field)
    roots = kernel.change_ring(field).roots(multiplicities=False)
    assert len(roots) == 3
    for x in roots:
        point = reduced.lift_x(x)
        assert 7*point == reduced(0)
        assert reduced(point[0]**3, point[1]**3) == 5*point
    residue = GF(7)
    rotation = matrix(ZZ, [[0, -1], [1, 1]])
    form = matrix(ZZ, [[2, 1], [1, 2]])
    assert rotation**3 == -rotation.parent().one()
    assert rotation.T * form * rotation == form
    generator = vector(residue, [1, -3])
    assert rotation.change_ring(residue)*generator == 3*generator
    for a in residue:
        for b in residue:
            if a and b:
                omega = a*b
                kappa, theta = a**(-2)*b**3, a**3*b**(-2)
                nu = omega**5
                j = next(j for j in range(6) if residue(3)**j == kappa/nu)
                assert nu*rotation.change_ring(residue)**j*generator == kappa*generator
                assert omega/kappa == theta
    return dict(conductor=49, discriminant=-343, kernel_polynomial=list(map(int, kernel)),
                arithmetic_frobenius_at_three=5, cyclotomic_exponent=5,
                twist_eigenvector=[1, 4], checked_character_pairs=36)


def compute():
    sources = {}
    def load(name):
        raw = (HERE / name).read_bytes()
        sources[name] = sha256(raw).hexdigest()
        return json.loads(raw)

    line = load("fricke_parity_descent.json")["seed_line_field"]["polynomial_ascending"]
    marked = load("fricke_seed_marked_field.json")
    mirror = load("fricke_seed_mirror_field.json")["result"]
    valuations = load("fricke_seed_mirror_torsion_units.json")["result"]
    ring = PolynomialRing(QQ, "z")
    z = pari("z")
    p, _, root94, _ = pari.polcompositum(pari.Polrev(line, "z"), z*z-94, 1)[0]
    assert p == pari.Polrev(marked["base_polynomial"], "z")
    base = ring(p)
    radical = ring(root94.lift())
    assert (radical**2 - 94) % base == 0
    constant, linear = mirror["raw_twisted_quadratic_nonleading_coefficients"]
    assert not linear
    d = -ring([QQ(v) for v in constant])
    embeddings = []
    for real_root in sorted(base.roots(AA, multiplicities=False)):
        signs = [int(f(real_root).sign()) for f in (radical, d)]
        embeddings.append(signs)
    assert sorted(embeddings) == [[-1,-1],[-1,1],[1,-1],[1,1]]
    rows = []
    for idx, place in enumerate(("75", "278")):
        models = mirror["models"]
        assert models["cubic"]["absolute_prime_e_f_over_base_root_at_349"][place] == [[7,1]]*3
        assert models["quadratic"]["absolute_prime_e_f_over_base_root_at_349"][place] == [[7,2]]
        group = valuations["joint_349_valuation_rows_r_s_t_qt"][place]
        assert all(sum(column) == 0 for column in zip(*group))
        rows.extend(([int(j == idx) for j in range(2)] + list(v)) for v in group)
    a = matrix(ZZ, rows)
    assert a.change_ring(GF(2)).is_invertible()
    places = load("fricke_seed_mirror_unit_exponent_sieve.json")["result"]
    anchors = places["usable_places_p_z_X_r_one_plus_r_D"]
    jacobians = []
    for p, base_root in ((17, 10), (29, 3)):
        (radicand,) = {row[4] for row in anchors[str(p)] if row[0] == base_root}
        jacobians.append(jacobian_reduction(p, radicand))
    assert gcd(*(j["jacobian_order"] for j in jacobians)) == 1
    assert not GF(349)(2).is_square()
    jacobians.append(jacobian_reduction(349, 2))
    assert jacobians[-1]["jacobian_order"] == 350**3
    return dict(schema=3, signs_sqrt94_and_quadratic_radicand=embeddings,
                valuation_matrix=rows, integer_determinant=int(a.det()),
                parity_rank=int(a.change_ring(GF(2)).rank()), inputs_sha256=sources,
                halving_reductions=halving_reductions(anchors), genus_three_reductions=jacobians,
                surface_character=surface_character(),
                marked_norm_residue=marked_norm_residue())


if __name__ == "__main__":
    print(json.dumps(compute(), sort_keys=True, indent=2))
