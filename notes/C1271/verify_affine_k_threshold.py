"""Verify the exact k-of-n rigidity threshold for the affine forgetful-map graph A(2,n)(F_q)."""
import math, sys
sys.path.insert(0, "notes/C1267")
from x_dn_explore import GF, nauty_aut_order

def det2(F, p1, p2, p3):
    """2x2 affine determinant det([p2-p1, p3-p1]) = (x2-x1)(y3-y1) - (y2-y1)(x3-x1)."""
    s, m = F.sub_t, F.mul_t
    return s[m[s[p2[0]][p1[0]]][s[p3[1]][p1[1]]]][m[s[p2[1]][p1[1]]][s[p3[0]][p1[0]]]]

def norm_aff2(F, pts):
    """Normalize >=3 affinely independent points in A^2(F) so pts[0..2] -> (0,0),(1,0),(0,1)."""
    p0, p1, p2 = pts[0], pts[1], pts[2]
    s, m, d = F.sub_t, F.mul_t, F.div_t
    # Matrix M = [[x1-x0, x2-x0], [y1-y0, y2-y0]]
    a = s[p1[0]][p0[0]]; b = s[p2[0]][p0[0]]
    c = s[p1[1]][p0[1]]; dd = s[p2[1]][p0[1]]
    det = s[m[a][dd]][m[b][c]]
    idet = F.inv_t[det]
    out = []
    for p in pts[3:]:
        dx = s[p[0]][p0[0]]; dy = s[p[1]][p0[1]]
        u = m[s[m[dd][dx]][m[b][dy]]][idet]
        v = m[s[m[a][dy]][m[c][dx]]][idet]
        out.append((u, v))
    return tuple(out)

def analyze_A2n(q, n):
    F = GF(q)
    frame = [(0, 0), (1, 0), (0, 1)]
    # Points not on x=0, y=0, x+y=1:
    cands = [(a, b) for a in range(1, q) for b in range(1, q) if F.add_t[a][b] != 1]
    m_extra = n - 3
    verts = []
    def bt(chosen):
        if len(chosen) == m_extra:
            verts.append(tuple(chosen))
            return
        prev = frame + chosen
        for p in cands:
            ok = True
            for q1 in chosen:
                for q2 in frame:
                    if det2(F, p, q1, q2) == 0:
                        ok = False; break
                if not ok: break
            if not ok: continue
            for i in range(len(chosen)):
                for j in range(i+1, len(chosen)):
                    if det2(F, p, chosen[i], chosen[j]) == 0:
                        ok = False; break
                if not ok: break
            if ok:
                chosen.append(p); bt(chosen); chosen.pop()
    bt([])
    N = len(verts)
    classes = [dict() for _ in range(n)]
    for idx, v in enumerate(verts):
        pts = frame + list(v)
        for i in range(n):
            key = norm_aff2(F, pts[:i] + pts[i+1:])
            classes[i].setdefault(key, []).append(idx)
    fsizes = sorted({len(f) for f in classes[0].values()})
    print(f"=== A(2,{n})(F_{q}): |V|={N}, fibre_sizes={fsizes}, |S_n x Aut|={math.factorial(n)*F.e} ===")
    for k in range(2, n + 1):
        adj = [set() for _ in range(N)]
        for c in range(k):
            for fib in classes[c].values():
                for i in range(len(fib)):
                    u = fib[i]
                    for j in range(i+1, len(fib)):
                        v = fib[j]; adj[u].add(v); adj[v].add(u)
        aut = nauty_aut_order(N, adj)
        nat = math.factorial(k) * math.factorial(n - k) * F.e
        ratio = f"{aut/nat:.4g}" if isinstance(aut, int) else "HUGE"
        print(f"  k={k}: |Aut|={aut}, |Gamma_(n,k)|={nat}, ratio={ratio}")

if __name__ == "__main__":
    for q in (5, 7):
        analyze_A2n(q, 5)
    analyze_A2n(7, 6)
