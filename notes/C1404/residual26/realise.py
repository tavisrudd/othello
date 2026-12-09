"""C1404 residual26: is the residual vertex-cone component realised by ground states?
For a real unit point L of a cone piece, start at z = s*exp(i*eps*theta_L) (theta = SIG*L, apex 0) and run
Gauss-Newton (min-norm steps, apex phase fixed) on F = P_-(z) to an exact zero.  Realised tangent direction:
dist ~ eps^2 (or 0 on straight flats) and the landing direction -> L.  Obstructed: dist ~ eps.
Real points of the residual piece: least squares on the 15 cone quadrics from seeded starts, kept when theta
takes > 6 distinct values (flat points take <= 4, hexagon points <= 6, isolated rays 2).  Seeded; sampled evidence."""
import sys, json
import numpy as np
sys.path.insert(0, '/home/tavis/src/othello/notes/C1404')
import c1404_exact26 as E
from scipy.optimize import least_squares
C = np.array(E.model_C(), float); Pm = (np.eye(26) - C / 5) / 2
SIG = np.array(E.SIG, float); s = np.concatenate([[1.0], SIG])
B = np.array(E.B12, float).T                      # 25 x 12
LINES = E.NSLINES
def quads(c):
    L = B @ c; return np.array([np.sum(SIG[l] * L[l] ** 2) for l in LINES])
def cone_point(rng):
    while True:
        c0 = rng.standard_normal(12)
        r = least_squares(lambda c: np.concatenate([quads(c), [c @ c - 1]]), c0, xtol=1e-15, ftol=1e-15, gtol=1e-15)
        c = r.x / np.linalg.norm(r.x)
        if np.max(np.abs(quads(c))) < 1e-12:
            return c
def ndistinct(c, tol=1e-6):
    v = np.sort(np.concatenate([[0.0], SIG * (B @ c)])); return 1 + int(np.sum(np.diff(v) > tol))
def F(th25):
    z = s * np.exp(1j * np.concatenate([[0.0], th25])); w = Pm @ z; return np.concatenate([w.real, w.imag])
def J(th25):
    z = s * np.exp(1j * np.concatenate([[0.0], th25])); A = Pm @ np.diag(1j * z); A = A[:, 1:]
    return np.vstack([A.real, A.imag])
def newton(th, it=60):
    for _ in range(it):
        f = F(th)
        if np.linalg.norm(f) < 1e-14: break
        th = th - np.linalg.lstsq(J(th), f, rcond=1e-10)[0]
    return th, np.linalg.norm(F(th))
def probe(c, eps_list):
    th_dir = SIG * (B @ c); th_dir /= np.linalg.norm(th_dir); rows = []
    for eps in eps_list:
        th0 = eps * th_dir; th, res = newton(th0.copy()); d = np.linalg.norm(th - th0)
        cosang = float(th @ th_dir / np.linalg.norm(th)); rows.append([eps, d, d / eps, d / eps ** 2, cosang, res])
    return rows
def main():
    rng = np.random.default_rng(20261208); eps_list = [0.2, 0.1, 0.05, 0.025, 0.0125, 0.00625]
    out = {'eps': eps_list, 'residual': [], 'controls': {}}
    d = json.load(open('pieces.json'))
    from fractions import Fraction; fl = np.array([[float(Fraction(str(x))) for x in v] for v in d['flats'][0]]); out['controls']['flat'] = probe(fl.T @ rng.standard_normal(3) / 1, eps_list)
    got = 0; tries = 0; hexpt = None
    while got < 6 and tries < 400:
        tries += 1; c = cone_point(rng); nd = ndistinct(c)
        if nd > 6:
            out['residual'].append({'ndistinct': nd, 'rows': probe(c, eps_list)}); got += 1
        elif nd in (5, 6) and hexpt is None:
            hexpt = c; out['controls']['hexagon_like_ndistinct_%d' % nd] = probe(c, eps_list)
    out['tries'] = tries
    json.dump(out, open('realise.json', 'w'), indent=1)
    def show(name, rows):
        print(name, ' '.join('eps=%.4g d/eps=%.3g d/eps2=%.3g cos=%.4f res=%.0e' % (r[0], r[2], r[3], r[4], r[5]) for r in rows[::2]))
    for k, v in out['controls'].items(): show(k, v)
    for e in out['residual']: show('R nd=%d' % e['ndistinct'], e['rows'])
main()
