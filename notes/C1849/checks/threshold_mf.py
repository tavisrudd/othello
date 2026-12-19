"""Mean-field (n -> infinity) thermal threshold of the split state, weighted block network.

Seven populations with masses m_c and block weights P_cc' (P_cc = 1) of the exact
path-corrected family (model.family).  Stationary states of the seven-population
McKean-Vlasov equation at temperature T are von Mises laws with order parameters
z_c = r_c exp(i psi_c) solving
    r_c = A(k_c),  k_c = (1/T) sum_c' m_c' P_cc' r_c' cos(psi_c' - psi_c),
    0   = sum_c' m_c' P_cc' r_c' sin(psi_c' - psi_c),          A = I_1/I_0.
They are the critical points of
    Phi(r, psi) = -1/2 sum m_c m_c' P_cc' r_c r_c' cos(psi_c - psi_c') + T sum m_c Lambda*(r_c).
This script eliminates r on the coherent branch (contraction, factor O(T)), giving
Phi_T(psi), and studies its critical points near the split state in the paper's scaled
coordinates.  Nothing is expanded in T: A and log I_0 are evaluated to working precision
(110 digits) from their convergent-to-precision large-argument series or mpmath.besseli.

  uv run --no-project --with mpmath python threshold_mf.py table   S T      # theta sweep
  uv run --no-project --with mpmath python threshold_mf.py thresh  S T      # bisect theta_c
  uv run --no-project --with mpmath python threshold_mf.py grad    S T      # tilt check at phi

Why not Ergodis: needs 110-digit Bessel ratios and Newton continuation in 13 unknowns;
no ergodis binary is on PATH and this is a floating-point (non-certified) check.
"""
import sys
from mpmath import mp, mpf, matrix, besseli, log, cos, sin, sqrt, pi, lu_solve, eigsy, exp
from model import family, constants, T as TM

DPS = mp.dps  # 110, set by model


def _series(nu, k):
    """sqrt(2 pi k) e^{-k} I_nu(k) by the large-argument series, to working precision."""
    tot = term = mpf(1)
    j = 0
    tol = mpf(10)**(-mp.dps - 5)
    while True:
        j += 1
        new = -term*(4*nu*nu - (2*j - 1)**2)/(8*j*k)
        if abs(new) >= abs(term):
            raise ArithmeticError('asymptotic series does not reach precision')
        term = new
        tot += term
        if abs(term) < tol:
            return tot


def A_and_logI0(k):
    if k > 300:      # smallest term ~ e^{-2k} < 1e-115 needs k > 133
        s0, s1 = _series(0, k), _series(1, k)
        return s1/s0, k - log(2*pi*k)/2 + log(s0)
    i0 = besseli(0, k)
    return besseli(1, k)/i0, log(i0)


