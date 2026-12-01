"""Construct a prime-field uniformizer and the cusp jets for the bounded Miller embedding."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from sage.all import GF, PowerSeriesRing, classical_modular_polynomial, sigma

HERE = Path(__file__).resolve().parent
PREC = 373


def j_unit(parameter, cutoff, ring):
    """The unit q*j(q), using the product for Delta and the series for E4."""
    E4 = ring.one()
    delta_unit = ring.one()
    for n in range(1, cutoff + 1):
        term = parameter**n
        E4 += 240 * sigma(n, 3) * term
        delta_unit *= (1 - term)**24
    return E4**3 / delta_unit


def compute():
    schedule = HERE / 'fricke_seed_toric_miller_schedule.json'
    record = json.loads(schedule.read_bytes())['fixed_anchor_cusp']
    assert record['translation_orbit_length'] == 752
    ring = PowerSeriesRing(GF(349), 'w', default_prec=PREC)
    w = ring.gen()
    one = ring(1).add_bigoh(PREC)
    # r = w^16 R, b = t/y = w^47 R^3, h = 1/t = b^2 H.
    # h=b^2(h^2-2)(1-h), and the Tate parameter at the source is r^47.
    R, H = one, -2*one
    for _ in range(7):
        h = (w**94 * R**6 * H).add_bigoh(PREC)
        new_H = (h**2 - 2) * (1 - h)
        inv_J_unit = H**8 * (h**2 - 2)**2 / (64 * (4*(h**2 - 2)**2 - h**4)**3)
        R, H = (one / inv_J_unit).add_bigoh(PREC), new_H.add_bigoh(PREC)
    h = (w**94 * R**6 * H).add_bigoh(PREC)
    assert H == (h**2 - 2)*(1 - h)
    assert R * H**8 * (h**2 - 2)**2 == 64 * (4*(h**2 - 2)**2 - h**4)**3
    assert R[0] == 256
    t = one / (R**6 * H)  # t times w^94
    y = t / R**3           # y times w^141
    src = one / R**47      # j(r^47) times w^752
    r = w**16 * R
    near = j_unit(r, (PREC - 1)//16, ring) / R
    far = one / R**2209
    assert y**2 == (w**188 - 2*t**2)*(t-w**94)
    # Verify the local modular polynomial for both ordered 47-neighbours.
    phi = classical_modular_polynomial(47)
    for pole, endpoint in [(16, near), (35344, far)]:
        terms = [(int(i), int(j), ring.base_ring()(c)) for (i, j), c in phi.dict().items()
                 if int(c) % 349]
        weight = max(752*i + pole*j for i, j, _ in terms)
        check = ring.zero()
        for i, j, c in terms:
            shift = weight - 752*i - pole*j
            if shift < PREC:
                check += c * w**shift * src**i * endpoint**j
        assert check.add_bigoh(PREC) == 0

    def unit_data(pole, unit):
        return {'pole_order': pole, 'nonzero_terms_of_unit': [
            [n, int(unit[n])] for n in range(PREC) if unit[n]]}

    # The two neighbours have poles separated by 35328, beyond the requested jets.
    coordinates = {'t': unit_data(94, t), 'y_ordered': unit_data(141, y),
                   'J': unit_data(752, src), 'z_other': unit_data(16, near),
                   'z_multiplicative': unit_data(35344, far),
                   's': unit_data(35344, far), 'p': unit_data(35360, far*near),
                   'v': unit_data(35485, y*far)}
    return {'prime': 349, 'uniformizer': 'w = r^3 y/t, with j(r)=z_other',
            'relative_precision': PREC, 'effective_cusp_coefficient_in_H': 2*94 - 93,
            'jet_codimensions_m1_to_m4': [93*m for m in range(1, 5)],
            'section_dimensions_m1_to_m4': [4419*m - 2208 for m in range(1, 5)],
            'coordinate_units': coordinates, 'input_sha256': {schedule.name: sha256(schedule.read_bytes()).hexdigest()}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    raw = (json.dumps(compute(), indent=2, sort_keys=True) + '\n').encode()
    path = Path(__file__).with_suffix('.json')
    if args.check:
        if raw != path.read_bytes():
            raise ValueError('Prime-field cusp jets differ from replay')
        print('Bounded Miller cusp jets verified')
    else:
        path.write_bytes(raw)


if __name__ == '__main__':
    main()
