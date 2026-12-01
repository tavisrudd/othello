"""Compute the mirror cyclic-cubic conductor in the quadratic subfield."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from sage.all import ZZ, pari
from fricke_seed_product_order import BAD_PRIMES, canonical_json

HERE = Path(__file__).resolve().parent


def compute():
    pari.allocatemem(500_000_000, 2_000_000_000, silent=True)
    mirror_raw = (HERE/'fricke_seed_mirror_field.json').read_bytes()
    marked_raw = (HERE/'fricke_seed_marked_field.json').read_bytes()
    original_raw = (HERE/'fricke_seed_maximal_order.json').read_bytes()
    mirror = json.loads(mirror_raw)['result']['models']
    base = pari.Polrev(json.loads(marked_raw)['base_polynomial'], 'z')
    models = {
        'L': base,
        'E2': pari.Polrev(mirror['quadratic']['absolute_polynomial_ascending'], 'z'),
        'E3': pari.Polrev(mirror['cubic']['absolute_polynomial_ascending'], 'z'),
    }
    nfs, signatures, discriminants = {}, {}, {}
    for name, polynomial in models.items():
        nf = pari.nfinit([polynomial, BAD_PRIMES])
        nfs[name] = nf
        signatures[name] = list(map(int, nf.nf_get_sign()))
        disc = abs(ZZ(nf[2]))
        remaining = disc
        factors = {}
        for p in BAD_PRIMES:
            exponent = int(disc.valuation(p))
            factors[str(p)] = exponent
            remaining //= p**exponent
        assert remaining == 1
        discriminants[name] = factors
    assert signatures == {'L':[4,6], 'E2':[4,14], 'E3':[12,18]}
    # Every real place of L is totally real in E3, because E3 has 12 real
    # embeddings. Two split in E2, producing 12 real embeddings of E=E2E3.
    signatures['E'] = [12,42]
    ranks = {name: sig[0]+sig[1]-1 for name, sig in signatures.items()}
    nf = nfs['E2']
    absolute = nf.nf_get_pol()
    generator = pari.Mod(pari('z'), absolute)
    quadratic = pari.Polrev([
        pari.Mod(pari.Polrev([pari(v) for v in row], 'z'), base)
        for row in mirror['quadratic']['relative_nonleading_coefficients']
    ]+[1], 'x')
    compatible = []
    for image in pari.nfisincl(base, nf):
        image = pari.Mod(image, absolute)
        coefficients = [pari.Mod(quadratic.polcoef(i), base).lift() for i in range(2)]
        if sum(c.subst('z', image)*generator**i for i, c in enumerate(coefficients)) == -generator**2:
            compatible.append(image)
    assert len(compatible) == 1
    image = compatible[0]
    cubic = pari.Polrev([
        pari.Polrev([pari(v) for v in row], 'z').subst('z', image)
        for row in mirror['cubic']['relative_nonleading_coefficients']
    ]+[1], 'x')
    assert all(pari.denominator(nf.nfalgtobasis(cubic.polcoef(i))) == 1 for i in range(3))
    relative_discriminant = pari.idealhnf(nf, pari.rnfdisc(nf, cubic)[0])
    assert pari.idealispower(nf, relative_discriminant, 2)
    conductor = pari.idealhnf(nf, 1)
    places = {}
    for p in BAD_PRIMES:
        rows = []
        for prime in nf.idealprimedec(p):
            exponent = int(nf.idealval(relative_discriminant, prime))
            assert exponent % 2 == 0
            if exponent:
                conductor = pari.idealmul(nf, conductor, prime)
            rows.append({'absolute_e':int(prime.pr_get_e()), 'absolute_f':int(prime.pr_get_f()),
                         'discriminant_exponent':exponent, 'conductor_exponent':exponent//2,
                         'relative_e_f':[3,1] if exponent else None})
        places[str(p)] = sorted(rows, key=lambda r:(r['absolute_e'],r['absolute_f'],r['discriminant_exponent']))
    conductor = pari.idealhnf(nf, conductor)
    assert pari.idealpow(nf, conductor, 2) == relative_discriminant
    norm_conductor = ZZ(pari.idealnorm(nf, conductor))
    assert norm_conductor == (2*7*47)**2
    expected = {'2':280,'7':94,'11':48,'47':88,'349':72}
    tower = {str(p):3*discriminants['E2'][str(p)] +
             int(ZZ(pari.idealnorm(nf, relative_discriminant)).valuation(p))
             for p in BAD_PRIMES}
    assert tower == expected
    original = {str(p): int(e) for p,e in json.loads(original_raw)['discriminant_factors']}
    assert tower == original
    # The compact generator is integral, but its relative power order need
    # not be maximal. Its discriminant is field discriminant times index².
    polynomial_discriminant = pari.idealhnf(nf, pari.poldisc(cubic))
    squared_index = pari.idealdiv(nf, polynomial_discriminant, relative_discriminant)
    assert pari.denominator(squared_index) == 1 and pari.idealispower(nf, squared_index, 2)
    index_norm, remainder = ZZ(pari.idealnorm(nf, squared_index)).sqrtrem()
    assert not remainder
    outside = index_norm
    for p in BAD_PRIMES:
        outside //= p**outside.valuation(p)
    return {'schema':1, 'mirror_field_sha256':sha256(mirror_raw).hexdigest(),
            'marked_field_sha256':sha256(marked_raw).hexdigest(),
            'original_discriminant_sha256':sha256(original_raw).hexdigest(),
            'signatures':signatures,'unit_ranks':ranks,'absolute_discriminant_exponents':tower,
            'relative_places':places,'conductor_ideal_identified_by_prime_product':True,
            'conductor_norm':str(norm_conductor),
            'power_order_index_ideal_square_check':True,
            'power_order_index_norm_bits':int(index_norm.nbits()),
            'power_order_index_norm_sha256':sha256(str(index_norm).encode()).hexdigest(),
            'power_order_index_outside_bad_set_bits':int(outside.nbits())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    output = canonical_json(compute())
    if args.check:
        if output != Path(__file__).with_suffix('.json').read_bytes():
            raise SystemExit('Torus conductor certificate differs from replay')
        print('Torus conductor certificate verified')
    else:
        print(output.decode(), end='')


if __name__ == '__main__':
    main()
