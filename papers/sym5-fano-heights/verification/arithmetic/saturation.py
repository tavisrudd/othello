"""Check the finite controls with Ergodis or standalone prime-field elimination."""
import itertools
import math
import subprocess
import sys

def portable_rank(prime, rows):
    basis = {}
    for source in rows:
        row = [entry % prime for entry in source]
        for pivot in sorted(basis):
            factor = row[pivot]
            if factor:
                row = [(x - factor*y) % prime for x, y in zip(row, basis[pivot])]
        pivot = next((i for i, entry in enumerate(row) if entry), None)
        if pivot is not None:
            scale = pow(row[pivot], -1, prime)
            basis[pivot] = [entry * scale % prime for entry in row]
    return len(basis)


def rank(p, rows):
    if sys.argv[1] == "--portable":
        return portable_rank(p, rows)
    values = " ".join(str(x % p) for row in rows for x in row)
    job = f"{p} {len(rows)} {len(rows[0])} {values}\n"
    return int(subprocess.run([sys.argv[1]], input=job, text=True,
                              check=True, capture_output=True).stdout)

def count(q, model):
    a, b, c = model
    return 1 + sum(1 if (v := (x**3+a*x*x+b*x+c) % q) == 0
                   else 2*int(pow(v, (q-1)//2, q) == 1) for x in range(q))

def eye(n, pos):
    return [int(i == pos) for i in range(n)]

def tensor_check(q, trace):
    # Companion matrix of Frobenius, followed by the determinant twist.
    F = [[0, -q], [1, trace]]
    tensor = []
    for i in range(32):
        tensor.append([math.prod(F[(i >> k) & 1][(j >> k) & 1] for k in range(5))
                       - (q*q if i == j else 0) for j in range(32)])
    return rank(5, tensor)

def directions_at_five():
    orbits = {}
    for w in range(32):
        orbit = sorted({((w << k) | (w >> (5-k))) & 31 for k in range(5)})
        orbits[tuple(orbit)] = [sum(v.bit_count() == j for v in orbit) for j in range(6)]
    assert all(row[j] % 5 == 0 for row in orbits.values() for j in range(1,5))
    assert rank(5, list(orbits.values())) == 2
    print("C5 word orbits:", len(orbits), "symmetric image rank 2, pure coordinates 0 and 5")
    # y -> y+3x; basis x^(5-i)y^i. All inertia differences have zero y^5.
    tau = [[math.comb(i,j)*3**(i-j) if j<i else 0 for j in range(6)]
           for i in range(6)]
    r = rank(5, tau)
    assert all(row[5] == 0 for row in tau) and rank(5, tau+[eye(6,5)]) == r+1
    assert rank(5, tau+[eye(6,0)]) == r
    print("Tate transvection at 11: rank", r, "top pure vector adds one dimension")

def wedge_three():
    # Two generators of PSL2(5) on infinity,0,1,2,3,4. W = permutation/diagonal.
    points = [None,0,1,2,3,4]
    gens = [[points.index(None if t is None else (t+1)%5) for t in points],
            [points.index(0 if t is None else None if t==0 else -pow(t,-1,5)%5) for t in points]]
    delta = []
    for perm in gens:
        for i in range(5):
            delta.append([int(perm[j] == i)-int(perm[j] == 5)-int(i==j) for j in range(5)])
    assert rank(3,delta)==5
    print("W fixed dimension at 3: 0")
    # Ordered input columns: (w_i-w_4)e, 3w_4 e, w_j f with phi(e)=a, phi(f)=3b.
    labels = [[a-b for a,b in zip(eye(5,i),eye(5,4))] for i in range(4)]
    labels += [[3*t for t in eye(5,4)]] + [eye(5,j) for j in range(5)]
    perms = [(p, (-1)**sum(p[i]>p[j] for i in range(5) for j in range(i+1,5)))
             for p in itertools.permutations(range(5))]
    mixed = []
    n = 0
    for cols in itertools.combinations(range(10),5):
        bdeg = sum(j>=5 for j in cols)
        det = sum(s*math.prod(labels[col][i] for i,col in zip(p,cols)) for p,s in perms)
        value = det*3**bdeg
        assert value%3==0
        if bdeg>=2:
            assert value%9==0
        if bdeg==1 and value%9:
            assert cols[:4] == (0,1,2,3)
            mixed.append(value//3 % 3)
        n+=1
    assert mixed==[1]*5 and n==252
    print("252 exterior generators: one-slow map after /3 is the sum on W:", *mixed)
    # psi3 of y^2=x^3+A*x+B is 3x^4+6Ax²+12Bx−A².
    a,b=884736,368050176
    coeff=[-a*a,12*b,6*a,0,3]
    other=[-339738624,2359296,-768,1]
    assert coeff==[3*((other[i-1] if i else 0)+(768*other[i] if i<4 else 0)) for i in range(5)]
    assert (-768)**3+a*(-768)+b == -(2**10*3**3)**2
    assert all((x**3-4*x*x+64*x-48)%7 for x in range(7))
    assert [other[i]*192**i for i in range(4)]==[192**3*j for j in [-48,64,-4,1]]
    print("root 3-line: x=-768, ordinate square class -1; other cubic has no F7 root")
    assert 46656//3**5==192 and 192%9==3

def main():
    base=(-1,-77,289)
    twist=(1,-1933,32263)
    a23=24-count(23,base)
    assert pow(-11,11,23)==1 and tensor_check(23,a23)==32
    trace17=18-count(17,twist)
    assert (trace17**2-68)%5==3 and pow(3,2,5)==4
    assert 22**2==27**3+27**2-1933*27+32263
    print("split Frobenius 23: tensor F−1 rank 32; twist trace at 17:", trace17)
    print("4400s2 point (27,22) specializes to nonsingular (2,2) at 5")
    x, y = 27 % 5, 22 % 5
    assert (x, y) == (2, 2) and (2*y) % 5 != 0
    assert (3**3 + 3**2 - 1933*3 + 32263) % 5 == (3*3**2 + 2*3 - 1933) % 5 == 0
    wedge_three()
    directions_at_five()
    for p in [2,3,5]:
        primes = [q for q in range(13,270) if all(q%k for k in range(2,math.isqrt(q)+1))
                  and pow(-11,(q-1)//2,q)==1 and q%p!=1
                  and count(q,base)%p==0 and count(q,base)%(p*p)!=0]
        print(f"eligible split good q in [13,269] for {p}:", *primes)
    assert count(257,twist)==240 and 257%5==2

if __name__ == "__main__":
    main()