class MF:
    def __init__(self, s, t):
        self.s, self.t = mpf(s), mpf(t)
        self.m, self.ph, P, _ = family(s, t)
        self.P = P.copy()
        for c in range(7):
            self.P[c, c] = 1
        K = constants()
        self.K = K
        tau = self.s + self.t
        self.ax = K['At']*self.t + K['As']*self.s
        self.ay = K['Bt']*self.t + K['Bs']*self.s
        s_ = self.s
        self.Lx = s_**2*sqrt(self.ay/K['K'])
        self.Ly = s_**2*sqrt(self.ax/K['K'])
        self.Lz = s_**2*sqrt(self.ax*self.ay/(K['K']*K['C0']))
        self.D = K['a']**2/K['K']*s_**6*self.ax*self.ay
        self.Lr = sqrt(self.D)/K['a']
        q = K['rho'] - 1
        self.Tc0 = 2*K['a']*s_**4*self.ax*sqrt(self.ay)/((1 - q)*sqrt(K['K']))
        # first-order corrected threshold: pitchfork of V + chi u v^2 - h u at h = 2 + chi
        e = mpf('1.693626')*self.t + mpf('-2.606824')*self.s
        self.chi = -e/sqrt(K['C0']*self.ay)
        self.scale = [self.Lx, self.Ly, self.Lz, self.Lr, self.Lr, self.Lr]
        # step control: r follows h(xi) = O(s |xi|), much larger than the fibre scale Lr
        self.step = [self.Lx, self.Ly, self.Lz] + [self.s*self.Lx]*3

    def amplitudes(self, psi, T):
        """coherent branch r(psi): fixed point of r = A(C r / T)."""
        if T == 0:
            return [mpf(1)]*7, [mpf(0)]*7
        C = [[self.m[d]*self.P[c, d]*cos(psi[d] - psi[c]) for d in range(7)] for c in range(7)]
        r = [mpf(1)]*7
        for it in range(400):
            out = [A_and_logI0(sum(C[c][d]*r[d] for d in range(7))/T) for c in range(7)]
            new = [o[0] for o in out]
            err = max(abs(new[c] - r[c]) for c in range(7))
            r = new
            if err < mpf(10)**(-mp.dps + 8):
                break
        else:
            raise ArithmeticError('amplitude iteration did not converge')
        out = [A_and_logI0(sum(C[c][d]*r[d] for d in range(7))/T) for c in range(7)]
        return r, [o[1] for o in out]

    def psi(self, X):
        return [self.ph[i] + (TM[i, :]*X)[0] for i in range(7)]

    def grad(self, X, T):
        psi = self.psi(X)
        r, _ = self.amplitudes(psi, T)
        g = matrix(7, 1)
        for c in range(7):
            g[c] = sum(self.m[c]*self.m[d]*self.P[c, d]*r[c]*r[d]*sin(psi[c] - psi[d])
                       for d in range(7) if d != c)
        return TM.T*g

    def value(self, X, T):
        psi = self.psi(X)
        r, lI = self.amplitudes(psi, T)
        W = sum(self.m[c]*self.m[d]*self.P[c, d]*r[c]*r[d]*cos(psi[c] - psi[d])
                for c in range(7) for d in range(7))
        if T == 0:
            return -W/2
        return W/2 - T*sum(self.m[c]*lI[c] for c in range(7))

    def grad_hess(self, X, T):
        """gradient and exact Hessian of Phi_T in X: Phi_pp - Phi_pr Phi_rr^{-1} Phi_rp."""
        psi = self.psi(X)
        r, _ = self.amplitudes(psi, T)
        m, P = self.m, self.P
        g = matrix(7, 1)
        Hpp, Hpr, Hrr = matrix(7, 7), matrix(7, 7), matrix(7, 7)
        for c in range(7):
            kc = mpf(0)
            for d in range(7):
                w = m[c]*m[d]*P[c, d]
                cs, sn = cos(psi[c] - psi[d]), sin(psi[c] - psi[d])
                kc += m[d]*P[c, d]*r[d]*cs
                Hrr[c, d] -= w*cs
                if d == c:
                    continue
                g[c] += w*r[c]*r[d]*sn
                Hpp[c, c] += w*r[c]*r[d]*cs
                Hpp[c, d] -= w*r[c]*r[d]*cs
                Hpr[c, c] += w*r[d]*sn
                Hpr[c, d] += w*r[c]*sn
            if T != 0:
                kc /= T
                Ap = 1 - r[c]/kc - r[c]**2          # A'(k) at r = A(k)
                Hrr[c, c] += T*m[c]/Ap
        H7 = Hpp if T == 0 else Hpp - Hpr*(Hrr**-1)*Hpr.T
        H = TM.T*H7*TM
        return TM.T*g, (H + H.T)/2

    def hess(self, X, T):
        return self.grad_hess(X, T)[1]

    def hess_fd(self, X, T):
        H = matrix(6, 6)
        for i in range(6):
            h = self.scale[i]*mpf(10)**-25
            Xp, Xm = X.copy(), X.copy()
            Xp[i] += h
            Xm[i] -= h
            d = (self.grad(Xp, T) - self.grad(Xm, T))/(2*h)
            for j in range(6):
                H[j, i] = d[j]
        return (H + H.T)/2

    def scaled(self, X):
        return [X[i]/self.scale[i] for i in range(6)]

    def newton(self, X, T, maxit=80, cap=mpf('0.3')):
        X = X.copy()
        for it in range(maxit):
            g, H = self.grad_hess(X, T)
            d = lu_solve(H, -g)
            f = max(abs(d[i])/self.step[i] for i in range(6))
            X = X + d*(min(1, cap/f) if f else 1)
            if f < mpf(10)**-30:
                return X, True, self.index(H)
            if max(abs(X[i])/self.scale[i] for i in range(3)) > 50:
                return X, False, None
        return X, False, None

    def index(self, H):
        # returns (number of negative eigenvalues of H, smallest eigenvalue of the scaled
        # slow Hessian after eliminating z and r, to compare with Hess(V - h u))
        S = matrix(6, 6)
        for i in range(6):
            for j in range(6):
                S[i, j] = H[i, j]*self.step[i]*self.step[j]/self.D
        ev = eigsy(S, eigvals_only=True)
        R = H[0:2, 0:2] - H[0:2, 2:6]*H[2:6, 2:6]**-1*H[2:6, 0:2]
        R2 = matrix(2, 2)
        for i in range(2):
            for j in range(2):
                R2[i, j] = R[i, j]*self.scale[i]*self.scale[j]/self.D
        return sum(1 for e in ev if e < 0), min(eigsy(R2, eigvals_only=True))

    def start(self, u, v):
        return matrix([u*self.Lx, v*self.Ly, -u*v*self.Lz, 0, 0, 0])


