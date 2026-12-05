"""Read the shared root coefficients and base-point formulas without copying them."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
MARKING = ROOT.parent / "stage4-marking/marking.rs"
DENOMINATOR = ROOT.parent / "frames/denominator.org"


def python_expression(text):
    return re.sub(r"(\([^()]*\)|[a-zA-Z_]\w*)\.pow\((\d+)\)", r"\1**\2", text)


def expressions():
    text = MARKING.read_text()
    coefficients = []
    for name in ("elliptic_a", "elliptic_b"):
        value = re.search(r"let " + name + r" = Self::reduce\((.*)\);", text).group(1)
        coefficients.append(python_expression(value))
    points = []
    for name in ("base_a", "base_b"):
        block = re.search(r"let " + name + r" = Some\(\[(.*?)\]\);", text, re.S).group(
            1
        )
        values = re.findall(r"Self::reduce\((.*)\),", block)
        assert len(values) == 2
        points.append([python_expression(v) for v in values])
    return coefficients, points
