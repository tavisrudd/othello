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
assert len(pdf) == 21
assert [item[2] for item in pdf.get_toc() ] == list(range(1, 22))
assert pdf.metadata["author"] == "Tavis Rudd"
assert pdf.metadata["title"] == "Two Hard Problems, One Fool? The projective cap game and the Bloch-Kato rank conjecture"
assert pdf.xref_get_key(pdf.pdf_catalog(), "Lang")[1] == "en"
assert [(t,p) for level,t,p in pdf.get_toc() if level==2] == [
    ("Why the second search feels familiar",2), ("What a billion tests a second buys",3), ("I. The game",4), ("II. Bloch-Kato",12), ("III. Both problems",15), ("One Fool?",19),
    ("Reading further: Selmer groups and L-functions",20), ("Reading further: Griffiths groups",21)]
plates = [4,5,6,7,8,9,10,12,13,15,16,17]
sections = {1:[1,3,8,9], 3:[1,2,3,6], 11:[8,8,8,9], 14:[2,10,11,12]}
wiki = {0: ['Projective_plane', 'Combinatorial_game_theory', 'Special_values_of_L-functions', 'Arithmetic_geometry', 'Elliptic_curve'], 3: ['Cap_set', 'Arc_(projective_geometry)'], 5: ['Projective_frame'], 11: ['Riemann_hypothesis', 'Symmetric_algebra', 'L-function', 'Selmer_group'], 12: ['Galois_cohomology', 'Tate_module'], 13: ['Ray_class_field'], 14: ['Frobenius_endomorphism'], 20: ['Griffiths_group']}
papers = {19: ['24802771', '24852205', '24886283', '24882643', '25248139', '25253629'], 20: ['24886193', '24990695', '24909205', '24942644', '24955034', '25144270']}
for n, page in enumerate(pdf):
    assert abs(page.rect.width - 842) < 1 and abs(page.rect.height - 595) < 1
    links = {link["uri"] for link in page.get_links() if "uri" in link}
    assert {link.get("page") for link in page.get_links() if "page" in link} == {0:{3,11,14,19}, 18:set(), 19:{12,20}, 20:{19,0}}.get(n, {3,11,14}) | {plates[i-1] for i in sections.get(n, [])}, n
    expected = {"https://en.wikipedia.org/wiki/" + slug for slug in wiki.get(n, [])}
    expected.update("https://doi.org/10.5281/zenodo." + doi for doi in papers.get(n, []))
    if n in (11, 12):
        expected.add("https://doi.org/10.5281/zenodo.24802771")
    assert links == expected, (n, links ^ expected)
    text = page.get_text()
    assert "VISUAL GUIDE /" not in text and "twelve plates" not in text
    assert "github.com" not in text and "RELATED PAPER" not in text
    tags = {"local argument", "illustration", "visual proof", "exact example",
            "numerical evidence", "heuristic", "from the paper"}
    assert not tags.intersection(line.strip().lower() for line in text.splitlines())
    spans = [s for block in page.get_text("dict")["blocks"]
             for line in block.get("lines", []) for s in line["spans"]]
    if n == 0:
        author, = [s for s in spans if "Tavis" in s["text"]]
        byline = sorted((s for s in spans if abs(s["origin"][1]-author["origin"][1]) < 1
                         and s["origin"][0] < page.rect.width/2), key=lambda s:s["origin"][0])
        assert " ".join(" ".join(s["text"] for s in byline).split()) == "Tavis Rudd / December 2026"
        assert abs(author["size"] - 9) < .18 and "mono" in author["font"].lower()
        assert author["color"] == 0x254C87 and abs(author["origin"][0] - 15*page.rect.width/297) < 1
    if n in (0, 18):
        assert "One Fool?" in text
        assert "Cap game" in text and "Bloch–Kato" in text
        assert "every game reply" in text and "every prime" in text
    if n == 18:
        assert " ".join(text.split()).endswith("One Fool?")
    if n in plates:
        i = plates.index(n)+1
        left = next(link for link in page.get_links() if link["from"].x0 < 50)
        assert left["page"] == (3 if i < 8 else 11 if i < 10 else 14)
        assert all(s["color"] == 0x254C87 for s in spans if s["origin"][1] < 55)
        assert f"{i:02d} /" in text and f"{i}/12" in text
print("PDF dimensions, language, title, byline, 12 plate numbers and destinations OK")
