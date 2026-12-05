"""Portable exact finite lattice, marked-square and full-period degree checks."""
from fractions import Fraction
from functools import reduce
from itertools import combinations, permutations, product
import hashlib
import json
from math import gcd
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent

def det(a):
    n = len(a)
    assert all(len(row) == n for row in a)
    total = 0
    for p in permutations(range(n)):
        inversions = sum(p[i] > p[j] for i in range(n) for j in range(i+1, n))
        term = (-1)**inversions
        for i in range(n):
            term *= a[i][p[i]]
        total += term
    return total

def minor_gcd(columns):
    rank = len(columns)
    minors = [det([[columns[j][i] for j in range(rank)] for i in indices]) for indices in combinations(range(5), rank)]
    return reduce(gcd, map(abs, minors), 0)

six = [[int(i == j) for i in range(5)] for j in range(5)] + [[-1]*5]
ten = [[int(i in triple) for i in range(5)] for triple in combinations(range(5), 3)]
families = {'six': six, 'ten': ten}
family_checks = {}
for name, vectors in families.items():
    indices = [minor_gcd([a, b]) for a, b in combinations(vectors, 2)]
    assert set(indices) == {1}
    gram = [[sum(v[i]*v[j] for v in vectors) for j in range(5)] for i in range(5)]
    minors = [gram[i][i]*gram[j][j]-gram[i][j]*gram[j][i] for i, j in combinations(range(5), 2)]
    assert set(minors) == ({3} if name == 'six' else {27})
    family_checks[name] = {'directions': vectors, 'pair_count': len(indices), 'pair_saturation_indices': indices,
                           'projected_gram': gram, 'ten_projected_gram_minors': minors}

# Independently parse the fixed source, then compare against the existing AWK.
components = {}
incidences = []
for line in (ROOT/'marked-incidences.txt').read_text().splitlines():
    numbers = list(map(int, re.findall(r'\d+', line)))
    if line.startswith('component '):
        first, second, *offset = numbers
        assert len(offset) == 5 and all(x % 2 == 0 and 0 <= x < 6 for x in offset)
        key = ('D', second) if first == 0 else ('P', first)
        assert key not in components
        components[key] = offset
    elif line.startswith('node-pair '):
        assert len(numbers) == 6
        incidences.append(numbers)
    elif line:
        raise AssertionError('Unrecognized incidence record')
assert len(incidences) == 45
assert len({tuple(row[:2]) for row in incidences}) == 45
awk = subprocess.check_output(['awk', '-f', str(ROOT/'squares.awk'), str(ROOT/'marked-incidences.txt')], text=True)
awk_vertices = [list(map(int, line.split())) for line in awk.splitlines()]
boxes = []
for number, (mask_a, mask_b, plane_a, plane_b, diagonal_a, diagonal_b) in enumerate(incidences):
    u = [int(bool(mask_a & (1 << i))) for i in range(5)]
    v = [int(bool(mask_b & (1 << i))) for i in range(5)]
    assert sum(u) == sum(v) == 3 and u != v
    vertices = [components[('P', plane_a)], components[('D', diagonal_a)],
                components[('P', plane_b)], components[('D', diagonal_b)]]
    assert [x for vertex in vertices for x in vertex] == awk_vertices[number]
    assert len(set(map(tuple, vertices))) == 4
    origin, opposite = vertices[0], vertices[2]
    signs = [(a,b) for a,b in product((-1,1), repeat=2)
             if all((origin[k]+2*a*u[k]+2*b*v[k]-opposite[k]) % 6 == 0 for k in range(5))]
    assert len(signs) == 1
    a, b = signs[0]
    adjacent = [tuple((origin[k]+2*a*u[k]) % 6 for k in range(5)),
                tuple((origin[k]+2*b*v[k]) % 6 for k in range(5))]
    assert set(adjacent) == {tuple(vertices[1]), tuple(vertices[3])}
    boxes.append({'node_masks': [mask_a,mask_b], 'signs': [a,b], 'vertices': vertices,
                  'pair_index': minor_gcd([u,v]), 'local_two_box_degree': minor_gcd([[2*a*x for x in u],[2*b*x for x in v]])})
