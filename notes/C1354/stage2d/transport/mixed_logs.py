"""C1354 Stage 2d: numerical log-coefficients of the mixed potential P_AB at its singular fibres.

On the t-line the mixed potential can degenerate where a(t) or a'(t) = -3 - a(t)
hits a cusp: t^2 = -4/3 (a = -1, a' = -2), t^2 = -3/4 (a = -2, a' = -1),
t = +-1 (a = a' = oo).  Slopes dP/d(-log dist) are finite differences of
certified values (numerically checked only).
Replay: uv run -q --with python-flint==0.9.0 python mixed_logs.py
"""
import transport as T
import mixed as Mx
from flint import acb, arb


def setup():
    Y0, _, _ = T.initial_Y0()
    s1 = acb(2) / 5
    g, Y1, v1, vr1, J1, _ = T.first_segment(Y0, s1, 1.5)
    sCM = acb(0, (arb(7) / 2).sqrt())
    s, Y, v, Jt, _ = T.run_path((s1, Y1, v1, J1, g), [acb(1), acb(1, (arb(7) / 2).sqrt()), sCM], 0.2)
    Ya = [[Y[0][0] / s, Y[0][1] / s], [Y[1][0] * s, Y[1][1] * s]]
    Tm = Mx.Tmat(((0, 1), (-4, 0)))
    st = (acb(-3) / 2, Ya, list(v), Ya, list(v), acb(0), Tm)
    L0, _ = Mx.Lmixed(st)
    return st, L0


def P_at(st, L0, verts):
    stt = Mx.run_pair(st, verts)
    L1, _ = Mx.Lmixed(stt)
    return -2 * T.PI * (L1 - L0 + stt[5]).imag


def main():
    st, L0 = setup()
    for name, approach, base in [("a=-1, a'=-2 (t^2=-4/3)", [acb(-1.5, 0.5), acb(-1, 0.5)], acb(-1)),
                                 ("a=-2, a'=-1 (t^2=-3/4)", [acb(-1.5, 0.5), acb(-2, 0.5)], acb(-2))]:
        prev = None
        for k in range(1, 6):
            d = arb(10) ** (-k)
            P = P_at(st, L0, approach + [base + acb(0, d)])
            line = f"{name}: dist=1e-{k}  P_AB = {P.str(22)}"
            if prev is not None:
                line += f"  slope dP/d(-log dist) = {((P - prev) / arb(10).log()).str(10)}"
            print(line)
            prev = P
    prev = None
    for Yv in (5, 10, 20, 40):
        P = P_at(st, L0, [acb(-1.5, Yv)])
        line = f"a=a'=oo along Re a=-3/2 (t->1 on |t|=1): Im a={Yv}  P_AB = {P.str(22)}"
        if prev is not None:
            line += f"  slope dP/dlog|a| = {((P - prev) / arb(2).log()).str(10)}"
        print(line)
        prev = P


if __name__ == "__main__":
    main()
