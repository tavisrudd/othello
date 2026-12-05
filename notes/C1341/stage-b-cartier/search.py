"""Cartier constraints on the six-dimensional algebraic differential pencil."""
import ast
import json
import math
import subprocess
import sys
from fractions import Fraction


def short_model(x):
    t = x-5
    l = 5*x-729
    m = l+27*t
    return -27*704**2*m*(l+243*t), 54*(-704)**3*m*(l*l-486*l*t-19683*t*t)


def hasse_values(p):
    # Terms in (x^3+A*x+B)^n with x-degree p-1 have 2*j+3*k=n.
    n = (p-1)//2
    terms = []
    for k in range(n//3+1):
        if (n-3*k) % 2 == 0:
            j = (n-3*k)//2
            terms.append((math.comb(n,k)*math.comb(n-k,j) % p, j, k))
    values = []
    for i in range(n+1):
        a, b = short_model(i)
        values.append(sum(c*pow(a,j,p)*pow(b,k,p) for c,j,k in terms) % p)
    return values


def interpolate(values, p):
    result = [0]*len(values)
    falling = [1]
    order = 0
    while values:
        scale = values[0]*pow(math.factorial(order), -1, p)
        for j, coeff in enumerate(falling):
            result[j] = (result[j]+scale*coeff) % p
        falling = [(a-order*b) % p for a,b in zip([0]+falling,falling+[0])]
        values = [(b-a) % p for a,b in zip(values,values[1:])]
        order += 1
    return result


def mul(a, b, p):
    result = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i+j] += x*y
    return [v % p for v in result]


def rows(p):
    h = interpolate(hasse_values(p), p)
    square = mul(h,h,p)
    fifth = mul(mul(square,square,p),h,p)
    # H^5/(X-27); the suppressed 1/32 is an invertible common scalar.
    quotient = [0]*(len(fifth)-1)
    for i in range(len(quotient)-1,-1,-1):
        quotient[i] = (fifth[i+1]+(27*quotient[i+1] if i+1 < len(quotient) else 0)) % p
    assert (fifth[0]+27*quotient[0]) % p == 0
    indices = range(p-1, len(quotient)+5, p)
    return [[quotient[k-j] if 0 <= k-j < len(quotient) else 0 for j in range(6)]
            for k in indices]


def multiply(left, right):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*right)] for row in left]


def reduce_lattice(basis):
    raw = "["+"\n".join("["+" ".join(map(str,row))+"]" for row in basis)+"]"
    out = subprocess.run([sys.argv[2], "-a", "lll", "-m", "proved"], input=raw,
                         text=True, capture_output=True, check=True).stdout
    return [[int(x) for x in row.split()] for row in out.strip().strip("[]\n ").split("]\n[")]


def norm2(vector):
    return sum(x*x for x in vector)


def normalized(vector):
    first = next(x for x in vector if x)
    return vector if first > 0 else [-x for x in vector]


def transform_columns():
    # P_*(X)=(X-5)^5 P_z((5X-729)/(X-5)); j indexes z^j.
    columns = []
    for j in range(6):
        poly = [1]
        for linear in [[-729,5]]*j + [[-5,1]]*(5-j):
            poly = [linear[0]*a+linear[1]*b for a,b in zip(poly+[0],[0]+poly)]
        columns.append(poly)
    return list(zip(*columns))


def min_independent_norm(basis):
    orthogonal = []
    norms = []
    for v in basis:
        w = list(map(Fraction,v))
        for unit,norm in zip(orthogonal,norms):
            projection = sum(a*b for a,b in zip(v,unit))/norm
            w = [a-projection*b for a,b in zip(w,unit)]
        norm = sum(a*a for a in w)
        assert norm > 0
        orthogonal.append(w)
        norms.append(norm)
    lower = min(norms[1:])
    return math.isqrt(lower.numerator // lower.denominator)


def main():
    primes = [p for p in range(7,252) if p != 11 and all(p%d for d in range(2,math.isqrt(p)+1))]
    basis = [[int(i == j) for j in range(6)] for i in range(6)]
    ranks = []
    for p in primes[:-8]:
        conditions = multiply(rows(p),transform_columns())
        images = multiply(conditions, list(zip(*basis)))
        fields = [p]+[x % p for row in images for x in row]
        raw = subprocess.run([sys.argv[1]],input=" ".join(map(str,fields))+"\n",
                             text=True,capture_output=True,check=True).stdout
        kernel = ast.literal_eval(raw)
        pivots = [next(i for i,x in enumerate(row) if x) for row in kernel]
        lift = kernel + [[p*int(i == j) for j in range(6)] for i in range(6) if i not in pivots]
        basis = reduce_lattice(multiply(lift,basis))
        ranks.append(6-len(kernel))
    basis = sorted(map(normalized,basis),key=norm2)
    fresh = {p:[all(sum(a*b for a,b in zip(row,v)) % p == 0 for row in multiply(rows(p),transform_columns())) for v in basis]
             for p in primes[-8:]}
    print(json.dumps(dict(primes=primes[:-8],ranks=ranks,basis=basis,independent_norm_floor=min_independent_norm(basis),fresh=fresh), indent=2))


if __name__ == "__main__":
    main()
