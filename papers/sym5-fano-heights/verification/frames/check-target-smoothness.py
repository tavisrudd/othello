"""Find integral maximal minors of the two specialized Macaulay matrices."""
from itertools import product
from math import gcd
from random import Random
from flint import fmpz_mat, nmod_mat

def monomials(d, n):
    if n == 1:
        yield (d,)
    else:
        for a in range(d + 1):
            for tail in monomials(d-a, n-1):
                yield (a,) + tail

# b=(1+sqrt(-11))/2, b^2=b-3. Each term has coefficient A*t+B.
terms = [
    ((3,0,0,0,0),1,0), ((2,1,0,0,0),1,-3), ((1,2,0,0,0),-2,-3),
    ((0,3,0,0,0),-1,0), ((1,0,2,0,0),0,3), ((0,1,2,0,0),-1,0),
    ((1,0,0,2,0),1,0), ((0,1,0,2,0),1,3), ((0,0,1,1,1),2,0),
    ((1,0,0,0,2),-1,-3), ((0,1,0,0,2),0,-3)
]

def macaulay(n, d):
    columns = {x:i for i,x in enumerate(monomials(6,5))}
    result = []
    for a, h in product(range(5), monomials(4,5)):
        row = [0]*420
        for exp, slope, const in terms:
            if not exp[a]:
                continue
            dest = [x+y for x,y in zip(exp,h)]
            dest[a] -= 1
            j = 2*columns[tuple(dest)]
            row[j] += exp[a]*(slope*n[0]+const*d[0])
            row[j+1] += exp[a]*(slope*n[1]+const*d[1])
        brow = [k for x,y in zip(row[::2],row[1::2]) for k in (-3*y, x+y)]
        result += [row,brow]
    return result

def minor(rows, seed):
    indices = list(range(len(rows)))
    Random(seed).shuffle(indices)
    echelon, rank = nmod_mat([rows[i] for i in indices], 23).transpose().rref()
    assert rank == 420
    pivots = [next(column for column in range(echelon.ncols()) if echelon[row, column])
              for row in range(rank)]
    return abs(int(fmpz_mat([rows[indices[i]] for i in pivots]).det()))


if __name__ == "__main__":
    allowed = {2, 3, 7, 11}
    for name, numerator, denominator in [
        ("A", (0, -1), (1, 0)),
        ("B", (-3, 6), (14, -1)),
    ]:
        rows = macaulay(numerator, denominator)
        common = 0
        for seed in range(6):
            value = minor(rows, seed)
            common = gcd(common, value)
            print(name, "minor", seed + 1, "decimal length", len(str(value)))
        for prime in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61):
            exponent = 0
            while common % prime == 0:
                common //= prime
                exponent += 1
            if exponent:
                print(name, "minor gcd factor", prime, exponent)
                if prime not in allowed:
                    rank = nmod_mat(rows, prime).rank()
                    assert rank == 420, (name, prime, rank)
                    print(name, "rank at", prime, rank)
        print(name, "remaining cofactor", common)
        assert common == 1
