"""C1354 Stage 2d: numerical log-coefficients of the regular-gauge AA potential at the cusps.

Evaluates P_Xi(s) on approach to s = i sqrt3 (a = -1, I_1), s = 2i (a = -2, I_4)
and s -> +infinity (a = infinity, I_1), and prints the successive slopes
(P(d1) - P(d2)) / log(d1/d2).  Numerically checked only (finite differences of
certified values; the slope is not itself certified).
Replay: uv run -q --with python-flint==0.9.0 python cusp_logs.py
"""
import transport as T
from flint import acb, arb


def main():
    Y0, _, _ = T.initial_Y0()
    s1 = acb(2) / 5
    g, Y1, v1, vr1, J1, _ = T.first_segment(Y0, s1, 1.5)
    start = (s1, Y1, v1, J1, g)
    r3 = arb(3).sqrt()
    for name, base, approach in [("a=-1 (s=i sqrt3), I_1", acb(0, r3), [acb(1), acb(1, r3)]),
                                 ("a=-2 (s=2i), I_4", acb(0, 2), [acb(1), acb(1, 2)])]:
        prev = None
        for k in range(1, 6):
            d = arb(10) ** (-k)
            s, Y, v, Jt, st = T.run_path(start, approach + [base + d], 0.2)
            P, _ = T.endpoint_value(s, Y, v, Jt, g)
            # |a - a0| = |s^2 - s0^2| ~ 2 |s0| d
            line = f"{name}: dist_s=1e-{k}  steps {st}  P = {P.str(25)}"
            if prev is not None:
                slope = (P - prev) / (-d.log() + (d * 10).log())
                line += f"  slope dP/dlog(dist) = {slope.str(12)}"
            print(line)
            prev = P
    prev = None
    for R in (5, 10, 20, 40):
        s, Y, v, Jt, st = T.run_path(start, [acb(R)], 0.2)
        P, _ = T.endpoint_value(s, Y, v, Jt, g)
        line = f"a=oo (s real -> oo): s={R}  steps {st}  P = {P.str(25)}"
        if prev is not None:
            line += f"  slope dP/dlog s = {((P - prev) / arb(2).log()).str(12)}"
        print(line)
        prev = P

if __name__ == "__main__":
    main()
