"""Finite local inputs for the registered tests (no periods, regulators or L-values)."""
from itertools import combinations, permutations
from math import comb, gcd, prod
from pathlib import Path
import argparse
import json

CASES = {"t6": [(3,4),(5,1),(7,4)], "t4-3": [(3,1),(13,4)]}


def symcube(a,b,d):
    # x -> ax, y -> bx+dy on x^(3-i)y^i.
    return [[comb(j,i)*a**(3-j)*b**(j-i)*d**i if j >= i else 0
             for j in range(4)] for i in range(4)]


def determinant(block):
    out = 0
    for s in permutations(range(4)):
        n = sum(s[i]>s[j] for i in range(4) for j in range(i+1,4))
        out += (-1)**n*prod(block[i][s[i]] for i in range(4))
    return out


def factor(p,k,b):
    inertia = symcube(1,k,1)
    frobenius = symcube(p,b,1)
    matrix = [[inertia[i][j]-int(i==j) for j in range(4)] +
              [frobenius[i][j]-p*p*int(i==j) for j in range(4)] for i in range(4)]
    divisor = 0
    for columns in combinations(range(8),4):
        divisor = gcd(divisor, determinant([[row[c] for c in columns] for row in matrix]))
    while divisor % p == 0:
        divisor //= p
    assert divisor % (p*p-1) == 0
    return divisor//(p*p-1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case",choices=CASES)
    args=parser.parse_args()
    data = []
    for p,k in CASES[args.case]:
        # Dependence on the unknown Tate Frobenius shear b can be tested
        # up to gcd(k,p-1), by changing Frobenius lift or Tate basis.
        controls = [factor(p,k,b) for b in range(gcd(k,p-1))]
        actual_away = set()
        for n in controls:
            for q in (2,3):
                while n%q == 0:
                    n //= q
            actual_away.add(n)
        assert len(actual_away) == 1
        data.append(dict(p=p,thickness=k,off_diagonal_by_shear=controls,
                         off_diagonal_away_from_two_three=actual_away.pop()))
    print(json.dumps(data,indent=2))


if __name__ == "__main__":
    main()
