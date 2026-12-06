"""C1354 Stage 2d task 4: small-height rational recognition test for q (numerical check only).

Takes the H0 and H1 regulators from assemble.out, and for every period shape
Omega' = u+^i u-^(4-i) (2 pi)^(-c), i = 0..4, c = -1..3, and each hypothesis, tests
whether q' = L''(2) / (2 Omega' R) has a continued-fraction convergent p/r with
|r| <= 10^8 and |q' - p/r| < 10^-30 (a recognition at about 30 digits beyond the
convergent's height).  Recognition at this level would be evidence only, not proof.
Replay: uv run -q --with python-flint==0.9.0 python recognize.py
"""
from flint import arb, fmpq

L2 = arb("4.545456601049529834269077181221457106880426921921233051497679555402005714491688519957313283573691660")
UP = arb("3.30675140269354241787942791015783109658000389587274180874302")
UM = arb("4.57317726730133598337345837219609146508148322670570071914783")
R = {"H0": arb("998.8934482038145829688278291157235045"), "H1": arb("25298.0538333685721852645843147878357635")}


def convergents(x, n=40):
    out, h0, h1, k0, k1, y = [], 0, 1, 1, 0, x
    for _ in range(n):
        a = y.floor().unique_fmpz()
        if a is None:
            break
        h0, h1 = h1, int(a) * h1 + h0
        k0, k1 = k1, int(a) * k1 + k0
        out.append((h1, k1))
        fr = y - a
        if abs(fr) < arb(10) ** -36:
            break
        y = 1 / fr
    return out


def main():
    hits = 0
    for hn, Rv in R.items():
        for i in range(5):
            for c in range(-1, 4):
                Om = UP ** i * UM ** (4 - i) / (2 * arb.pi()) ** c
                q = L2 / (2 * Om * Rv)
                for (p, r) in convergents(q.mid()):
                    if r > 10 ** 8:
                        break
                    if abs(q.mid() - arb(p) / r) < arb(10) ** -30:
                        print(f"HIT {hn} u+^{i} u-^{4 - i} (2pi)^-{c}: q = {p}/{r}")
                        hits += 1
                        break
    print("hits:", hits, "of", 2 * 5 * 5, "shapes tested (denominator <= 1e8, tolerance 1e-30)")


if __name__ == "__main__":
    main()
