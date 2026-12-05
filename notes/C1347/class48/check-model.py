"""Identify both relative generators and the exact integral model used in the census."""
import json
from pathlib import Path

here = Path(__file__).resolve().parent
rows = here.parents[2] / "papers/sym5-fano-selmer/verification/selmer_descent_rows.json"
inputs = json.loads(rows.read_text())["intermediate_fields"]
source = (here / "fields.gp").read_text().splitlines()
for degree in (16, 24):
    coefficients = list(map(int, inputs[str(degree)]["unit_minpoly"]))
    line = next(row for row in source if row.startswith(f"f{degree}="))
    assert len(coefficients) == degree + 1 and line == (
        f"f{degree}=Polrev([" + ",".join(map(str, coefficients)) + "]);"
    )
polynomial = next(line[2:] for line in (here / "field.txt").read_text().splitlines()
                  if line.startswith("M "))
census = (here.parent / "census/field_coefficients.txt").read_text()
assert json.loads(polynomial) == json.loads(census)
print("Both marked unit polynomials and the census polynomial agree.")
