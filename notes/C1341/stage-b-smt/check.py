#!/usr/bin/env python3
"""Prove inverse-box bounds and run their integer consequences in Ergodis."""
import json
import math
import os
from fractions import Fraction
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
SOURCE = ROOT / 'notes/C1341/stage-b-cartier/certificate.json'
OUT = Path(__file__).resolve().parent
H = 10_000_000


def inverse(matrix):
    n = len(matrix)
    a = [[Fraction(x) for x in row] + [Fraction(i == j) for j in range(n)]
         for i, row in enumerate(matrix)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if a[i][j])
        a[j], a[pivot] = a[pivot], a[j]
        q = a[j][j]
        a[j] = [x / q for x in a[j]]
        for i in range(n):
            if i != j:
                q = a[i][j]
                a[i] = [x-q*y for x, y in zip(a[i], a[j])]
    return [row[n:] for row in a]


def run(binary):
    basis = json.loads(SOURCE.read_text())['basis']
    assert len(basis) == 6 and all(len(row) == 6 for row in basis)
    inv = inverse(basis)
    for i in range(6):
        for j in range(6):
            assert sum(Fraction(basis[i][k]) * inv[k][j] for k in range(6)) == (i == j)
    # x = k B, so k_i = sum_j x_j (B^-1)_{j,i}.
    bounds = []
    for i in range(1, 6):
        col = [inv[j][i] for j in range(6)]
        den = math.lcm(*(x.denominator for x in col))
        nums = [int(x * den) for x in col]
        bound = H * sum(map(abs, nums))
        assert 2 * bound < den
        bounds.append({'coordinate': i, 'numerators': nums, 'denominator': den,
                       'box_bound': bound})
    assert basis[0] == [1366875, 1792125, 278550, 13810, 287, 1]
    assert all(abs(5*x) <= H for x in basis[0])
    assert any(abs(6*x) > H for x in basis[0])
    assert any(abs(x) > H for x in basis[1])
    assert sum(Fraction(basis[0][k]) * (inv[k][1] + (1 if k == 0 else 0)) for k in range(6)) != 0
    # These inequalities are implied by the exact rational checks above.
    lines = ['(set-logic QF_UFLIA)']
    lines += [f'(declare-const k{i} Int)' for i in range(6)]
    lines += [f'(assert (<= (- 1) (* 2 k{i})))\n(assert (<= (* 2 k{i}) 1))' for i in range(1,6)]
    lines += ['(assert (<= (- 10000000) (* 1792125 k0)))',
              '(assert (<= (* 1792125 k0) 10000000))',
              '(push 1)',
              '(assert (or (distinct k1 0) (distinct k2 0) (distinct k3 0) (distinct k4 0) (distinct k5 0)))',
              '(check-sat)', '(pop 1)',
              '(push 1)', '(assert (= k0 5))', '(check-sat)', '(pop 1)',
              '(push 1)', '(assert (= k0 (- 5)))', '(check-sat)', '(pop 1)',
              '(push 1)', '(assert (= k0 6))', '(check-sat)', '(pop 1)',
              '(push 1)', '(assert (= k0 (- 6)))', '(check-sat)', '(pop 1)', '(exit)']
    script = '\n'.join(lines)+'\n'
    script_path = OUT / 'box.smt2'
    if os.environ.get('C1341_GENERATE') == '1':
        script_path.write_text(script)
    assert script_path.read_text() == script, 'SMT script differs from deterministic generation'
    check = subprocess.run([binary, 'smt', '--input', str(script_path)], text=True,
                           capture_output=True, check=True)
    observed = check.stdout.strip().splitlines()
    assert observed == ['unsat', 'sat', 'sat', 'unsat', 'unsat'], observed
    data = {'height': H, 'first_vector': basis[0], 'inverse_columns': bounds,
            'expected': observed}
    expected = OUT / 'certificate.json'
    if os.environ.get('C1341_GENERATE') == '1':
        expected.write_text(json.dumps(data, indent=2) + '\n')
    assert json.loads(expected.read_text()) == data, 'inverse certificate differs'
    print('inverse identity and strict box bounds verified')
    print('SMT outcomes: ' + ', '.join(observed))
    print('exact solutions: multiples k0 of first row, −5 <= k0 <= 5')

if __name__ == '__main__':
    run(sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/.cache/ergodis/target/ergodis-private/debug/ergodis'))
