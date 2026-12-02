"""Check the two archimedean signs and the valuation parity in the trace-one obstruction."""
import json
from hashlib import sha256
from pathlib import Path
from sage.all import AA, GF, QQ, ZZ, PolynomialRing, matrix, pari

HERE = Path(__file__).resolve().parent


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
    return dict(schema=1, signs_sqrt94_and_quadratic_radicand=embeddings,
                valuation_matrix=rows, integer_determinant=int(a.det()),
                parity_rank=int(a.change_ring(GF(2)).rank()), inputs_sha256=sources)


if __name__ == "__main__":
    print(json.dumps(compute(), sort_keys=True, indent=2))
