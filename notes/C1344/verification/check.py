"""Construct the commutator maps; send their row reductions to native Ergodis."""
from fractions import Fraction
from math import comb
from pathlib import Path
import subprocess
import sys

ORDER = 6
P = 7


def commutator_rows(g):
    rows = []
    for i in range(ORDER):
        for j in range(ORDER):
            row = [0] * (ORDER * ORDER)
            for k in range(ORDER):
                row[ORDER * i + k] += g[k][j]
                row[ORDER * k + j] -= g[i][k]
            rows.append([x % P for x in row])
    return rows


def main():
    # Basis x^(5-i)y^i, with x fixed and y scaled by 3 or replaced by x+y.
    torus = [[pow(3, i, P) if i == j else 0 for j in range(ORDER)]
             for i in range(ORDER)]
    upper = [[comb(j, i) if i <= j else 0 for j in range(ORDER)]
             for i in range(ORDER)]
    drows, urows = commutator_rows(torus), commutator_rows(upper)
    cases = [drows, drows + urows, [[0, 1], [3, 0], [5, 2]]]
    jobs = []
    for rows in cases:
        values = [P, len(rows), len(rows[0]), *(v for row in rows for v in row)]
        jobs.append(' '.join(map(str, values)))
    ans = subprocess.run([sys.argv[1]], input='\n'.join(jobs) + '\n',
                         text=True, capture_output=True, check=True)
    ranks = [int(n) for n in ans.stdout.splitlines()]
    assert ranks == [30, 35, 2]
    print("F7 commutator ranks (torus; torus and upper unipotent):", *ranks[:2])
    print("F7 symmetric-fifth commutant dimension:", ORDER**2 - ranks[1])
    print("F7 recorded graph-functional rows on A,B: rank", ranks[2])

    u = Fraction(7)
    z = (5*u*u - 729)/(u*u-5)
    w = 729/z
    j = lambda t: (t+27)*(t+243)**3/t**3
    v = 27/u
    assert (5*v*v-729)/(v*v-5) == w
    assert (3*u/z)*(3*v/w) == Fraction(1, 3)
    assert j(z) == Fraction(-199794688, 1331) and j(w) == Fraction(8192, 11)
    print("positive reciprocal lift u,v; z,w:", u, v, z, w)
    print("target j-invariants:", j(z), j(w))
    # Coarse outward integer boxes for the TOTAL pairings, verified against
    # the stored decimal balls. No inference here establishes the frame inputs.
    card = Path(__file__).resolve().parents[2]
    lines = (card/'C1341/stage-b-target-height/certificate.txt').read_text().splitlines()
    boxes = []
    for tag, (lo, hi) in [('AA infinity and total', (-115677, -115676)),
                          ('AB infinity and total', (-960, -959)),
                          ('BB total', (-1119, -1118))]:
        line, = [l for l in lines if l.startswith(tag + ' [')]
        value, radius = map(Fraction, line[len(tag)+2:-1].split(' +/- '))
        assert lo < value-radius <= value+radius < hi
        boxes.append((lo, hi))
    (alo, ahi), (blo, bhi), (clo, chi) = boxes
    print("conditional total off-diagonal strictly between", blo, bhi)
    # Off-diagonal mismatch in HJ - J^t H, J=((0,1),(243,0)).
    assert alo - 243*chi > 0
    print("conditional H_AA - 243 H_BB strictly between", alo-243*chi, ahi-243*clo)


if __name__ == '__main__':
    main()
