"""Check the numerical PARI receipt against the committed independent controls."""
import argparse
from decimal import Decimal, localcontext
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
EXPECTED = {
    "control": (1157625, 784353),
    "probe": (16261426944, 5810144),
    "full": (16261426944, 92962299),
}


def number(receipt, label):
    rows = re.findall(rf"^{label} = ([-0-9.]+)$", receipt, re.MULTILINE)
    if len(rows) != 1:
        raise ValueError(f"missing or ambiguous {label}")
    return Decimal(rows[0])


def check(mode, directory):
    receipt = (directory / f"{mode}.out").read_text()
    stats = (directory / f"{mode}.stats").read_text().strip()
    if not re.fullmatch(r"wall_s=[0-9.]+ peak_KiB=[0-9]+ exit=0", stats):
        raise ValueError("timing receipt missing or unsuccessful")
    if "ERROR" in receipt or any("***" in row and "Warning:" not in row for row in receipt.splitlines()):
        raise ValueError("PARI reported an error")
    conductor, cutoff = EXPECTED[mode]
    header = f"mode = {mode}; PARI = [2, 17, 3]; N = {conductor}; last coefficient = {cutoff}"
    if header not in receipt.splitlines():
        raise ValueError("incorrect PARI version, conductor or cutoff")
    if mode == "probe":
        expected = next(row for row in (HERE / "probe.out").read_text().splitlines()
                        if row.startswith("probe_x = 16;"))
        if expected not in receipt.splitlines():
            raise ValueError("theta probe disagrees with the saved sample")
        return

    if "theta_grid = h=1/16 Y=20, nodes = 321" not in receipt.splitlines():
        raise ValueError("incomplete theta grid")
    fine = number(receipt, "Lsecond_at_2")
    coarse = number(receipt, "coarse_Lsecond")
    if len(fine.as_tuple().digits) < 100 or abs(fine - coarse) > Decimal("3e-44"):
        raise ValueError("short fine result or embedded grid mismatch")
    reference = HERE.parent / "t6/pari.out" if mode == "control" else HERE / "pilot.out"
    direct = number(reference.read_text(), "Lsecond_at_2")
    half_unit = Decimal(5).scaleb(direct.as_tuple().exponent - 1)
    if abs(fine - direct) > half_unit:
        raise ValueError("fine result disagrees with the direct PARI benchmark")
    if mode == "full":
        # The endpoints are the signed decay-normalized derivative intervals in check.out.
        row = next(line for line in (HERE / "check.out").read_text().splitlines()
                   if line.startswith("derivative order=2 "))
        lo, hi = map(Decimal, row.split(" L=[")[1].removesuffix("]").split(","))
        if not lo < fine < hi:
            raise ValueError("outside the independently certified native interval")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("mode", choices=EXPECTED)
    cli.add_argument("directory", type=Path)
    args = cli.parse_args()
    with localcontext() as ctx:
        ctx.prec = 190
        check(args.mode, args.directory)
    print(f"{args.mode} PARI receipt checks passed")