assert len({tuple(sorted(map(tuple, b['vertices']))) for b in boxes}) == 45
assert all(b['pair_index'] == 1 and b['local_two_box_degree'] == 4 for b in boxes)
assert len(awk_vertices) == 45
variants = []
for place, marking, family, q, n, expected_degree in [
    ('zero','A','six',6,6,108), ('infinity','A','ten',2,2,108),
    ('infinity','B','six',2,2,12), ('zero','B','ten',2,6,12)]:
    weights = {minor_gcd([[q*x for x in a],[q*x for x in b]]) for a,b in combinations(families[family],2)}
    assert weights == {q*q}
    projected = Fraction(q**4, n*n)*family_checks[family]['ten_projected_gram_minors'][0]
    assert projected == expected_degree
    variants.append({'place':place,'marking':marking,'family':family,'q':q,'n':n,
                     'full_period':q==n,'local_two_box_degree':q*q,
                     'formal_projected_degree':int(projected),
                     'coverage':'full primitive subtorus box' if q==n else 'only the marked partial box; no whole-wall coverage claim'})

# Full-period four-column samples: first six ordered pair choices per family,
# with identity or the explicitly stated coordinate sign change on the second pair.
samples = []
rank_deficient = 0
for family, vectors in families.items():
    pairs = list(combinations(range(len(vectors)),2))[:6]
    for first, second, signed in product(pairs,pairs,(False,True)):
        sign = [-1,1,-1,1,-1] if signed else [1]*5
        columns = [vectors[first[0]], vectors[first[1]],
                   [sign[k]*vectors[second[0]][k] for k in range(5)],
                   [sign[k]*vectors[second[1]][k] for k in range(5)]]
        I = minor_gcd(columns)
        if I == 0:
            rank_deficient += 1
            continue
        assert all(reduce(gcd,map(abs,c),0)==1 for c in columns)
        samples.append((family,first,second,signed,columns,I,True))
# Nonprimitive control deliberately violates the primitive-column hypothesis.
nonprimitive = [[2,0,0,0,0],[0,1,0,0,0],[0,0,1,0,0],[0,0,0,1,0]]
samples.append(('nonprimitive-control',None,None,False,nonprimitive,minor_gcd(nonprimitive),False))
four_boxes = []
for family, first, second, signed, columns, I, primitive in samples:
    assert 1 <= I <= 8, 'Bounded period-wrap enumeration changed'
    # Independent finite kernel enumeration: x in (1/I Z/Z)^4,
    # D*x integral. Its size equals the wrap degree of the real tori.
    wraps = [a for a in product(range(I), repeat=4)
             if all(sum(columns[j][k]*a[j] for j in range(4)) % I == 0 for k in range(5))]
    assert len(wraps) == I
    for n in (2,6):
        local = minor_gcd([[n*x for x in c] for c in columns])
        assert local == n**4*I
        total = local*len(wraps)
        assert total == n**4*I*I
        four_boxes.append({'family':family,'first_pair':first,'second_pair':second,'signed':signed,
                           'columns':columns,'primitive_columns':primitive,'n':n,'I':I,
                           'local_degree':local,'period_wrap_degree':len(wraps),'total':total})
assert any(r['I']>1 and r['primitive_columns'] for r in four_boxes)
assert minor_gcd([[2*x for x in six[0]],six[1]]) == 2  # saturation failure control
assert minor_gcd([six[0],six[0]]) == 0                # rank failure control
report = {'schema':'g3-multiplicative-finite-v1','families':family_checks,'marked_partial_boxes':boxes,
          'variants':variants,'four_box_sample':{'candidate_matrices':144,'rank_deficient':rank_deficient,
          'full_rank_primitive_matrices':len(samples)-1,'nonprimitive_controls':1,'periods':[2,6],
          'records':four_boxes},'failure_controls':{'doubled_pair_index':2,'repeated_pair_index':0},
          'scope':'Finite lattice and fixed-incidence checks only; no geometric specialization, chart exhaustion or G3 claim'}
print(json.dumps(report,sort_keys=True,separators=(',',':')))