def n(x, d=7):
    return mp.nstr(x, d)


def cmd_grad(s, t):
    M = MF(s, t)
    X0 = matrix(6, 1)
    T = M.Tc0
    g = M.grad(X0, T)
    Xt = M.start(mpf('0.4'), mpf('0.3'))
    Ha, Hf = M.hess(Xt, T), M.hess_fd(Xt, T)
    print(' analytic vs finite-difference Hessian, max relative entry difference:',
          n(max(abs(Ha[i, j] - Hf[i, j])/abs(Hf[i, j]) for i in range(6) for j in range(6)), 3))
    K = M.K
    q = K['rho'] - 1
    print(f's={s} t={t} T=Tc0={n(T)}  Tc0/(s^4 tau^1.5)={n(T/(M.s**4*(M.s + M.t)**mpf("1.5")))}')
    print(' dPhi_T/dx / (-T a (1-q_*)) =', n(g[0]/(-T*K['a']*(1 - q)), 10))
    print(' scaled gradient (g_i scale_i / D), limit (-2,0,0,0,0,0):', [n(g[i]*M.scale[i]/M.D, 5) for i in range(6)])


def cmd_table(s, t):
    M = MF(s, t)
    print(f's={s} t={t} D={n(M.D,5)} Tc0={n(M.Tc0,8)} chi={n(M.chi,5)}')
    print(' theta | min: u, v, index, lam_min | barrier/D over x>0 passes (v>0, v<0), (1-theta)^2 |'
          ' x<0 passes, (1+theta)^2')
    Xm = matrix(6, 1)
    for th in ('0', '0.25', '0.5', '0.75', '0.9'):
        th = mpf(th)
        T = th*M.Tc0
        Xm, ok, idx = M.newton(Xm, T)
        sm = M.scaled(Xm)
        f0 = M.value(Xm, T)
        row = [f'{n(th,3):>5}', n(sm[0], 6), n(sm[1], 4), str(idx[0]) if ok else 'FAIL', n(idx[1], 5) if ok else '']
        for su in (1, -1):
            for sv in (1, -1):
                vv = sqrt(1 - su*th)
                Xs, ok2, ix = M.newton(M.start(su, sv*vv), T)
                row.append(f'{n((M.value(Xs, T) - f0)/M.D, 7)}[{ix[0] if ok2 else "F"}]')
            row.append(n((1 - su*th)**2, 5))
        print(' ', ' | '.join(row), flush=True)
    for th in ('1.3', '2'):
        th = mpf(th)
        T = th*M.Tc0
        print(f' theta={n(th,3)} (above): critical points found from limit guesses')
        for (u, v) in ((th, 0), (-1, sqrt(1 + th)), (-1, -sqrt(1 + th)), (1, mpf('0.3')), (1, mpf('-0.3')),
                       (0, 0)):
            Xs, ok2, ix = M.newton(M.start(u, v), T)
            sm = M.scaled(Xs)
            print(f'   start ({n(u,3)},{n(v,3)}) ->', (n(sm[0], 6), n(sm[1], 6), n(sm[2], 6)) if ok2 else 'no convergence',
                  'index', ix[0] if ok2 else '-', flush=True)


