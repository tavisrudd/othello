"""C1354 Stage 2d tasks 3-4: height matrix, determinant and the ratio q.

Recomputes the three certified family-frame potentials (transport.py, mixed.py),
then forms, in ball arithmetic,
    H_Xi = [[P_AA(10/3) + x_AA, P_AB(5/2) + x_AB], [., 64 (P_AA(-19/3) + x_BB)]],
for each frame hypothesis (x = frame corrections, see report-stage2d.org section 2),
    H_C = H_Xi / 4  (C = Pi Ce(V); A_BST = 6 C, Stage 2c),
    R = |det H_C|,  Omega = u+ u-^3 / (2 pi)  (39a1, Neron differential; criterion/local.out),
    q = L''(2) / (2 Omega R),
with L''(2) from task 1 (PARI 100 digits; certified to 13 digits by Ergodis).
Replay: uv run -q --with python-flint==0.9.0 python assemble.py
"""
from flint import acb, arb, fmpq
import transport as T
import mixed as Mx

L2 = arb("4.545456601049529834269077181221457106880426921921233051497679555402005714491688519957313283573691660")
L2_ergodis = arb("4.54545660104952898") + arb(0, arb("1.5e-13"))
UP = arb("3.30675140269354241787942791015783109658000389587274180874302")
UM = arb("4.57317726730133598337345837219609146508148322670570071914783")


def potentials():
    Y0, _, _ = T.initial_Y0()
    s1 = acb(2) / 5
    g, Y1, v1, vr1, J1, _ = T.first_segment(Y0, s1, 1.5)
    start = (s1, Y1, v1, J1, g)
    sT = 2 / arb(3).sqrt()
    s, Y, v, Jt, _ = T.run_path(start, [acb(sT)], 0.2)
    PAA, _ = T.endpoint_value(s, Y, v, Jt, g)
    s, Y, v, Jt, _ = T.run_path(start, [acb(arb(8) / 5), acb(arb(8) / 5, 5 / arb(3).sqrt()), acb(0, 5 / arb(3).sqrt())], 0.2)
    PAp, _ = T.endpoint_value(s, Y, v, Jt, g)
    sCM = acb(0, (arb(7) / 2).sqrt())
    s, Y, v, Jt, _ = T.run_path(start, [acb(1), acb(1, (arb(7) / 2).sqrt()), sCM], 0.2)
    Ya = [[Y[0][0] / s, Y[0][1] / s], [Y[1][0] * s, Y[1][1] * s]]
    Tm = Mx.Tmat(((0, 1), (-4, 0)))
    st = (acb(-3) / 2, Ya, list(v), Ya, list(v), acb(0), Tm)
    L0, _ = Mx.Lmixed(st)
    stt = Mx.run_pair(st, [acb(-1.5, 1.5), acb(arb(10) / 3, arb(3) / 2), acb(arb(10) / 3)])
    L1, _ = Mx.Lmixed(stt)
    PAB = -2 * T.PI * (L1 - L0 + stt[5]).imag
    return PAA, PAp, PAB


def main():
    PAA, PAp, PAB = potentials()
    print("P_AA(10/3)  [Xi]      =", PAA.str(45))
    print("P_AA(-19/3) [Xi]      =", PAp.str(45))
    print("P_AB(5/2)   [Xi,psi Xi'] =", PAB.str(45))
    Omega = UP * UM ** 3 / (2 * arb.pi())
    print("Omega = u+ u-^3/(2 pi) =", Omega.str(40))
    l = lambda r: arb(r).log()
    hyps = {
        "H0: no frame correction": (arb(0), arb(0), arb(0)),
        "H1: p-adic cusp logs (-288 log|a+1| + 216 log|a+2| at each fibre)": (
            -288 * l(fmpq(13, 3)) + 216 * l(fmpq(16, 3)), -288 * l(fmpq(16, 3)) + 216 * l(fmpq(13, 3)), arb(0)),
    }
    for name, (xa, xb, xab) in hyps.items():
        HAA = (PAA + xa) / 4
        HBB = 64 * (PAp + xb) / 4
        HAB = (PAB + xab) / 4
        det = HAA * HBB - HAB ** 2
        R = abs(det)
        q = L2 / (2 * Omega * R)
        print(f"{name}:")
        print(f"   H_C = [[{HAA.str(30)}, {HAB.str(30)}], [., {HBB.str(30)}]]")
        print(f"   det H_C = {det.str(40)}   R = {R.str(40)}")
        print(f"   q = L''(2)/(2 Omega R) = {q.str(40)}")
        print(f"   q (Ergodis-certified L'' only) = {(L2_ergodis / (2 * Omega * R)).str(15)}")
        # continued fraction of the midpoint
        x = q.mid()
        cf = []
        y = x
        for _ in range(20):
            a0 = y.floor().unique_fmpz()
            if a0 is None:
                break
            cf.append(int(a0))
            fr = y - a0
            if abs(fr) < arb(10) ** -35:
                break
            y = 1 / fr
        print(f"   continued fraction of q: {cf}")


if __name__ == "__main__":
    main()
