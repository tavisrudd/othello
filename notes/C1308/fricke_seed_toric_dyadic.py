"""The dyadic local projector on transverse ordered pairs modulo sixteen."""

import argparse
import hashlib
import json
from itertools import combinations, product
from pathlib import Path


HERE = Path(__file__).resolve().parent
PHASES = HERE / "fricke_seed_heegner_phases.json"
CERTIFICATE = HERE / "fricke_seed_toric_dyadic.json"
IDENTITY = (1, 0, 0, 1)
OMEGA = (0, -1, 1, -1)
SWAP = (0, 1, 1, 0)
ROOTS_4 = ((1, 0), (0, 1), (-1, 0), (0, -1))
TWIST_LOGS = {((-1)**sign * 5**power) % 16: power
              for sign, power in product(range(2), range(4))}


def multiply(g, h, modulus=16):
    a, b, c, d = g
    e, f, i, j = h
    return tuple(x % modulus for x in
                 (a*e+b*i, a*f+b*j, c*e+d*i, c*f+d*j))


def determinant(g):
    a, b, c, d = g
    return a*d-b*c


def adjugate(g):
    a, b, c, d = g
    return d, -b, -c, a


def canonical(g):
    inverse = pow(next(x for x in g if x % 2), -1, 16)
    return tuple(inverse*x % 16 for x in g)


def projective_group():
    return [g for g in product(range(16), repeat=4)
            if determinant(g) % 2 and next(x for x in g if x % 2) == 1]


def torus(a, b):
    """Multiplication by a + b omega on the basis (1, omega)."""
    return a, -b, b, a-b


def torus_coordinates():
    """Coordinates on principal units modulo rational units and sixteen."""
    coordinates = {}
    first = IDENTITY
    for j in range(2):
        second = IDENTITY
        for k in range(4):
            coordinates[canonical(multiply(first, second))] = (j, k)
            second = multiply(second, torus(1, 4))
        first = multiply(first, torus(1, 2))
    principal = {canonical(torus(a, b)) for a in range(1, 16, 2)
                 for b in range(0, 16, 2)}
    assert set(coordinates) == principal and len(coordinates) == 8
    return coordinates


def primitive_principal_exponent(a, b, mu, coordinates):
    """The exponent of i on a + b omega after the inverse quartic twist."""
    t = torus(a, b)
    j, k = coordinates[canonical(t)]
    return (2*j + mu*k - TWIST_LOGS[determinant(t) % 16]) % 4


def trace_pairing(beta, matrix):
    a, b, c, d = beta
    e, f, i, j = matrix
    return (a*e+b*i+c*f+d*j) % 2