def cmd_verify(s, t):
    """Independent residual of the raw self-consistency equations z = A(|h|/T) h/|h|,
    h_c = sum m_c' P_cc' z_c', in complex form with mpmath.besseli (not the series above)."""
    from mpmath import mpc, expj
    M = MF(s, t)
    X = matrix(6, 1)
    for th in ('0.5', '1.3'):
        T = mpf(th)*M.Tc0
        X, ok, idx = M.newton(X, T)
        psi = M.psi(X)
        r, _ = M.amplitudes(psi, T)
        z = [r[c]*expj(psi[c]) for c in range(7)]
        res = mpf(0)
        for c in range(7):
            h = sum(M.m[d]*M.P[c, d]*z[d] for d in range(7))
            k = abs(h)/T
            A = besseli(1, k)/besseli(0, k)
            res = max(res, abs(z[c] - A*h/abs(h)))
        sm = M.scaled(X)
        print(f's={s} t={t} theta={th}: converged={ok} index={idx[0]} u={n(sm[0],8)} v={n(sm[1],4)} '
              f'max_c |z_c - A(|h_c|/T) h_c/|h_c|| = {n(res,3)}  1-r_c = {[n(1-x,4) for x in r[:1]+r[6:]]}'
              f'  T/(2 c_c) for A-, W: {n(T/(2*2*M.K["a"]),4)}, {n(T/(2*M.K["a"]*M.K["rho"]),4)}', flush=True)


def has_min(M, th, X):
    Xn, ok, idx = M.newton(X, th*M.Tc0, maxit=200)
    return (ok and idx[0] == 0), Xn, idx


def cmd_thresh(s, t):
    M = MF(s, t)
    X = matrix(6, 1)
    lo, hi = mpf('0.5'), None
    ok, X, _ = has_min(M, lo, X)
    assert ok
    th = lo
    step = mpf('0.1')
    while hi is None:
        ok, Xn, _ = has_min(M, th + step, X)
        if ok:
            th += step
            X = Xn
            lo = th
        else:
            hi = th + step
        if th > 3:
            raise SystemExit('no threshold below 3')
    for it in range(30):
        mid = (lo + hi)/2
        ok, Xn, idx = has_min(M, mid, X)
        if ok:
            lo, X = mid, Xn
        else:
            hi = mid
    sm = M.scaled(X)
    _, _, idx = has_min(M, lo, X)
    print(f's={s} t={t} Tc0={n(M.Tc0,8)} chi={n(M.chi,6)}')
    print(f'  theta_c = T_c/Tc0 in [{n(lo,12)}, {n(hi,12)}]   1+chi/2 = {n(1 + M.chi/2, 10)}')
    print(f'  (theta_c-1)/sqrt(tau) = {n((lo-1)/sqrt(M.s+M.t),6)}   (theta_c-1-chi/2)/tau^(2/3) = '
          f'{n((lo - 1 - M.chi/2)/(M.s+M.t)**(mpf(2)/3), 6)}   same/tau = {n((lo - 1 - M.chi/2)/(M.s+M.t), 6)}')
    print(f'  last minimum: u={n(sm[0],8)} v={n(sm[1],8)} w={n(sm[2],8)} lam_min={n(idx[1],4)}')
    print(f'  T_c = {n(lo*M.Tc0, 10)}   T_c/s^5.5 = {n(lo*M.Tc0/M.s**mpf("5.5"), 10)}', flush=True)


if __name__ == '__main__':
    if len(sys.argv) > 4:        # optional working precision (default 110 digits)
        mp.dps = DPS = int(sys.argv[4])
    {'grad': cmd_grad, 'table': cmd_table, 'thresh': cmd_thresh, 'verify': cmd_verify}[sys.argv[1]](sys.argv[2], sys.argv[3])
