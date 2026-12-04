#!/usr/bin/env python3
"""Independent arbitrary-integer oracle in the basis 1,h with h²=19."""
import random
import subprocess
import sys

binary = sys.argv[1]
witness = subprocess.run([binary, '--witness-test'], text=True, capture_output=True, check=True)
assert witness.stdout == 'witness_acceptance=pass witness_rejections=2\n'
# Original discriminant divided by u^12 = 256.
a, b, c = -1, -77, 289
cubic_discriminant = a*a*b*b - 4*b**3 - 4*a**3*c - 27*c*c + 18*a*b*c
assert 16*cubic_discriminant == -256*11**3
assert (3**3-3**2-77*3+289) == 4*19
assert 3*3**2-2*3-77 == -56
assert 3*3-1 == 8
def valuation(n):
    return (abs(n) & -abs(n)).bit_length() - 1 if n else None

def oracle(rows):
    best = None
    for r, (alpha, coeff) in enumerate(rows):
        for j in range(32):
            a = b = 0
            for i, c in enumerate(coeff):
                if i & j != j:
                    continue
                x, y = 1, 0
                for _ in range(i.bit_count() - j.bit_count()):
                    x, y = -2*x + 38*y, 2*x - 2*y
                a += c*x
                b += c*y
            # a + b*h = (a+b) + b*pi.
            va, vb = valuation(a+b), valuation(b)
            values = ([6*va] if va is not None else []) + ([6*vb+3] if vb is not None else [])
            if values:
                item = (8*sum(alpha) + 12*j.bit_count() + min(values), r, j)
                best = item if best is None else min(best, item)
    return best

def row(alpha, terms):
    a = [0]*32
    for i,c in terms.items(): a[i] = c
    return (tuple(alpha), a)

def run(n, d, expected=None):
    lines = []
    for label, rows in [('N', n), ('D', d)]:
        for alpha, coeff in rows:
            lines.append(' '.join(map(str, (label, *alpha, *coeff))))
    p = subprocess.run([binary], input='\n'.join(lines)+'\n', text=True, capture_output=True, check=True)
    no, de = oracle(n), oracle(d)
    expected_text = (f'numerator_v6={no[0]} row={no[1]} mask={no[2]}\n'
                     f'denominator_v6={de[0]} row={de[1]} mask={de[2]}\n'
                     f'quotient_v6={no[0]-de[0]}\n')
    assert p.stdout == expected_text, (p.stdout, expected_text)
    if expected is not None: assert no[0]-de[0] == expected

z=(0,0,0,0,0)
one=[row(z,{0:1})]
controls = [
    ([row((1,0,0,0,0),{0:1})], 8),
    ([row(z,{1:1})], 9),
    ([row(z,{1:1,2:-1})], 12),
    ([row(z,{1:2,2:2,3:1})], 18),
]
for n, value in controls: run(n, one, value)
rng = random.Random(1339)
for _ in range(120):
    def instance():
        alphas = sorted(rng.sample([(a,b,0,0,0) for a in range(4) for b in range(4)], 4))
        return [row(alpha, {i:rng.randrange(-1000,1001) for i in range(32)}) for alpha in alphas]
    run(instance(), instance())
# Refusals are part of the format contract.
valid = ' '.join(map(str, ('N', *z, *([0]*32))))
for bad in [valid+'\n', valid+' extra\n', 'N 33 0 0 0 0 '+ ' '.join(['1']*32)+'\n',
            'N 0 0 0 0 0 '+ ' '.join([str(10**18+1)]*32)+'\n']:
    p = subprocess.run([binary], input=bad, text=True, capture_output=True)
    assert p.returncode == 2 and p.stderr.startswith('refused: ')
print('controls=4 randomized_pairs=120 refusal_cases=4 all_passed')