def primitive_iwahori_character(g, mu, coordinates, twist):
    """Trace on the mod-two Iwahori, times the restoring quartic twist."""
    if tuple(x % 2 for x in g) != IDENTITY:
        # Its nontrivial mod-two permutation swaps the two deep weight spaces.
        return 0, 0
    if g[1] % 4 != -g[2] % 4 or g[3] % 4 != (g[0]-g[2]) % 4:
        # The first congruence layer lies outside the commutator radical.
        return 0, 0

    a, b = g[0] % 4, g[2] % 4
    u = torus(a, b)
    inverse = pow(determinant(u), -1, 8)
    remainder = multiply(tuple(inverse*x for x in adjugate(u)), g, 8)
    assert tuple(x % 4 for x in remainder) == IDENTITY
    layer = tuple((x-y)//4 for x, y in zip(remainder, IDENTITY))
    omega_squared = multiply(OMEGA, OMEGA, 2)
    beta, conjugate = (OMEGA, omega_squared) if mu == 1 else (omega_squared, OMEGA)
    direct = primitive_principal_exponent(a, b, mu, coordinates) + twist
    other = primitive_principal_exponent(a-b, -b, mu, coordinates) + twist
    sign = (-1)**trace_pairing(beta, layer)
    other_sign = (-1)**trace_pairing(conjugate, layer)
    return tuple(2*(sign*x + other_sign*y)
                 for x, y in zip(ROOTS_4[direct % 4], ROOTS_4[other % 4]))


def distance_one_character(g, mu, coordinates):
    """Trace on the conductor-eight newvector's Mackey summand."""
    real, imaginary = 0, 0
    twist = TWIST_LOGS[determinant(g) % 16]
    # These representatives send the second basis line to the three mod-two lines.
    for representative in (IDENTITY, SWAP, (1, 1, 0, 1)):
        h = multiply(multiply(adjugate(representative), g), representative)
        a, b, c, d = h
        if b % 2 == 0:
            x, y = primitive_iwahori_character((a % 8, b//2, 2*c % 8, d % 8),
                                                mu, coordinates, twist)
            real += x
            imaginary += y
    assert imaginary == 0
    return real


def projective_lines(modulus):
    return [(1, x) for x in range(modulus)] + [(x, 1) for x in range(0, modulus, 2)]


def transverse(v, w):
    return (v[0]*w[1]-v[1]*w[0]) % 2


def act_on_line(g, v):
    a, b, c, d = g
    x, y = v
    x, y = a*x+b*y, c*x+d*y
    if x % 2:
        return 1, y*pow(x, -1, 16) % 16
    return x*pow(y, -1, 16) % 16, 1


def reduce_line(v):
    return tuple(x % 8 for x in v)


def checkerboard_pairs():
    return [(v, w) for v, w in combinations(projective_lines(8), 2) if transverse(v, w)]


def checkerboard_action(g, pairs, reversal=-1):
    """Return each column's destination and sign on the checkerboard basis."""
    lookup = {(v, w): (j, 1) for j, (v, w) in enumerate(pairs)}
    lookup.update({(w, v): (j, reversal) for j, (v, w) in enumerate(pairs)})
    action = []
    for v, w in pairs:
        v_lift, w_lift = act_on_line(g, v), act_on_line(g, w)
        v_base, w_base = reduce_line(v_lift), reduce_line(w_lift)
        j, sign = lookup[v_base, w_base]
        lift_changes = (v_lift != v_base) + (w_lift != w_base)
        action.append((j, sign*(-1)**lift_changes))
    return action


def class_projector_numerator(character, pairs, reversal):
    size = len(pairs)
    matrix = [[0]*size for _ in range(size)]
    for g, trace in character.items():
        if trace:
            for k, (j, sign) in enumerate(checkerboard_action(g, pairs, reversal)):
                matrix[j][k] += trace*sign
    return matrix


def matrix_square(matrix):
    return [[sum(a*b for a, b in zip(row, column)) for column in zip(*matrix)]
            for row in matrix]


def signed_blocks(matrix, denominator):
    """Factor the projected checkerboard into disjoint four-coordinate blocks."""
    remaining = set(range(len(matrix)))
    blocks = []
    while remaining:
        pivot = min(remaining)
        block = [(j, 4*x//denominator) for j, x in enumerate(matrix[pivot]) if x]
        assert len(block) == 4 and all(j in remaining for j, _ in block)
        assert block[0] == (pivot, 1) and all(abs(sign) == 1 for _, sign in block)
        for j, sign in block:
            expected = {k: sign*other_sign*denominator//4 for k, other_sign in block}
            assert matrix[j] == [expected.get(k, 0) for k in range(len(matrix))]
            remaining.remove(j)
        blocks.append(block)
    return blocks


def marked_type_action(g, pairs, blocks):
    """Return the signed permutation induced on the twelve block vectors."""
    lookup = {j: (k, sign) for k, block in enumerate(blocks) for j, sign in block}
    action = checkerboard_action(g, pairs)
    compressed = []
    for block in blocks:
        j, sign = action[block[0][0]]
        k, target_sign = lookup[j]
        compressed.append((k, sign*target_sign))
    return compressed


def direct_marking_column(character, pair, reversal):
    """Check a projected column by expanding into all eight marked pairs."""
    first, second = pair
    first_lifts = [v for v in projective_lines(16) if reduce_line(v) == first]
    second_lifts = [w for w in projective_lines(16) if reduce_line(w) == second]
    coefficients = {}
    for g, trace in character.items():
        if trace:
            for (a, v), (b, w) in product(enumerate(first_lifts), enumerate(second_lifts)):
                for x, y, swap_sign in ((v, w, 1), (w, v, reversal)):
                    target = act_on_line(g, x), act_on_line(g, y)
                    coefficients[target] = coefficients.get(target, 0) + trace*swap_sign*(-1)**(a+b)
    return coefficients


def certificate():
    phases = json.loads(PHASES.read_text())["local_characters"]["2"]
    assert phases["selected_mu_1_plus_4_omega_exponents_mod_4"] == [1, 3]
    assert phases["mu_omega"] == "zeta_3" and phases["mu_1_plus_2_omega"] == -1
    assert phases["unit_group_generators_in_basis_1_omega"] == [[0, 1], [1, 2], [1, 4]]
    assert phases["twist_value_at_minus_one"] == 1 and phases["twist_value_at_five"] == "i"

    group = projective_group()
    assert len(group) == 3072
    coordinates = torus_coordinates()
    for mu in (1, 3):
        assert all(primitive_principal_exponent(a, b, mu, coordinates) == 0
                   for a, b in product(range(1, 16, 8), range(0, 16, 8)))
        assert primitive_principal_exponent(5, 0, mu, coordinates) == 2
        assert primitive_principal_exponent(1, 4, mu, coordinates) == (mu-3) % 4
    character = {g: distance_one_character(g, 1, coordinates) for g in group}
    assert character == {g: distance_one_character(g, 3, coordinates) for g in group}
    dimension = character[IDENTITY]
    assert dimension == 12 and sum(t*t for t in character.values()) == len(group)
    assert all(character[g] == character[canonical(adjugate(g))] for g in group)
    for h in (SWAP, (1, 1, 0, 1), (3, 0, 0, 1), (5, 0, 0, 1)):
        for g, value in character.items():
            conjugate = canonical(multiply(multiply(h, g), adjugate(h)))
            assert character[conjugate] == value

    pairs = checkerboard_pairs()
    assert len(pairs) == 48
    denominator = len(group)//dimension
    assert denominator == 256
    minus = class_projector_numerator(character, pairs, -1)
    plus = class_projector_numerator(character, pairs, 1)
    swap_ranks = {}
    for reversal, matrix in ((-1, minus), (1, plus)):
        assert matrix == [list(row) for row in zip(*matrix)]
        assert matrix_square(matrix) == [[denominator*x for x in row] for row in matrix]
        for index, pair in enumerate(pairs):
            projected = direct_marking_column(character, pair, reversal)
            assert [projected.get(base, 0) for base in pairs] == [row[index] for row in matrix]
        trace = sum(matrix[j][j] for j in range(len(pairs)))
        assert trace % denominator == 0
        swap_ranks[str(reversal)] = trace//denominator

    assert swap_ranks == {"-1": dimension, "1": 0}
    blocks = signed_blocks(minus, denominator)
    assert len(blocks) == dimension
    for g, trace in character.items():
        action = marked_type_action(g, pairs, blocks)
        expanded = checkerboard_action(g, pairs)
        assert sorted(k for k, _ in action) == list(range(dimension))
        assert sum(sign for j, (k, sign) in enumerate(action) if j == k) == trace
        for block, (k, sign) in zip(blocks, action):
            transported = {expanded[j][0]: local_sign*expanded[j][1] for j, local_sign in block}
            assert transported == {j: sign*local_sign for j, local_sign in blocks[k]}

    frobenius = canonical((0, -349, 1, 0))
    assert multiply(frobenius, frobenius)[1:3] == (0, 0)
    return {
        "schema": 1,
        "phase_certificate_sha256": hashlib.sha256(PHASES.read_bytes()).hexdigest(),
        "projective_group_order": len(group),
        "primitive_inducing_character_conductor_exponent": 3,
        "primitive_supercuspidal_conductor_exponent": 6,
        "original_supercuspidal_conductor_exponent": 8,
        "primitive_type_dimension": 4,
        "marked_type_dimension": dimension,
        "split_cartan_invariant_dimension": sum(swap_ranks.values())//dimension,
        "checkerboard_rank_by_swap": swap_ranks,
        "frobenius_representative": frobenius,
        "frobenius_trace": character[frobenius],
        "projector_character_average_denominator": denominator,
        "projector_block_denominator": 4,
        "projector_signed_blocks": blocks,
        "checkerboard_pairs_mod_8": pairs,
        "character_values": {str(t): sum(x == t for x in character.values())
                             for t in sorted(set(character.values()))},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = json.dumps(certificate(), indent=2) + "\n"
    if args.check:
        if CERTIFICATE.read_text() != data:
            raise SystemExit("dyadic local projector certificate differs")
        print("dyadic local projector verified")
    else:
        CERTIFICATE.write_text(data)


if __name__ == "__main__":
    main()
