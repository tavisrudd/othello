"""Seven-cluster split-square model at high precision (mpmath).

Rebuilds the path-corrected family from the paper's formulas, checks the
limiting stiffnesses A_t, A_s, B_t, B_s, C0, J, the slow mobility, and finds
the four saddles.  Run:
  uv run --no-project --with mpmath python model.py
"""
from mpmath import mp, mpf, matrix, cos, sin, pi, sqrt, findroot, lu_solve, eigsy, det

mp.dps = 110
kap = mpf(19) / 10


def limit_point():
    f = lambda q, w: [w**2 - (q*q + 6*q + 1)/(1 + q)**2,
                      4*(1 - q*q)*w - 2*q*q*w*w - (3*q - 1)*(q + 1)]
    r = findroot(f, (mpf('0.6505'), mpf('1.3983')))
    return r[0], r[1]


QS, OM = limit_point()


def constants():
    q, w = QS, OM
    rho = 1 + q
    al = w - 1 - q*(1 + w)
    be = 1 - w - q*(1 + w)
    U0 = 2 + w*w + (al*al - rho*rho)/2
    U = -w*(w*w - 1) + w*U0/2 - 2*kap
    V = U0/2 - 2*w*kap
    W0 = w - 2*kap
    c = dict(a=1/(7 + q), rho=rho, U0=U0,
             At=-2*w*(al + rho) - 4*(1 + w)*be,
             Bt=-2*(2 + w)*(al - rho),
             As=2*(U - W0)*(al + rho) + 4*V*be,
             Bs=2*(U + W0)*(al - rho),
             C0=2*(2 + w*w) - (al + rho)**2, J=8*rho)
    c['K'] = c['J']**2/(4*c['C0'])
    # slow mobilities, see report: S_x = sx/a, S_y = sy/a
    c['sx'] = mpf(1)/4
    c['sy'] = (6 + rho)/(4*(2 + 3*rho))
    return c


# cluster order: A-,A+,B-,B+,C-,C+,W
def family(s, t):
    """masses, phases, densities with exact balance (path correction)."""
    s, t = mpf(s), mpf(t)
    q, w = QS - t, OM
    rho, a = 1 + q, 1/(7 + q)
    al = w - 1 - q*(1 + w)
    Ud = 2 + w*w + (al*al - rho*rho)/2
    U0 = Ud + ((1 + q)**2*w*w - q*q - 6*q - 1)/2
    g = w*(w + 1) - U0/2
    j = U0/2 - w*(w - 1)
    m = [a]*6 + [a*rho]
    sg = [-1, 1, -w, w, -1, 1, 0]
    base = [0, 0, pi/2, pi/2, pi, pi, 3*pi/2]
    ph = [base[i] + s*sg[i] for i in range(7)]
    P = matrix(7, 7)

    def put(i, k, v):
        P[i, k] = v
        P[k, i] = v
    for c in (0, 2, 4):
        put(c, c + 1, mpf(1))
    # AB block rows A-,A+ ; columns B-,B+
    p0 = [[mpf(1), q], [q, mpf(1)]]
    p1 = [[g - kap, -kap], [j - kap, -kap]]
    for x in range(2):
        for y in range(2):
            put(x, 2 + y, p0[x][y] + s*p1[x][y])
            # reflection: A<->C and all signs reversed: (A_x,B_y)->(C_{1-x},B_{1-y})
            put(4 + 1 - x, 2 + 1 - y, p0[x][y] + s*p1[x][y])
    pw = [(g + 2 - 2*kap)/rho, (j - 2 - 2*kap)/rho]
    for x in range(2):
        put(x, 6, 1 + s*pw[x])
        put(4 + 1 - x, 6, 1 + s*pw[x])
    path = [0, 2, 4, 6, 5, 3, 1]
    F = [sum(m[i]*m[k]*P[i, k]*sin(ph[i] - ph[k]) for k in range(7)) for i in range(7)]
    M = matrix(7, 6)
    for e in range(6):
        i, k = path[e], path[e + 1]
        v = m[i]*m[k]*sin(ph[i] - ph[k])
        M[i, e] += v
        M[k, e] -= v
    sol = lu_solve(M[0:6, 0:6], matrix([-F[i] for i in range(6)]))
    for e in range(6):
        i, k = path[e], path[e + 1]
        put(i, k, P[i, k] + sol[e])
    return m, ph, P, max(abs(sol[e]) for e in range(6))


# displacement coordinates (x,y,z,rA,rB,rC), W fixed:
# etaA = x-y+z, etaC = -x-y+z, etaB = -2y ; halves eta -+ r/2
T = matrix([[1, -1, 1, -.5, 0, 0], [1, -1, 1, .5, 0, 0],
            [0, -2, 0, 0, -.5, 0], [0, -2, 0, 0, .5, 0],
            [-1, -1, 1, 0, 0, -.5], [-1, -1, 1, 0, 0, .5],
            [0, 0, 0, 0, 0, 0]])


