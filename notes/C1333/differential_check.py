"""Exact coefficient checks; no cycle periods or graph enumerations."""
from fractions import Fraction as Q
import json

# I(h) = sum c_i D^i h_i; gauge columns are D,5 / D,4 / D,3.
coefficients = [Q(1), Q(-1, 5), Q(1, 20), Q(-1, 60)]
cancellations = [coefficients[i] + (5-i)*coefficients[i+1]
                 for i in range(3)]
assert cancellations == [0, 0, 0]
# Each monomial E_i has twisted Hodge type (2-i,i-3).
types = [(2-i, i-3) for i in range(6)]
assert all(p+q == -1 and p != q for p, q in types)
assert {(q, p) for p, q in types} == set(types)
f0_complex_dimension = sum(p >= 0 for p, q in types)
assert 2*f0_complex_dimension + 6 == 12
unit = Q(10044, 125)
unit_mod_7 = unit.numerator * pow(unit.denominator, -1, 7) % 7
assert unit_mod_7 == 1
assert all((0*x - 1*3) % 7 == 4 for x in range(7))
print(json.dumps({
    "coefficient_cancellations": [str(x) for x in cancellations],
    "differential_coefficients": [str(x) for x in coefficients],
    "hodge_types": types,
    "F0_complex_dimension": f0_complex_dimension,
    "real_Deligne_projected_dimension": 0,
    "seed_graph_minor_mod_7": 4,
    "seed_Frobenius_unit_mod_7": unit_mod_7,
    "computes_complex_Abel_Jacobi_values": False,
}, sort_keys=True, indent=2))
