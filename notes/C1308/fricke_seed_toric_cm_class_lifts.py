"""Match the ordered CM eigenspaces to the two fibres of the Miller model."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from sage.all import ComplexBallField, GF, NumberField, PolynomialRing, QQ, hilbert_class_polynomial

from fricke_seed_toric_dyadic import checkerboard_pairs, marked_type_action, projective_lines
from fricke_seed_toric_evaluation_curve import sign_labels


HERE = Path(__file__).resolve().parent
Q = 349
CM_DISCRIMINANT = -231
C = ComplexBallField(1400)
I = C(0, 1)
ZETA16 = (C.pi() * I / 8).exp()


def analytic_point(tau):
    """Evaluate the theta parametrization with its holomorphic square root."""
    _, theta2, theta3, theta4 = C(0).jacobi_theta(tau)
    sqrt_g = ZETA16 * C(2).sqrt() * (2 * tau).modular_eta()**2
    sqrt_g *= (tau / 2).modular_eta() / tau.modular_eta()**3
    g = sqrt_g**2
    assert (g - ZETA16**2 * theta2 / theta3).contains_zero()
    t = (g + 1 / g) / 2
    y = I * (g - 1) * theta4**2 / (2 * sqrt_g**3 * theta3**2)
    assert (y**2 - (1 - 2 * t**2) * (t - 1)).contains_zero()
    return t, y


def close(left, right):
    return all((a - b).contains_zero() for a, b in zip(left, right))


def analytic_branch(blocks):
    """Identify the branch by comparing two generators over the omitted 2-line."""
    pairs = checkerboard_pairs()
    labels = sign_labels(pairs, blocks)
    # On the basis (tau,1), the modular substitutions act by transposes.
    translate = marked_type_action((1, 0, 2, 1), pairs, blocks)
    other = marked_type_action((1, 1, 0, 1), pairs, blocks)

    def act(action, label):
        block, sign = label
        image, change = action[block]
        return image, sign * change

    sample = C(QQ(1) / 7, QQ(11) / 7)
    branches = [analytic_point(sample + 2 * n) for n in range(8)]
    assert all(not close(branches[a], branches[b]) for a in range(8) for b in range(a))
    permutation = []
    for n in range(8):
        image = analytic_point(sample / (sample + 1) + 2 * n)
        index, = [i for i, branch in enumerate(branches) if close(image, branch)]
        permutation.append(index)

    omitted_labels = {
        label for markings, label in labels.items()
        if (1, 0) not in {tuple(z % 2 for z in line) for line in markings}
    }
    assert len(omitted_labels) == 8
    orbits = []
    for label in sorted(omitted_labels):
        orbit = [label]
        for _ in range(7):
            orbit.append(act(translate, orbit[-1]))
        assert len(set(orbit)) == 8 and act(translate, orbit[-1]) == label
        if [orbit.index(act(other, item)) for item in orbit] == permutation:
            orbits.append(orbit)
    direct, opposite = orbits
    assert opposite == [(block, -sign) for block, sign in direct]

    # At the principal CM point the omitted line is 1/2. Apply S to
    # move it to tau/2, using the lattice basis (1,-tau_principal).
    # The matrix of theta on this basis is [[1,58],[-1,0]].
    eigenspaces = []
    for root in (3, 30):
        line, = [(a, b) for a, b in projective_lines(32)
                 if ((1 - root) * a + 58 * b) % 32 == 0 and (-a - root * b) % 32 == 0]
        eigenspaces.append(line)
    eigenspaces16 = tuple(tuple(z % 16 for z in line) for line in eigenspaces)
    branch = direct.index(labels[eigenspaces16])
    return branch, permutation, direct[0], eigenspaces


def class_values(branch):
    """Identify the CM values in the principal real embedding of Q(j)."""
    hcp = hilbert_class_polynomial(CM_DISCRIMINANT)
    field = NumberField(hcp, 'j')
    j = field.gen()
    ring = PolynomialRing(field, 'X')
    X = ring.gen()
    tau = (-1 + C(CM_DISCRIMINANT).sqrt()) / 2
    principal = tau.modular_j()

    def embed(value):
        return field(value).polynomial()(principal)

    def identify(poly, approximate):
        root, = [root for root in poly.roots(multiplicities=False)
                 if (embed(root) - approximate).contains_zero()]
        return root

    analytic_t, analytic_y = analytic_point(-1 / tau + 2 * branch)
    x = (1 - 2 * X**2)**2
    t = identify(64 * (4 * x - 1)**3 - x * j, analytic_t)
    square = (1 - 2 * t**2) * (t - 1)

    # The signed cover and this cubic have good reduction outside two.
    # Complex conjugation reverses the two horizontal 2-lines. Hence the
    # arithmetic y is in sqrt(-231) Q(j), fixing the twist among ±1, ±2.
    twist, = [d for d in (1, -1, 2, -2)
              if (d * square / CM_DISCRIMINANT).is_square()]
    assert twist == -2
    y_factor = identify(X**2 - twist * square / CM_DISCRIMINANT,
                        analytic_y * C(QQ(twist) / CM_DISCRIMINANT).sqrt())

    # Backward and forward 47-lines have theta-eigenvalues 23 and 25.
    # In the basis (tau,1) the kernel for eigenvalue r is (tau+r)/47.
    endpoints = [((tau + root) / 47).modular_j() for root in (23, 25)]
    endpoint_poly, = [f for f, _ in ring(hcp).factor() if f.degree() == 2 and
                      all(sum(embed(c) * z**n for n, c in enumerate(f.list())).contains_zero()
                          for z in endpoints)]
    total = -endpoint_poly[1]
    product = endpoint_poly[0]
    delta_factor = identify(X**2 - (total**2 - 4 * product) / CM_DISCRIMINANT,
                            (endpoints[0] - endpoints[1]) / C(CM_DISCRIMINANT).sqrt())
    v = CM_DISCRIMINANT * y_factor * delta_factor
    assert v**2 == twist * square * (total**2 - 4 * product)
    return hcp, t, v, total, product, delta_factor, twist


def compute():
    sources = {name: (HERE / name).read_bytes() for name in (
        'fricke_seed_heegner_residue.json', 'fricke_seed_toric_dyadic.json',
        'fricke_seed_toric_miller_model.json')}
    residue, dyadic, model = map(json.loads, sources.values())
    branch, permutation, base_label, eigenspaces = analytic_branch(dyadic['projector_signed_blocks'])
    hcp, t, v, total, product, delta_factor, twist = class_values(branch)
    row, = [row for row in residue['mod_349'] if row['sqrt77_residue'] == 135]
    prime = GF(Q)
    ring = PolynomialRing(prime, 'X')
    field = prime.extension(ring(row['plus_ascending']), 'a')
    assert ring(hcp).gcd(ring(hcp).derivative()) == 1

    def coeffs(value):
        return list(map(int, value.polynomial().padded_list(6)))

    alpha = min(field(twist).sqrt(all=True), key=coeffs)
    assert alpha**Q == -alpha
    # This branch of the prime has theta=(1+sqrt(-231))/2 equal to 135.
    sqrt_discriminant = field(2 * 135 - 1)
    assert sqrt_discriminant**2 == CM_DISCRIMINANT
    selected = []
    for fibre in model['cm_fibres']:
        midpoint = field(fibre['midpoint_j'])

        def reduce(value):
            return sum(field(c) * midpoint**n for n, c in enumerate(value.list()))

        assert ring(hcp)(midpoint) == 0
        reduced_t, reduced_v = reduce(t), reduce(v) / alpha
        reduced_total, reduced_product = reduce(total), reduce(product)
        assert coeffs(reduced_total) == fibre['s'] and coeffs(reduced_product) == fibre['p']
        delta = reduce(delta_factor) * sqrt_discriminant
        ordered = [(reduced_total + delta) / 2, (reduced_total - delta) / 2]
        assert sorted(map(coeffs, ordered)) == fibre['unordered_47_endpoints']
        assert (1 - 2 * reduced_t**2)**2 == field(fibre['X0_2_coordinate'])
        assert reduced_v**2 == (1 - 2 * reduced_t**2) * (reduced_t - 1) * delta**2
        lift = {'t': coeffs(reduced_t), 'v': coeffs(reduced_v)}
        candidate = fibre['candidate_lifts'].index(lift)
        selected.append({**lift, 'candidate_index': candidate, 'ordered_47_endpoints': list(map(coeffs, ordered))})

    return {
        'field': model['field'], 'rows_in_order': model['rows_in_order'], 'selected_lifts': selected,
        'theta_eigenvalues_mod_32': [3, 30], 'principal_CM_eigenlines_mod_32_after_S': eigenspaces,
        'theta_eigenvalues_mod_47': [23, 25],
        'analytic_reference_label': base_label, 'analytic_translation_index': branch,
        'analytic_other_generator_permutation': permutation,
        'rational_dyadic_twist': twist, 'sqrt_twist': coeffs(alpha),
        'untwisted_arithmetic_frobenius': '(t,v) -> (t^349,-v^349)',
        'input_sha256': {name: sha256(raw).hexdigest() for name, raw in sources.items()},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    raw = (json.dumps(compute(), sort_keys=True, indent=2) + '\n').encode()
    path = Path(__file__).with_suffix('.json')
    if args.check:
        if raw != path.read_bytes():
            raise ValueError('The oriented CM lifts differ from replay')
        print('Both oriented CM lifts verified')
    else:
        path.write_bytes(raw)


if __name__ == '__main__':
    main()
