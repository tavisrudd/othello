"""Check the seed twist and its marked seven-isogeny on the Fricke line field."""
import argparse
import json
from pathlib import Path

from sage.all import EllipticCurve, GF, QuadraticField, pari

from fricke_cycle_pair import parameter, velu_quotient
from fricke_seed_line_isogeny import in_base, marked_data, x0_j
from fricke_seed_product_order import canonical_json

HERE = Path(__file__).resolve().parent


def certificate():
    base, _, r = marked_data()
    K = QuadraticField(94, "a")
    seed = velu_quotient(parameter(K.gen()-11)).codomain()
    twist = EllipticCurve(K, [49*seed.a4(), -343*seed.a6()])
    assert seed.quadratic_twist(-7).is_isomorphic(twist)
    j = twist.j_invariant()
    denominator = K.fractional_ideal(j).denominator()
    assert denominator.norm() == 349**4
    places = []
    for prime, order in denominator.factor():
        reduction = twist.local_data(prime)
        assert seed.has_split_multiplicative_reduction(prime)
        assert twist.has_nonsplit_multiplicative_reduction(prime)
        places.append({"sqrt94_mod_p": int(K.residue_field(prime)(K.gen())),
                       "v_j": -int(order), "kodaira": str(reduction.kodaira_symbol()),
                       "twisted_tamagawa": int(reduction.tamagawa_number())})
    assert sorted(row["v_j"] for row in places) == [-3, -1]
    assert not GF(349)(-7).is_square()

    line = json.loads((HERE / "fricke_parity_descent.json").read_bytes())["seed_line_field"]
    _, _, sqrt94, _ = pari.polcompositum(pari.Polrev(line["polynomial_ascending"], "z"),
                                        pari("z")**2-94, 1)[0]

    def embed(value):
        return pari(value[0])+sqrt94*pari(value[1])

    t = r/(1+r)
    u = in_base((t**3-8*t*t+5*t+1)/(t*(t-1)))
    assert x0_j(u) == embed(j)
    cubic = r.mod()
    x = pari.Mod(pari("y"), cubic)
    a4, a6 = map(embed, (seed.a4(), seed.a6()))

    def double(value):
        return (3*value**2+a4)**2/(4*(value**3+a4*value+a6))-2*value

    x2 = double(x)
    xs = [-7*v for v in (x, x2, double(x2))]
    A, B = map(embed, (twist.a4(), twist.a6()))
    Aq = in_base(A-10*sum(3*v**2+A for v in xs))
    Bq = in_base(B-14*sum(5*v**3+3*A*v+2*B for v in xs))
    jq = 1728*4*Aq**3/(4*Aq**3+27*Bq**2)
    assert jq == x0_j(49/u)

    nf = pari.nfinit(base)
    line_places = []
    for prime in nf.idealprimedec(349):
        jorder = int(nf.idealval(embed(j), prime))
        quotient_order = int(nf.idealval(jq, prime))
        assert jorder < 0 and quotient_order < 0
        assert quotient_order == 7*jorder or jorder == 7*quotient_order
        line_places.append({"e": int(prime.pr_get_e()), "f": int(prime.pr_get_f()),
                            "v_j": jorder, "v_quotient_j": quotient_order})
    assert sorted((v["e"], v["f"]) for v in line_places) == [(1, 1), (1, 1), (7, 1), (7, 1)]
    assert seed.discriminant().valuation(K.prime_above(7)) == 0
    norm_v7 = int(x.norm().norm().valuation(7))
    # F_3 has residue degree two. Its completion has ramification index two in D.
    assert norm_v7 == -2
    return {"seed_twist": -7, "j_quadratic_coefficients": [str(c) for c in j],
            "norm_of_j_denominator_ideal": str(denominator.norm()),
            "K_places_at_349": sorted(places, key=lambda row: row["sqrt94_mod_p"]),
            "L_places_at_349": sorted(line_places, key=lambda row: (row["e"], row["v_j"])),
            "v7_norm_of_untwisted_marked_x": norm_v7}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = canonical_json(certificate())
    if args.check:
        if result != Path(__file__).with_suffix(".json").read_bytes():
            raise SystemExit("Natural seven-isogeny certificate differs from replay")
    else:
        print(result.decode(), end="")
