"""kappa = 25 - rank dF at landed ground states along residual-component directions (realise.py setup)."""
import sys, numpy as np
sys.path.insert(0, '.')
import importlib.util
spec = importlib.util.spec_from_file_location('R', 'realise.py'); src = open('realise.py').read().replace('\nmain()\n', '\n')
ns = {}; exec(compile(src, 'realise.py', 'exec'), ns)
rng = np.random.default_rng(7); rows = []
while len(rows) < 32:   # 8 directions x 4 distances
    c = ns['cone_point'](rng)
    if ns['ndistinct'](c) <= 6: continue
    d = ns['SIG'] * (ns['B'] @ c); d /= np.linalg.norm(d)
    for eps in (0.05, 0.3, 0.8, 1.5):
        th, res = ns['newton'](eps * d)
        sv = np.linalg.svd(ns['J'](th), compute_uv=False)
        r = int(np.sum(sv > 1e-8 * sv[0])); gap = sv[r - 1] / max(sv[r] if r < len(sv) else 1e-300, 1e-300)
        rows.append((eps, 25 - r, res, gap))
for eps in (0.05, 0.3, 0.8, 1.5):
    sel = [r for r in rows if r[0] == eps]
    print('eps', eps, 'kappa', sorted({r[1] for r in sel}), 'max res %.0e' % max(r[2] for r in sel), 'min gap %.1e' % min(r[3] for r in sel))
