"""Calibration of hex_points_local.py's Newton test at known points of R: a refined generic sample point and a k=7 ray."""
# Newton uses a truncated pseudo-inverse keeping the 9 largest singular values (rank 9 = codimension of R).
import json, random, mpmath as mp, sympy as sp, numpy as np
mp.mp.dps = 60
src = open('hex_points_local.py').read().split('d = json.load')[0]; ns = {}; exec(src, ns)
fq, fj = ns['fq'], ns['fj']; rnd = random.Random(5)
def test(p):
    p = p / mp.norm(p); J = mp.matrix(fj(*p)); U, S, Vh = mp.svd_c(J); ker = sum(1 for k in range(12) if abs(S[k]) < mp.mpf(10) ** -40)
    out = []
    for delta in (mp.mpf('1e-6'), mp.mpf('1e-9')):
        w = sum((mp.mpf(rnd.gauss(0, 1)) * Vh.H[:, kk] for kk in range(12) if abs(S[kk]) < mp.mpf(10) ** -40), mp.zeros(12, 1)); w /= mp.norm(w)
        z = p + delta * w; z0 = z.copy()
        for _ in range(30):
            f = mp.matrix(fq(*z))
            if mp.norm(f) < mp.mpf(10) ** -50: break
            Uz, Sz, Vz = mp.svd_c(mp.matrix(fj(*z))); step = mp.zeros(12, 1)
            for k in range(12):
                if k in sorted(range(12), key=lambda j: -abs(Sz[j]))[:9]: step += Vz.H[:, k] * ((Uz[:, k].H * f)[0] / Sz[k])
            z = z - step
        out.append(mp.nstr(mp.norm(z - z0) / delta ** 2, 3))
    return ker, mp.nstr(max(abs(v) for v in fq(*p)), 2), out
d = json.load(open('pieces.json'))
k7 = [v for k, v in d['rays'].items() if d['kd'][int(k)] == 5][0]
print('k7 ray', test(mp.matrix([mp.mpf(sp.Rational(c).p) / sp.Rational(c).q for c in k7])))
src2 = open('interp_quadrics.py').read().split('mons = list')[0]; ns2 = {}; exec(src2.replace('while len(pts) < 120', 'while len(pts) < 2'), ns2)
for p in ns2['pts']: print('generic R', test(mp.matrix(p)))
