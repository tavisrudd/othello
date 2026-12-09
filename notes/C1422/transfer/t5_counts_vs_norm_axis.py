"""C1422 transfer test T5 (exact; numpy): point counts of every member s + t c over F_p against the
elliptic norm axis.  If IJ(X_t) ~ E^5 with A5 acting through the five-dimensional module, then
#X_t(F_p) = 1 + p + p^2 + p^3 - 5 p a, with a = +-a_p(E_z), z = 9/t^2,
j_root(z) = (z+27)(z+3)^3/z, j_quot(z) = (z+27)(z+243)^3/z^3."""
import itertools, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python -I drops the script directory
from pencil import s_c

def ap_from_j(j, p):
    """a_p up to the quadratic-twist sign for the curve y^2 = x^3 + 3k x + 2k, k = j/(1728 - j)."""
    k = j * pow((1728 - j) % p, -1, p) % p
    a, b = 3 * k % p, 2 * k % p
    assert (4 * a**3 + 27 * b * b) % p
    assert (1728 * 4 * a**3 * pow(4 * a**3 + 27 * b * b, -1, p) - j) % p == 0
    xs = np.arange(p); rhs = (xs**3 + a * xs + b) % p
    sq = np.zeros(p, dtype=np.int64); sq[(xs * xs) % p] = 1
    leg = np.where(rhs == 0, 0, np.where(sq[rhs] == 1, 1, -1))
    return -int(leg.sum())

for p in (7, 11, 13, 17, 19, 23):
    grids = np.meshgrid(*[np.arange(p, dtype=np.int64)] * 5, indexing='ij')
    y = [g.ravel() for g in grids]; x = y + [(-sum(y)) % p]
    s, c = s_c(x); s %= p; c %= p
    hist = np.bincount(s * p + c, minlength=p * p).reshape(p, p)   # hist[s, c]
    chi = lambda v: 0 if v % p == 0 else (1 if pow(v, (p - 1) // 2, p) == 1 else -1)
    ok = bad = 0; lines = []
    for t in range(1, p):
        t2 = t * t % p
        if (5 * t2 - 9) % p == 0 or (3 * t2 + 1) % p == 0: continue          # chordal, 5A2
        aff = sum(int(hist[sv, cv]) for sv in range(p) for cv in range(p) if (sv + t * cv) % p == 0)
        proj = (aff - 1) // (p - 1)
        dev = proj - (1 + p + p * p + p**3)
        z = 9 * pow(t2, -1, p) % p
        jr = (z + 27) * (z + 3)**3 * pow(z, -1, p) % p
        jq = (z + 27) * (z + 243)**3 * pow(z, -3, p) % p
        if dev % (5 * p):
            bad += 1; lines.append(f"t={t}: deviation {dev} not divisible by 5p"); continue
        a = -dev // (5 * p)
        info = []
        for nm, j in (("root", jr), ("quot", jq)):
            if j in (0, 1728 % p): info.append(f"{nm}: j={j} (extra twists, skipped)"); continue
            e = ap_from_j(j, p); info.append(f"{nm}: |a_p|={abs(e)}")
            if abs(e) == abs(a): ok += 1
            else: bad += 1
        lines.append(f"t={t:2d} z={z:2d} a={a:3d} " + "; ".join(info) + f"  chi(z-5)={chi(z-5):+d} chi(z)=+1")
    print(f"p={p}: comparisons matching |a| = |a_p(E)|: {ok}, failing: {bad}")
    if p in (7, 13):
        for ln in lines: print("   " + ln)
