# Exact even moments (mod a prime) of the skewness cubic p3 on the centred unit
# sphere with weight Delta^beta, beta = 0 or 2, then recurrence and transfer tests.
# Gaussian reduction: centring = integrate over u with formal variance -1/n, where
# mu_a(s,u) = sum_j s^j/j! E (u+Z)^(a+3j).  beta=2 uses Andreief: n! det(mu_{i+j}).
import sys
from flint import nmod_poly, nmod_mat, nmod
import os
P = int(os.environ.get("PR", (1 << 61) - 1))
S = int(sys.argv[2]) if len(sys.argv) > 2 else 120      # top power of s (even)
n = int(sys.argv[1])
D = 3 * S + 2 * n * (n - 1) + 8                          # u-degree slots per power of s
fact = [1]
for i in range(1, 4 * S + 400): fact.append(fact[-1] * i % P)
inv = lambda x: pow(x % P, P - 2, P)
ifact = [inv(f) for f in fact]
dfact = [1]                                              # (2m-1)!!
for m in range(1, 2 * S + 200): dfact.append(dfact[-1] * (2 * m - 1) % P)

def mu(a):
    c = [0] * ((S + 1) * D)
    for j in range(S + 1):
        N = a + 3 * j
        for m in range(N // 2 + 1):                      # (N choose 2m) (2m-1)!! u^(N-2m)
            c[j * D + N - 2 * m] = (fact[N] * ifact[2 * m] % P * ifact[N - 2 * m] % P
                                    * dfact[m] % P * ifact[j]) % P
    return nmod_poly(c, P)
def trunc(f): return nmod_poly(f.coeffs()[:(S + 1) * D], P)
def mul(f, g): return trunc(f * g)
def det(M):                                              # Laplace by subsets
    k = len(M); best = {0: nmod_poly([1], P)}
    for r in range(k):
        new = {}
        for mask, v in best.items():
            for c in range(k):
                if mask >> c & 1: continue
                t = mul(v, M[r][c])
                if bin(mask >> (c + 1)).count('1') & 1: t = -t
                key = mask | 1 << c
                new[key] = new[key] + t if key in new else t
        best = new
    return best[(1 << k) - 1]
def sphere_moments(F, beta):
    c = [int(x) for x in F.coeffs()]; c += [0] * ((S + 1) * D - len(c))
    d2 = (n - 1) * inv(2) % P + beta * n * (n - 1) * inv(4) % P     # d/2
    out = []; iv = P - inv(n)
    poch = 1; a = d2 % P
    for k in range(S // 2 + 1):
        j = 2 * k; g = 0; pw = 1
        for m in range(D // 2):
            g = (g + c[j * D + 2 * m] * dfact[m] % P * pw) % P; pw = pw * iv % P
        out.append(g * fact[j] % P * inv(poch) % P)
        for _ in range(3): poch = poch * a % P * 2 % P; a = (a + 1) % P
    i0 = inv(out[0]); return [x * i0 % P for x in out]

ms = [mu(a) for a in range(2 * n - 1)]
F0 = nmod_poly([1], P)
for _ in range(n): F0 = mul(F0, ms[0])
m0 = sphere_moments(F0, 0)
m2 = sphere_moments(det([[ms[i + j] for j in range(n)] for i in range(n)]), 2)

def nullity(seqs, deg):                                  # sum_i P_i(k) seq_i(k) = 0 ?
    rows = min(len(s) for s in seqs); cols = len(seqs) * (deg + 1)
    if rows < cols + 6: return None
    M = [[pow(k, e, P) * s[k] % P for s in seqs for e in range(deg + 1)] for k in range(rows)]
    return cols - nmod_mat(M, P).rank()
sh = lambda s, i: s[i:]
print('n', n, 'moments known', len(m0))
if n == 4:
    ok = True
    for beta, m in ((0, m0), (2, m2)):
        v = 1
        for k in range(len(m)):                          # closed form, p3^2 max = 1/12 * 4 = 1/3
            ok &= (v == m[k]); h = inv(2); s6 = inv(6)
            v = v * (h + k) % P * ((1 + beta) * h + k) % P * inv((5 * s6 + beta + k) * (7 * s6 + beta + k)) % P * inv(3) % P
    print('n=4 closed form exact for beta 0,2:', ok)
for name, m in (('beta0', m0), ('beta2', m2)):
    for w in range(1, 6):
        hit = next((d for d in range(0, 40) if nullity([sh(m, i) for i in range(w + 1)], d)), None)
        if hit is not None: print(name, 'recurrence width', w, 'degree', hit); break
        print(name, 'no recurrence of width', w, 'in tested degrees')
for w in range(1, 6):
    hit = next((d for d in range(0, 40) if nullity([m2] + [sh(m0, i) for i in range(w)], d)), None)
    if hit is not None: print('beta2 moment = rational combination of', w, 'shifted beta0 moments, degree', hit); break
    print('no transfer with', w, 'beta0 shifts')
