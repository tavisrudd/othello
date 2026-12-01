"""Compute local j-slopes of 47-isogeny branches at the marked nodes."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

from sage.all import EllipticCurve, GF, PolynomialRing, binomial, classical_modular_polynomial

HERE = Path(__file__).resolve().parent
Q = 349


def coords(x):
    return [int(a) for a in x.polynomial().padded_list(2)]


def compute():
    raw = (HERE / 'fricke_seed_toric_node_chart.json').read_bytes()
    labels = json.loads(raw)['labels_by_transport_node_and_slope']
    transport_raw = (HERE / 'fricke_seed_toric_transport.json').read_bytes()
    transport = json.loads(transport_raw)
    F = GF(Q)
    R = PolynomialRing(F, 'X')
    base = F.extension(R.gen()**2 - 2, 't')
    phi = classical_modular_polynomial(47).change_ring(base)
    x, y = phi.parent().gens()
    d1, d2 = phi.derivative(x), phi.derivative(y)
    rows = []
    for code, marked in zip(transport['nodes'], labels):
        j = base(code)
        k = j / (1728 - j)
        E = EllipticCurve(base, [3*k, 2*k])
        factors = [f for f, m in E.division_polynomial(47).monic().factor()
                   if m == 1 and f.degree() == 23]
        assert len(factors) == 48
        by_value = {f(base(1)): f for f in factors}
        assert len(by_value) == 48
        row = []
        for label in marked:
            iso = E.isogeny(by_value[base(label)], check=False)
            target = iso.codomain()
            jp = target.j_invariant()
            assert jp != 0 and jp != base(1728)
            # target is a scaling of the standard model at jp; its square
            # scaling factor is (3/2) B'/A'.
            u2 = 3*target.a6() / (2*target.a4())
            slope = u2 * jp / (47*j)
            assert phi(j, jp) == 0
            if d2(j, jp):
                assert slope == -d1(j, jp)/d2(j, jp)
            row.append({'target_j': coords(jp), 'derivative': coords(slope)})
        assert len({(tuple(x['target_j']), tuple(x['derivative'])) for x in row}) == 48
        # At a repeated root the tangent cone of Phi independently checks
        # every slope, including those where implicit differentiation fails.
        groups = Counter(tuple(entry['target_j']) for entry in row)
        max_m = max(groups.values())
        Z = PolynomialRing(base, 'Z').gen()
        coeffs = phi.dict()
        h = [sum((c * binomial(i, r) * j**(i-r) * Z**ell
                  for (i, ell), c in coeffs.items() if i >= r), Z.parent().zero())
             for r in range(max_m + 1)]
        for target_code, m in groups.items():
            target_j = base(list(target_code))
            shifted = [f(Z + target_j) for f in h[:m+1]]
            assert all(shifted[r][q] == 0
                       for r in range(m) for q in range(m-r))
            tangent = sum((shifted[r][m-r] * Z**(m-r) for r in range(m+1)),
                          Z.parent().zero())
            assert tangent.degree() == m
            slopes = [base(entry['derivative']) for entry in row
                      if tuple(entry['target_j']) == target_code]
            assert tangent.monic() == Z.parent().prod(Z-a for a in slopes)
        rows.append(row)
    return {'field': 'F349[t]/(t^2-2)',
            'curve': 'y^2=x^3+3*k*x+2*k, k=j/(1728-j)',
            'slope_formula': "j' * (3*B'/(2*A')) / (47*j)",
            'rows_by_transport_node_and_slope': rows,
            'input_sha256': {'fricke_seed_toric_node_chart.json': hashlib.sha256(raw).hexdigest(),
                             'fricke_seed_toric_transport.json': hashlib.sha256(transport_raw).hexdigest()}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    raw = (json.dumps(compute(), sort_keys=True, separators=(',', ':')) + '\n').encode()
    path = Path(__file__).with_suffix('.json')
    if args.check:
        if raw != path.read_bytes():
            raise ValueError('Node jets differ from replay')
        print('All 47-isogeny branch slopes verified')
    else:
        path.write_bytes(raw)


if __name__ == '__main__':
    main()
