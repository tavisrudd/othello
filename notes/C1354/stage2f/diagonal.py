"""Certified regularized complex Haar constants at -2 and -1, in BST units."""

from pathlib import Path
import json, os, sys
from flint import acb, arb

here = Path(__file__).resolve().parent
old = here.parent / "stage2d" / "transport"
os.chdir(old)
sys.path.insert(0, str(old))
import transport as T


def bound(x):
    return abs(x).abs_upper()


def gauge_log(a):
    return 288 * abs(a + 1).log() - 216 * abs(a + 2).log() - 72 * abs(a - 2).log()


def cusp(center, radius, start):
    sc = acb(0, arb(2 - center).sqrt())
    s, Y, v, J, _ = T.run_path(start, [acb(1), sc + 1, sc + radius], 0.2)
    a = s * s + 2
    h = T.h_at(s, Y, start[-1])
    # For x=s-sc, A=R/x+B; R^2=0 and ||R||_infty<=1.
    # From the partial fractions in the report, ||B||_infty<=12 on [0,radius].
    Ynorm = max(sum(bound(el) for el in row) for row in Y)
    K = Ynorm * (60 * radius).exp()
    # |dv/ds| <= 1000 K^3 (1+|log(x/radius)|)^3.
    variation = 1000 * 16 * K**3 * radius
    vnorm = max(map(bound, v))
    # Q has total absolute coefficient eight. Includes both the omitted
    # integral and the substitution of v(delta) for v_* in the endpoint.
    error = 2 * T.PI * 8 * variation * (3 * vnorm + 2 * variation)
    end = T.Qform(v, [acb(y.real) for y in v])
    canon = -2 * T.PI * (J - T.Qform(v, h) + end).imag - gauge_log(a)
    normalized = 24 * (
        canon
        + arb(3).log() * 288
        - arb(4).log() * 192
        - arb(abs(center - 2)).log() * 72
    )
    normalized = normalized + arb(0, 24 * error)
    value = normalized / arb(2).log() - (2304 if center == -2 else 0)
    twice = (2 * value).unique_fmpz()
    assert twice is not None, value
    return {
        "twice_order": int(twice),
        "order_enclosure": value.str(18),
        "potential_tail_bound": error.abs_upper().str(7),
    }


def main():
    Y, _, _ = T.initial_Y0()
    s = acb(2) / 5
    g, Y1, v, _, J, _ = T.first_segment(Y, s, 1.5)
    start = (s, Y1, v, J, g)
    print(
        json.dumps(
            {
                str(c): cusp(
                    c, arb(2) ** (-62 if "--control" in sys.argv else -66), start
                )
                for c in (-2, -1)
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
