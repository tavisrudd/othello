"""C1365 Stage 2 closeout: locate the twist behind the 493-point sibling model.

Pure Python; reuses the field and curve code of tower23.py.
Checks over F_529 at the two descending neighbours t' of t = 13:
  - the quotient model E_{t'} also has 493 points (phi_{t'} is defined over F_23(t')),
  - the root model R_13 (27 points over F_23) has 567 points over F_529,
  - so E_{t'} and R_13, which share their j-invariant, differ by the nontrivial
    quadratic twist of F_529: the forward-step twist class delta(13, t') is a nonsquare.
Writes twist_check.json.
"""
import json
import runpy
from pathlib import Path

M = runpy.run_path(str(Path(__file__).with_name("tower23.py")), run_name="tower23")
F2, FIELD2, FIELD1 = M["F2"], M["FIELD2"], M["FIELD1"]
root_coeffs, quot_coeffs, jinv, count = M["root_coeffs"], M["quot_coeffs"], M["jinv"], M["count_points"]
J1, J3 = M["J1"], M["J3"]
P = 23
Q = P * P


def twist_class(A1, B1, A2, B2):
    """Square class in F_529 of d with (A2, B2) = (d^2 A1, d^3 B1); needs A, B nonzero."""
    d = (B2 / A2) / (B1 / A1)
    assert d * d * A1 == A2 and d ** 3 * B1 == B2
    return "square" if d ** ((Q - 1) // 2) == F2(1) else "nonsquare"


def main():
    t = F2(13)
    jt = J3(t)
    sib = [s for s in FIELD2 if not s.in_base() and not s == F2(0)
           and (s + 27) * (s + 243) ** 3 - jt * s ** 3 == F2(0)]
    assert len(sib) == 2
    Ar, Br = root_coeffs(t)
    out = {"#R_13(F23)": count(Ar, Br, FIELD1, P), "#R_13(F529)": count(Ar, Br, FIELD2, Q),
           "siblings": []}
    for s in sib:
        Ae, Be = quot_coeffs(s)
        Ars, Brs = root_coeffs(s)
        assert jinv(Ae, Be) == jinv(Ar, Br)
        out["siblings"].append({
            "t'": repr(s),
            "#E_t'(F529)": count(Ae, Be, FIELD2, Q),
            "#R_t'(F529)": count(Ars, Brs, FIELD2, Q),
            "twist E_t' vs R_13": twist_class(Ar, Br, Ae, Be),
        })
    assert out["#R_13(F23)"] == 27 and out["#R_13(F529)"] == 567
    for d in out["siblings"]:
        assert d["#E_t'(F529)"] == 493 and d["#R_t'(F529)"] == 493
        assert d["twist E_t' vs R_13"] == "nonsquare"
    Path(__file__).with_name("twist_check.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out))


if __name__ == "__main__":
    main()