class Model:
    def __init__(self, s, t):
        self.s, self.t = mpf(s), mpf(t)
        self.m, self.ph, self.P, self.corr = family(s, t)
        self.E0 = self._E(matrix(6, 1))

    def _E(self, X):
        th = [self.ph[i] + (T[i, :]*X)[0] for i in range(7)]
        return -sum(self.m[i]*self.m[k]*self.P[i, k]*cos(th[i] - th[k])
                    for i in range(7) for k in range(i))

    def dE(self, X):
        return self._E(X) - self.E0

    def grad_hess(self, X):
        th = [self.ph[i] + (T[i, :]*X)[0] for i in range(7)]
        g7 = matrix(7, 1)
        H7 = matrix(7, 7)
        for i in range(7):
            for k in range(7):
                if i != k:
                    w = self.m[i]*self.m[k]*self.P[i, k]
                    g7[i] += w*sin(th[i] - th[k])
                    c = w*cos(th[i] - th[k])
                    H7[i, i] += c
                    H7[i, k] -= c
        return T.T*g7, T.T*H7*T

    def mobility(self):
        """6x6 mobility G in (x,y,z,r): pseudo-inverse via quotient metric."""
        M = matrix(7, 7)
        for i in range(7):
            M[i, i] = self.m[i]
        tot = sum(self.m)
        mv = matrix(self.m)
        Mq = M - mv*mv.T/tot
        return (T.T*Mq*T)**-1

    def scales(self):
        c = constants()
        a_x = c['At']*self.t + c['As']*self.s
        a_y = c['Bt']*self.t + c['Bs']*self.s
        s = self.s
        return dict(ax=a_x, ay=a_y, Lx=s**2*sqrt(a_y/c['K']), Ly=s**2*sqrt(a_x/c['K']),
                    Lz=s**2*sqrt(a_x*a_y/(c['K']*c['C0'])),
                    D=c['a']**2/c['K']*s**6*a_x*a_y)

    def saddle(self, su, sv):
        sc = self.scales()
        X = matrix([su*sc['Lx'], sv*sc['Ly'], -su*sv*sc['Lz'], 0, 0, 0])
        g, H = self.grad_hess(X)           # relax r, then damped Newton
        Hr = H[3:6, 3:6]
        dr = lu_solve(Hr, -g[3:6])
        for i in range(3):
            X[3 + i] += dr[i]
        for it in range(60):
            g, H = self.grad_hess(X)
            d = lu_solve(H, -g)
            f = max(abs(d[0])/sc['Lx'], abs(d[1])/sc['Ly'])
            X = X + d*(min(1, mpf("0.3")/f) if f else 1)
            if f < mpf(10)**-35:
                break
        return X, it


def index(H):
    ev = eigsy(H, eigvals_only=True)
    return sum(1 for e in ev if e < 0)


if __name__ == '__main__':
    c = constants()
    for k, v in c.items():
        print(f'{k:4s} {mp.nstr(v, 14)}')
    print('D0=a^2 As Bs/K', mp.nstr(c['a']**2*c['As']*c['Bs']/c['K'], 12))
    G = Model(0, 0).mobility()
    Gss, Gsf, Gff = G[0:2, 0:2], G[0:2, 2:6], G[2:6, 2:6]
    S = Gss - Gsf*Gff**-1*Gsf.T
    print('Schur mobility *a:', [mp.nstr(S[i, j]*c['a'], 12) for i in range(2) for j in range(2)])
    print('Gyy*a, Gyz*a, Gzz*a', *[mp.nstr(G[i, j]*c['a'], 8) for i, j in ((1, 1), (1, 2), (2, 2))])

    print('\nreduced Hessian / (2 a^2 s^2): xx/tau, yy/tau, zz, xy, xz, yz/tau')
    for s, t in (('1e-5', '0'), ('1e-5', '1e-5'), ('1e-7', '1e-4')):
        M = Model(s, t)
        g, H = M.grad_hess(matrix(6, 1))
        R = H[0:3, 0:3] - H[0:3, 3:6]*H[3:6, 3:6]**-1*H[3:6, 0:3]
        f = 2*M.m[0]**2*M.s**2
        sc = M.scales()
        print(s, t, 'grad', mp.nstr(mp.norm(g), 3), 'xx/ax', mp.nstr(R[0, 0]/f/sc['ax'], 8),
              'yy/ay', mp.nstr(R[1, 1]/f/sc['ay'], 8), 'zz/C0', mp.nstr(R[2, 2]/f/c['C0'], 8),
              'xy/s', mp.nstr(R[0, 1]/f/M.s, 6), 'xz/s', mp.nstr(R[0, 2]/f/M.s, 6),
              'yz/(s+t)', mp.nstr(R[1, 2]/f/(M.s + M.t), 6))

    print('\nsaddles: Delta/D -1, that over sqrt(tau), index; barrier order D')
    for s, t in (('1e-1', '0'), ('3e-2', '0'), ('1e-2', '0'), ('1e-3', '0'), ('1e-4', '0'), ('1e-6', '0'),
                 ('1e-2', '1e-2'), ('1e-4', '1e-4'), ('1e-4', '1e-2'), ('1e-6', '1e-4')):
        M = Model(s, t)
        sc = M.scales()
        out = []
        for su in (1, -1):
            for sv in (1, -1):
                X, it = M.saddle(su, sv)
                h = M.dE(X)/sc['D']
                _, H = M.grad_hess(X)
                out.append((mp.nstr(h, 9), mp.nstr((h - 1)/sqrt(M.s + M.t), 6), index(H),
                            mp.nstr(X[0]/sc['Lx'], 4), mp.nstr(X[1]/sc['Ly'], 4)))
        print(f's={s} t={t} D={mp.nstr(sc["D"], 5)} corr={mp.nstr(M.corr, 3)}')
        for (su, sv), o in zip(((1, 1), (1, -1), (-1, 1), (-1, -1)), out):
            print('   ', su, sv, *o)
