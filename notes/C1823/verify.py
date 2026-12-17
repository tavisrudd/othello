"""Editorial cross-checks against the existing opening and orbit calculations."""
from collections import Counter
import json
from pathlib import Path
import re
import sys

import pymupdf

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent / "C80"))
from mixed_sevens import geometry
from unrestricted_q31 import routes

src = (root / "guide.tex").read_text()
targets = json.loads((root.parent / "C80/unrestricted-q31.json").read_text())["targets"]
cells = re.search(r"in \{(0/421/687,.*?)\}", src)[1]
shown = [tuple(map(int, s.split("/"))) for s in cells.split(",")]
data = [geometry(t["sixth"], t["seventh"]) for t in targets]
assert len(data) == len(shown) == 23
for i, (j, a, b) in enumerate(shown):
    assert i == j and sorted([0, 32, 639, a, b]) == data[i][0]
assert len(routes(data)) == 703
count = Counter(x for _, pairs, _ in data for x in {y for pair in pairs for y in pair})
assert Counter(count.values()) == {1: 667, 2: 36}
print("23 target pairs, 703 sixths, multiplicities 667 + 36")
rows = re.search(r"in \{(0/\\infty/0/1/6/7,.*?)\}", src)[1]
points = set()
for row in rows.split(","):
    row = [None if s == r"\infty" else int(s) for s in row.split("/")[1:]]
    for t, u in zip(row, row[1:] + row[:1]):
        assert (0 if t is None else None if t == 7 else 7 * pow(7-t, -1, 29) % 29) == u
        points.add(t)
assert len(points) == 30
print("six five-cycles exhaust the projective line")
pdf = pymupdf.open(sys.argv[1])
assert len(pdf) == 13
assert [item[2] for item in pdf.get_toc() if item[0] != 2] == list(range(1, 14))
assert pdf.metadata["author"] == "Tavis Rudd"
assert pdf.metadata["title"] == "Two hard problems, one pentad: The projective cap game and the Bloch-Kato rank conjecture"
assert pdf.xref_get_key(pdf.pdf_catalog(), "Lang")[1] == "en"
assert [(t,p) for level,t,p in pdf.get_toc() if level==2] == [
    ("I. The game",2), ("II. Bloch-Kato",9), ("III. Both problems",11)]
for n, page in enumerate(pdf):
    assert abs(page.rect.width - 842) < 1 and abs(page.rect.height - 595) < 1
    links = {link["uri"] for link in page.get_links() if "uri" in link}
    assert {link.get("page") for link in page.get_links() if "page" in link} == {1,8,10}, page.get_links()
    expected = {"https://github.com/tavisrudd/sym5-fano-selmer"}
    if n == 8:
        expected.add("https://doi.org/10.5281/zenodo.24802771")
    assert links == expected
    text = page.get_text()
    assert (f"VISUAL GUIDE / {n:02d} /" in text and f"{n}/12" in text) if n else "twelve plates" in text
print("PDF dimensions, language, title, byline, 12 plate numbers and destinations OK")
