"""Check faithful class-group relations and the conditional prime-generation bound."""

import json
from collections import Counter

from sage.all import EllipticCurve, GF, Matrix, RealBallField, ZZ, pari, prime_range, set_random_seed

from selmer_descent_rows import HERE, Marking


BOUND = 6400
# Six times the sum of the two faithful character idempotents of C6.
FAITHFUL = (2, 1, -1, -2, -1, 1)


class Divisors:
    def __init__(self, nf, automorphism):
        self.nf = nf
        self.automorphism = automorphism
        self.orbits = {}
        self.canonical = {}

    def orbit(self, prime):
        key = str(prime[1])
        p = int(prime[0])
        if (p, key) in self.orbits:
            return self.orbits[p, key]
        if p not in self.canonical:
            self.canonical[p] = {str(self.nf.idealhnf(q)): (p, i)
                                 for i, q in enumerate(self.nf.idealprimedec(p))}
        orbit = []
        image = prime
        for _ in FAITHFUL:
            orbit.append(self.canonical[p][str(self.nf.idealhnf(image))])
            image = self.nf.nfgaloisapply(self.automorphism, image)
        assert self.nf.idealhnf(image) == self.nf.idealhnf(prime)
        self.orbits[p, key] = orbit
        return orbit

    def principal_orbits(self, coordinates):
        assert len(coordinates) == 48
        alpha = pari.Col([ZZ(v) for v in coordinates])
        factors = self.nf.idealfactor(alpha)
        norm = 1
        divisor = []
        for prime, exponent in zip(*factors):
            exponent = int(exponent)
            norm *= int(prime[0]) ** (int(prime[3]) * exponent)
            divisor.append((self.orbit(prime), exponent))
        assert abs(self.nf.nfeltnorm(alpha)) == norm
        return divisor


def project(divisor, shift=0):
    result = Counter()
    for orbit, multiplicity in divisor:
        for j, weight in enumerate(FAITHFUL):
            result[orbit[(j + shift) % 6]] += multiplicity * weight
    return {key: value % 7 for key, value in result.items() if value % 7}


def generation_margin(norm_counts, discriminant, degree, real_places):
    # Corollary 2.2 of Belabas, Diaz y Diaz and Friedman, with strict N(P)^m < T.
    balls = RealBallField(128)
    length = balls(BOUND).log()
    lhs = balls(0)
    for norm, count in sorted(norm_counts.items()):
        power = norm
        while power < BOUND:
            lhs += 2 * count * balls(norm).log() / balls(power).sqrt() * (1 - balls(power).log()/length)
            power *= norm
    pi = balls.pi()
    rhs = (balls(discriminant).log()
           - degree * (balls.euler_constant() + (8*pi).log() - pi**2/(2*length))
           - real_places * (pi/2 - 4*balls.catalan_constant()/length))
    margin = lhs - rhs
    lower = ZZ((1000*margin).lower().floor())
    assert margin > lower/1000 and margin < (lower+1)/1000 and lower > 0
    return [int(lower), int(lower+1)]


def certificate():
    set_random_seed(0)
    marked = Marking(EllipticCurve([0, -1, 0, -77, 289]))
    field = marked.field
    nf = pari.nfinit(pari(field.defining_polynomial()))
    divisors = Divisors(nf, pari(marked.conjugates[1].polynomial()))
    relations = []
    inputs = json.loads((HERE / "selmer_class_relations.json").read_text())
    for coordinates in inputs:
        divisor = divisors.principal_orbits(coordinates)
        # The operator satisfies (sigma^2 - sigma + 1)J = 0.
        relations.extend(project(divisor, shift) for shift in (0, 1))

    norms = Counter()
    targets = []
    free_orbits = set()
    for prime in prime_range(BOUND):
        p = int(prime)
        fmax = 1
        while p**(fmax+1) < BOUND:
            fmax += 1
        for q in nf.idealprimedec(p, fmax):
            norm = p**int(q[3])
            assert norm < BOUND
            norms[norm] += 1
            orbit = divisors.orbit(q)
            targets.append(project([(orbit, 1)]))
            if len(set(orbit)) == 6:
                free_orbits.add(min(orbit))

    support = sorted({key for row in relations + targets for key in row})
    indices = {key: j for j, key in enumerate(support)}
    def as_matrix(rows):
        entries = {(i, indices[k]): v for i, row in enumerate(rows) for k, v in row.items()}
        return Matrix(GF(7), len(rows), len(support), entries, sparse=False)

    target = as_matrix(targets)
    relation = as_matrix(relations)
    rank = relation.rank()
    assert relation.stack(target).rank() == rank
    assert target.rank() == 2*len(free_orbits)
    degree, real = int(field.degree()), int(nf[1][0])
    disc = abs(ZZ(nf[2]))
    margin = generation_margin(norms, disc, degree, real)
    return {"strict_prime_norm_bound": BOUND, "field_discriminant_absolute": str(disc),
            "degree": degree, "real_places": real, "prime_ideals": sum(norms.values()),
            "free_orbits": len(free_orbits), "faithful_factor_base_rank": int(target.rank()),
            "input_elements": len(inputs), "principal_divisor_rank": int(rank),
            "joint_rank": int(relation.stack(target).rank()),
            "generation_inequality_margin_in_thousandths": margin}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
